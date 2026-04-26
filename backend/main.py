# ----------------------------------------
# 📦 IMPORTS
# ----------------------------------------
from fastapi import FastAPI
import numpy as np
import yfinance as yf
import joblib
import pandas as pd

from tensorflow.keras.models import load_model
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ----------------------------------------
# ✅ CORS FIX (IMPORTANT)
# ----------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------------------
# 🔥 LOAD MODEL + SCALER
# ----------------------------------------
model = load_model("../models/stock_lstm_model.h5")
scaler = joblib.load("../models/scaler.pkl")


# ----------------------------------------
# 📊 GET STOCK DATA
# ----------------------------------------
@app.get("/stock/{symbol}")
def get_stock(symbol: str):
    df = yf.download(symbol, period="5d", interval="5m")

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()

    return {
        "dates": df["Datetime"].astype(str).tolist() if "Datetime" in df else df["Date"].astype(str).tolist(),
        "prices": df["Close"].astype(float).tolist()
    }


# ----------------------------------------
# 🧠 REAL AI PREDICTION
# ----------------------------------------
@app.get("/predict-real/{symbol}")
def predict_real(symbol: str):
    df = yf.download(symbol, period="5d", interval="5m")

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.dropna()

    close = df[["Close"]].astype(float)

    # ✅ FIXED INDENTATION
    if len(close) < 60:
        return {"error": "Not enough intraday data"}

    scaled = scaler.transform(close.values)

    last_60 = scaled[-60:]
    X = np.array([last_60])  # (1, 60, 1)

    pred = model.predict(X)[0][0]

    pred_price = scaler.inverse_transform([[pred]])[0][0]

    return {
        "prediction": float(pred_price)
    }


# ----------------------------------------
# 📊 SIGNAL (BUY / SELL)
# ----------------------------------------
@app.get("/signal-real/{symbol}")
def signal_real(symbol: str):
    df = yf.download(symbol, period="5d", interval="5m")

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.dropna()

    close = df[["Close"]].astype(float)

    # ✅ FIXED INDENTATION
    if len(close) < 60:
        return {"error": "Not enough intraday data"}

    scaled = scaler.transform(close.values)

    last_60 = scaled[-60:]
    X = np.array([last_60])

    pred = model.predict(X)[0][0]

    pred_price = scaler.inverse_transform([[pred]])[0][0]

    current_price = float(close.iloc[-1].values[0])

    signal = "BUY" if pred_price > current_price else "SELL"

    return {
        "prediction": float(pred_price),
        "current_price": current_price,
        "signal": signal
    }