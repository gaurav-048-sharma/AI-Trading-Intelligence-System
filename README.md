# 🚀 AI Trading Intelligence System

An end-to-end **AI-powered stock prediction dashboard** that fetches live market data, processes it through a machine learning model, and displays BUY/SELL signals in a real-time web interface.

---

# 📌 Overview

This project combines:

- 📊 Real-time stock data
- 🧠 Machine Learning (LSTM)
- ⚙️ Backend API (FastAPI)
- 🌐 Frontend Dashboard (React)

The system continuously fetches stock prices, predicts the next price using AI, and generates a trading signal.

---

# 🧠 Core Idea

The system answers one simple question:

> "Based on past price movement, what will be the next price?"

Then:

- If predicted price > current price → **BUY**
- Else → **SELL**

---

# 🏗️ Architecture
Frontend (React)
↓
FastAPI Backend
↓
Data Fetch (yfinance)
↓
Preprocessing (Scaler)
↓
LSTM Model Prediction
↓
Postprocessing (Inverse Scaling)
↓
Response to Frontend


---

# ⚙️ Technologies Used

## 🔹 Backend
- FastAPI
- Python
- NumPy
- Pandas

## 🔹 Machine Learning
- TensorFlow / Keras (LSTM model)
- Scikit-learn (MinMaxScaler)

## 🔹 Data Source
- yfinance (Yahoo Finance API)

## 🔹 Frontend
- React (Vite)
- JavaScript
- Fetch API

---

# 📊 How It Works (Step-by-Step)

## 1. Data Fetching

The backend fetches stock data:

```python
df = yf.download(symbol, period="5d", interval="5m")
Interval: 5 minutes
Provides recent intraday stock prices


## 2. Preprocessing

Raw data is scaled using MinMaxScaler:

```python
scaled = scaler.transform(close.values)

Converts prices to range [0, 1]
Neural network works better with scaled data

```

## 3. Feature Extraction

Last 60 timestamps are used as input:

```python
last_60 = scaled[-60:]
X = np.array([last_60])
Shape: (1, 60, 1)
1 sample × 60 timesteps × 1 feature

```

## 4. AI Prediction

LSTM model predicts next price:

```python
pred = model.predict(X)[0][0]

Returns predicted price in scaled format
```

## 5. Inverse Scaling

Predicted value is converted back to actual price:

```python
pred_price = scaler.inverse_transform([[pred]])[0][0]

Example: 0.87 → $152.34

```

## 6. Signal Generation

compares predicted price with current price:

```python
signal = "BUY" if pred_price > current_price else "SELL"

BUY → Buy now (price expected to rise)
SELL → Sell now (price expected to fall)

```

---

# 💻 Project Structure

```
AI-Trading-Intelligence-System/
├── backend/                    # FastAPI backend
│   ├── main.py                 # Main API file
│   ├── models/                 # Saved model & scaler
│   │   ├── stock_lstm_model.h5
│   │   └── scaler.pkl
│   └── requirements.txt
│
└── frontend/                   # React frontend
    ├── src/
    │   ├── App.jsx             # Main dashboard
    │   ├── index.css
    │   └── main.jsx
    ├── index.html
    ├── package.json
    └── vite.config.js

```

---

# 🚀 Quick Start Guide

## Step 1: Install Backend Dependencies

```bash
cd backend
pip install fastapi uvicorn numpy pandas yfinance tensorflow scikit-learn
```

## Step 2: Run Backend

```bash
uvicorn main:app --reload
Backend will run on: http://[IP_ADDRESS]
```

## Step 3: Install Frontend Dependencies

```bash
cd frontend
npm install
```

## Step 4: Run Frontend

```bash
npm run dev
Frontend will run on: http://localhost:5173
```

## Step 5: Open Dashboard

Go to: http://localhost:5173

You will see the AI Trading Dashboard:

✅ Current price
✅ Predicted price
✅ BUY/SELL signal
✅ Real-time updates

---

# 🎯 How to Test

## 1. Watch real-time updates

The dashboard updates every 5 seconds:

✅ Stock price changes
✅ Prediction updates
✅ Signal flips when needed

## 2. Test different stocks

Change URL in browser:

- http://localhost:5173/#/AAPL → Apple
- http://localhost:5173/#/GOOGL → Google
- http://localhost:5173/#/MSFT → Microsoft
- http://localhost:5173/#/TSLA → Tesla

(Note: Add routes for other symbols in your React app if needed)

## 3. Check browser console

Open console (F12) → Check for errors

---

# 🔧 Troubleshooting

## ❌ Backend error: CORS policy

**Solution:** Ensure frontend runs on port 5173

```
http://localhost:5173
```

## ❌ API error: "Not enough intraday data"

**Cause:** Stock not trading or not enough history

**Fix:** Try different stock symbol or wait

## ❌ Frontend not loading

**Check:**
1. Backend running? (`http://[IP_ADDRESS]` should work)
2. Frontend running? (`http://localhost:5173` should work)
3. Network tab in dev tools for errors

## ❌ Prediction shows NaN or weird values

**Cause:** Scaling issue

**Fix:** Ensure scaler was trained on similar data

---

# 📈 Improvements & Enhancements

## Immediate improvements

- [ ] Add more stocks (GOOGL, MSFT, TSLA, etc.)
- [ ] Display chart (Recharts or Chart.js)
- [ ] Show last 60 prices graph
- [ ] Add "Buy" / "Sell" button in UI
- [ ] Notification sound when signal changes

## Advanced features

- [ ] Multi-stock comparison view
- [ ] Prediction confidence score
- [ ] Backtesting module
- [ ] Email/SMS alerts
- [ ] Mobile responsive design
- [ ] Dark/Light mode
- [ ] Trading history log
- [ ] User authentication
- [ ] Database to store signals

## Technical upgrades

- [ ] Use WebSocket for real-time updates
- [ ] Add more features (Volume, RSI, MACD)
- [ ] Train model on more data
- [ ] Model versioning
- [ ] CI/CD pipeline

---

# 📋 Next Steps

## 1. Complete Frontend

- Add chart
- Add multiple stocks
- Improve UI

## 2. Train Better Model

- Add more features
- More epochs
- Better hyperparameter tuning

## 3. Productionize

- Deploy backend
- Deploy frontend
- Add monitoring

---

# 💡 Why This Project Matters

✅ Shows real AI + market integration
✅ Demonstrates React + FastAPI communication
✅ Practical use of time-series forecasting
✅ Complete end-to-end application
✅ Scalable for advanced features

---

# 💬 Support

If you need help or want to contribute:

1. Clone this repository
2. Install dependencies
3. Run backend + frontend
4. Test the system
5. Suggest improvements

---

# 🎉 Built with ❤️
