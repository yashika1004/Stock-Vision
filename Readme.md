# 📈 Stock Vision
### AI-Powered Financial Analytics & Forecasting Dashboard

![Project Status](https://img.shields.io/badge/Status-Active-success)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Vue.js](https://img.shields.io/badge/Frontend-Vue.js_3-4FC08D?logo=vuedotjs)
![PyTorch](https://img.shields.io/badge/AI-PyTorch_LSTM-EE4C2C?logo=pytorch)
![Flask](https://img.shields.io/badge/Backend-Flask-000000?logo=flask)

Stock Vision is a comprehensive financial analysis platform designed to democratize institutional-grade stock insights. It combines real-time market data, news sentiment analysis, and advanced **Deep Learning (LSTM)** models to provide retail investors with accurate 7-day price forecasts and actionable market intelligence.

---

## 🚀 Key Features

* **🧠 AI Forecasting (LSTM):** Uses Long Short-Term Memory neural networks to predict stock closing prices for the next 7 days, overcoming the limitations of linear models by capturing long-term sequential patterns.
* **📊 Real-Time Analytics:** Fetches live OHLCV (Open, High, Low, Close, Volume) data via Yahoo Finance API.
* **📰 News Sentiment Analysis:** Aggregates financial news via Finnhub and uses NLP (TextBlob) to classify market sentiment as Positive, Negative, or Neutral.
* **📈 Interactive Visualization:** High-performance Candlestick, Line, and Volume charts powered by Plotly.js.
* **🐋 Volume & Options Analysis:** Automatically detects institutional volume spikes and analyzes Put/Call ratios to gauge market mood.
* **💰 Investment Simulation:** "Time machine" feature allowing users to backtest hypothetical investments to see historical returns.

---

## 🛠️ Tech Stack

### Backend (API & AI)
* **Framework:** Flask (Python)
* **Machine Learning:** PyTorch (LSTM Architecture)
* **Data Processing:** Pandas, NumPy, Scikit-learn
* **APIs:** yfinance (Market Data), Finnhub (News)

### Frontend (UI/UX)
* **Framework:** Vue.js 3 (Composition API)
* **Styling:** Tailwind CSS (Dark Mode)
* **Charting:** Plotly.js
* **Build Tool:** Vite

---

## ⚙️ Architecture

The project follows a decoupled **Client-Server Architecture**:

1.  **Frontend:** A reactive Vue.js SPA (Single Page Application) handles user interaction and visualization.
2.  **API Layer:** A Flask REST API serves as the bridge, handling data requests and formatting responses.
3.  **Intelligence Layer:** * **LSTM Inference Engine:** Loads a pre-trained PyTorch model and dynamically scales input data for accurate stock-specific predictions.
    * **NLP Engine:** Processes text data for sentiment scoring.

---

## ⚡ Getting Started

### Prerequisites
* Python 3.10+
* Node.js 16+
* Git

### 1. Clone the Repository
```bash
git clone [https://github.com/yourusername/stock-vision.git](https://github.com/yourusername/stock-vision.git)
cd stock-vision


BACKEND SETUP

cd backend
# Create virtual environment (optional but recommended)
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Install requirements
pip install flask flask-cors yfinance pandas numpy torch joblib finnhub-python textblob scikit-learn

# Run the API
python api.py

🔑 Configuration
To enable the News feature, you need a free API Key from Finnhub.io.

Open stock-vision-backend/api.py

Replace the placeholder with your key:

Python

FINNHUB_API_KEY = "your_actual_api_key_here"
