# Fixed api.py for StockVision
# - yfinance-only (v0.2.66 compatible)
# - Finnhub for news (set FINNHUB_API_KEY)
# - LSTM forecast (5-feature OHLCV)
# - Robust normalization for MultiIndex columns
# - float32-safe PyTorch inference
# - Fixed volume analysis (no ambiguous Series comparisons)
# - Health endpoint

import os
import logging
from typing import Optional

import numpy as np
import pandas as pd
import yfinance as yf
import joblib
import torch
import torch.nn as nn
from flask import Flask, request, jsonify
from flask_cors import CORS
import finnhub
from textblob import TextBlob
from sklearn.preprocessing import MinMaxScaler

# ---------------- CONFIG ----------------
LOOKBACK = 60
# NEW / FIXED (Use these lines):
MODEL_FILE = "lstm_model_v2.pth" 
SCALER_FILE = "scaler_v2.pkl"
FINNHUB_API_KEY = "d4gk9dhr01qm5b360fo0d4gk9dhr01qm5b360fog"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")

finnhub_client = finnhub.Client(api_key=FINNHUB_API_KEY)

# ---------------- LSTM model (must match training) ----------------
class StockLSTM(nn.Module):
    def __init__(self, input_size: int = 5, hidden_size: int = 100, output_size: int = 1, num_layers: int = 2):
        super().__init__()
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.lstm = nn.LSTM(input_size=input_size, hidden_size=hidden_size, num_layers=num_layers, batch_first=True)
        self.fc = nn.Linear(hidden_size, output_size)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # Ensure hidden tensors match dtype & device of input x
        device = x.device
        dtype = x.dtype
        h0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size, dtype=dtype, device=device)
        c0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size, dtype=dtype, device=device)
        out, _ = self.lstm(x, (h0, c0))
        out = out[:, -1, :]
        return self.fc(out)

# ---------------- Flask ----------------
app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# ---------------- Load model & scaler ----------------
model: Optional[StockLSTM] = None
scaler = None
try:
    logging.info("Loading model from %s and scaler from %s", MODEL_FILE, SCALER_FILE)
    model = StockLSTM(input_size=5, hidden_size=100, num_layers=2)
    state = torch.load(MODEL_FILE, map_location="cpu")
    model.load_state_dict(state)
    model.eval()
    scaler = joblib.load(SCALER_FILE)
    logging.info("Model and scaler loaded successfully")
except Exception as e:
    logging.exception("Failed to load model or scaler: %s", e)
    model = None
    scaler = None

# ---------------- Helpers ----------------

def flatten_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Flatten MultiIndex columns and cast to str lowercased."""
    cols = df.columns
    if isinstance(cols, pd.MultiIndex):
        new_cols = ["_".join([str(c).strip() for c in col if c is not None and str(c) != ""]).strip() for col in cols]
    else:
        new_cols = [str(c) for c in cols]
    new_cols = [c.lower() for c in new_cols]
    df.columns = new_cols
    return df


def normalize_df(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize dataframe to have lowercase 'date', 'open','high','low','close','volume' columns.
    Keeps only rows with valid 'close' prices and drops duplicate dates keeping last.
    """
    df = df.copy()

    # reset index if datetime index
    if isinstance(df.index, pd.DatetimeIndex) and "date" not in df.columns:
        df = df.reset_index()

    df = flatten_columns(df)

    # ensure date column exists
    if "date" not in df.columns and 'index' in df.columns:
        df = df.rename(columns={"index": "date"})

    if "date" in df.columns:
        try:
            df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")
        except Exception:
            pass

    # column mapping possibilities
    column_map = {
        'open': 'open', 'open_': 'open',
        'high': 'high', 'low': 'low',
        'close': 'close', 'adj close': 'close', 'adjclose': 'close',
        'volume': 'volume'
    }

    # try to canonicalize any column that contains the keyword
    for c in list(df.columns):
        for key in ['open','high','low','close','volume','adj close','adjclose']:
            if key in c and c not in column_map:
                column_map[c] = column_map.get(key, key)

    # rename using map where possible
    rename_map = {}
    for c in df.columns:
        low = c.lower()
        if low in column_map:
            rename_map[c] = column_map[low] if isinstance(column_map[low], str) else column_map[low]
    if rename_map:
        df = df.rename(columns=rename_map)

    # ensure required columns present
    for col in ['open','high','low','close','volume']:
        if col not in df.columns:
            df[col] = pd.NA

    # coerce numeric and fill volume
    for col in ['open','high','low','close']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    df['volume'] = pd.to_numeric(df['volume'], errors='coerce').fillna(0)

    # drop rows without close price
    df = df.dropna(subset=['close']).reset_index(drop=True)

    # drop duplicate dates keep last
    if 'date' in df.columns:
        df = df.drop_duplicates(subset=['date'], keep='last').reset_index(drop=True)

    return df


