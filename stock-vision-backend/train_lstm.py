import yfinance as yf
import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
import joblib

# --- CONFIG ---
TICKER = "SPY"       # Train on the overall market
LOOKBACK = 60        # Use past 60 days to predict day 61
model_file = "lstm_model_v2.pth"
scaler_file = "scaler_v2.pkl"

def get_data(ticker):
    print(f"Fetching data for {ticker}...")
    data = yf.download(ticker, period="5y", interval="1d", auto_adjust=True)
    if data.empty:
        raise ValueError("No data fetched.")
    return data[['Close']].values  # We only need the Close column for univariate

def create_sequences(data, seq_length):
    X, y = [], []
    for i in range(len(data) - seq_length):
        X.append(data[i:i+seq_length])
        y.append(data[i+seq_length])
    return np.array(X), np.array(y)

def train_lstm():
    # 1. Get Data
    raw_data = get_data(TICKER)
    
    # 2. Scale Data (Crucial for LSTM)
    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_data = scaler.fit_transform(raw_data)
    
    # 3. Create Sequences
    X, y = create_sequences(scaled_data, LOOKBACK)
    
    # Reshape X for LSTM [samples, time steps, features]
    # Here features=1 (just Close price)
    X = np.reshape(X, (X.shape[0], X.shape[1], 1))
    
    print(f"Training on {len(X)} sequences...")

    # 4. Build LSTM Model
    model = Sequential()
    # Layer 1: LSTM with return_sequences=True (feed to next LSTM)
    model.add(LSTM(units=50, return_sequences=True, input_shape=(X.shape[1], 1)))
    model.add(Dropout(0.2))
    
    # Layer 2: LSTM standard
    model.add(LSTM(units=50))
    model.add(Dropout(0.2))
    
    # Output Layer: Predict next price
    model.add(Dense(units=1))

    model.compile(optimizer='adam', loss='mean_squared_error')
    
    # 5. Train
    model.fit(X, y, epochs=25, batch_size=32)

    # 6. Save Model & Scaler
    print("Saving model and scaler...")
    model.save(model_file)
    joblib.dump(scaler, scaler_file)
    print("Done! You can now run api.py")

if __name__ == "__main__":
    train_lstm()