# ---------------- yfinance fetch ----------------
def get_stock_data(ticker: str, period: str = '2y') -> Optional[pd.DataFrame]:
    logging.info("Fetching %s via yfinance (period=%s)", ticker, period)

    try:
        raw = yf.download(tickers=ticker, period=period, interval='1d', auto_adjust=True, progress=False)
        if raw is None or raw.empty:
            logging.warning("yfinance returned empty for %s", ticker)
            return None
        df = raw.reset_index()
        df = normalize_df(df)
        if df.empty:
            logging.warning("normalized dataframe empty for %s", ticker)
            return None
        return df
    except Exception as e:
        logging.exception("yfinance fetch error for %s: %s", ticker, e)
        return None


# ---------------- Analysis helpers ----------------
def calculate_daily_profit_loss(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df['daily change'] = df['close'].pct_change().fillna(0) * 100
    return df


def calculate_investment(df: pd.DataFrame, amount: float) -> dict:
    df = df.copy()
    cumulative = (1 + df['daily change'] / 100).cumprod()
    final = amount * cumulative.iloc[-1]
    return {"finalValue": float(final), "isProfit": bool(final > amount), "message": "Profit!" if final > amount else "Loss!"}


def analyze_volume(df: pd.DataFrame) -> dict:
    df = normalize_df(df)
    if df.empty:
        return {"trend": "No Data", "message": "No volume data"}
    avg = float(df['volume'].mean())
    last = float(df['volume'].iat[-1])
    if avg == 0:
        return {"trend": "Average Interest", "message": "Volume present but average is zero."}
    if last > avg * 1.5:
        return {"trend": "High Interest", "message": f"Latest volume ({int(last):,}) is >150% of average ({int(avg):,})."}
    if last < avg * 0.8:
        return {"trend": "Low Interest", "message": f"Latest volume ({int(last):,}) is <80% of average ({int(avg):,})."}
    return {"trend": "Average Interest", "message": f"Latest volume ({int(last):,}) matches average ({int(avg):,})."}


# ---------------- LSTM forecasting (float32-safe) ----------------
# def get_lstm_forecast(df: pd.DataFrame, days: int = 7) -> Optional[list]:
#     global model, scaler
#     if model is None or scaler is None:
#         logging.warning("Model/scaler missing; skipping forecast")
#         return None

#     df = normalize_df(df)
#     if len(df) < LOOKBACK:
#         logging.warning("Not enough rows for forecast: %d < %d", len(df), LOOKBACK)
#         return None

#     raw = df[['open','high','low','close','volume']].values.astype(np.float32)

#     try:
#         scaled = scaler.transform(raw).astype(np.float32)
#     except Exception as e:
#         logging.exception("Scaler transform error: %s", e)
#         return None

#     seq = scaled[-LOOKBACK:].astype(np.float32)
#     seq_tensor = torch.tensor(seq, dtype=torch.float32).unsqueeze(0)

#     preds_scaled = []
#     model.eval()
#     with torch.no_grad():
#         for _ in range(days):
#             out = model(seq_tensor)
#             pv = float(out.item())
#             preds_scaled.append(np.float32(pv))

#             new_row = np.zeros((1,5), dtype=np.float32)
#             new_row[0,3] = np.float32(pv)
#             new_tensor = torch.tensor(new_row, dtype=torch.float32).unsqueeze(0)
#             seq_tensor = torch.cat([seq_tensor[:,1:,:], new_tensor], dim=1)

#     dummy = np.zeros((len(preds_scaled), 5), dtype=np.float64)
#     dummy[:,3] = np.array(preds_scaled, dtype=np.float64)
#     try:
#         inv = scaler.inverse_transform(dummy)
#         result = [float(x) for x in inv[:,3].tolist()]
#         return result
#     except Exception as e:
#         logging.exception("Inverse transform failed: %s", e)
#         return None
def get_lstm_forecast(df: pd.DataFrame, days: int = 7) -> Optional[list]:
    global model 
    # NOTICE: We do NOT use the global 'scaler' variable anymore.
    
    if model is None:
        logging.warning("Model missing; skipping forecast")
        return None

    df = normalize_df(df)
    if len(df) < LOOKBACK:
        logging.warning("Not enough rows for forecast")
        return None

    # 1. Prepare Raw Data
    raw = df[['open','high','low','close','volume']].values.astype(np.float32)

    # 2. CREATE A FRESH SCALER FOR THIS SPECIFIC STOCK
    # This ensures AMZN ($200) is mapped to 0-1, just like SPY was.
    local_scaler = MinMaxScaler(feature_range=(0, 1))
    try:
        # Fit on THIS stock's history
        scaled = local_scaler.fit_transform(raw).astype(np.float32)
    except Exception as e:
        logging.exception("Scaler error: %s", e)
        return None

    # 3. Prepare Sequence
    seq = scaled[-LOOKBACK:].astype(np.float32)
    seq_tensor = torch.tensor(seq, dtype=torch.float32).unsqueeze(0)

    preds_scaled = []
    model.eval()
    
    with torch.no_grad():
        for _ in range(days):
            # Predict
            out = model(seq_tensor)
            pv = float(out.item())
            preds_scaled.append(np.float32(pv))

            # Recursive Logic: Carry forward last known Open/High/Low/Vol
            last_step = seq_tensor[:, -1, :].clone()
            last_step[0, 3] = pv # Update Close
            
            # Append new step
            new_step_tensor = last_step.unsqueeze(1)
            seq_tensor = torch.cat([seq_tensor[:, 1:, :], new_step_tensor], dim=1)

    # 4. Inverse Transform using the LOCAL scaler
    dummy = np.zeros((len(preds_scaled), 5), dtype=np.float64)
    dummy[:, 3] = np.array(preds_scaled, dtype=np.float64)
    
    try:
        # Map the 0-1 predictions back to AMZN dollar amounts
        inv = local_scaler.inverse_transform(dummy)
        result = [float(x) for x in inv[:, 3].tolist()]
        return result
    except Exception as e:
        logging.exception("Inverse transform failed: %s", e)
        return None
# ---------------- Finnhub news ----------------
def fetch_news(limit: int = 10) -> list:
    try:
        articles = finnhub_client.general_news('general', min_id=0)
        out = []
        for a in articles[:limit]:
            title = a.get('headline') or a.get('summary') or ''
            score = 0.0
            try:
                score = float(TextBlob(title).sentiment.polarity)
            except Exception:
                score = 0.0
            sentiment = 'Neutral'
            if score > 0.1:
                sentiment = 'Positive'
            elif score < -0.1:
                sentiment = 'Negative'
            out.append({
                'title': title,
                'link': a.get('url'),
                'publisher': a.get('source'),
                'published': a.get('datetime'),
                'sentiment': sentiment,
                'score': score,
                'image': a.get('image')
            })
        return out
    except Exception as e:
        logging.exception("Finnhub fetch failed: %s", e)
        return []


# ---------------- Routes ----------------
@app.route('/api/analyze', methods=['GET'])
def analyze():
    ticker = (request.args.get('ticker') or '').strip().upper()
    try:
        investment = float(request.args.get('investment', 1000))
    except Exception:
        investment = 1000.0

    if not ticker:
        return jsonify({'error': 'Ticker is required'}), 400

    df = get_stock_data(ticker, period='2y')
    if df is None or df.empty:
        return jsonify({'error': f'No data found for {ticker}'}), 404

    df = calculate_daily_profit_loss(df)
    sim = calculate_investment(df, investment)
    vol = analyze_volume(df)
    forecast_points = get_lstm_forecast(df, days=7)
    predicted = forecast_points[-1] if forecast_points else None

    # Capitalize keys for frontend compatibility
    all_records = [
        {
            'Date': row.get('date'),
            'Open': row.get('open'),
            'High': row.get('high'),
            'Low': row.get('low'),
            'Close': row.get('close'),
            'Volume': row.get('volume'),
            'Daily Change': row.get('daily change')
        }
        for row in df.to_dict('records')
    ]
    latest = [
        {
            'Date': row.get('date'),
            'Open': row.get('open'),
            'High': row.get('high'),
            'Low': row.get('low'),
            'Close': row.get('close'),
            'Volume': row.get('volume'),
            'Daily Change': row.get('daily change')
        }
        for row in df.tail(5).to_dict('records')
    ]

    return jsonify({
        'symbol': ticker,
        'allData': all_records,
        'latestData': latest,
        'simulation': sim,
        'volumeAnalysis': vol,
        'forecast': {'days': 7, 'predictedPrice': predicted, 'plotPoints': forecast_points}
    })


@app.route('/api/news', methods=['GET'])
def news():
    limit = int(request.args.get('limit', 10))
    return jsonify(fetch_news(limit=limit))


@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'model_loaded': model is not None, 'scaler_loaded': scaler is not None, 'yfinance_version': yf.__version__})


if __name__ == '__main__':
    logging.info('Starting API on http://127.0.0.1:5000')
    app.run(host='127.0.0.1', port=5000, debug=True)
