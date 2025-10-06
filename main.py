from fastapi import FastAPI, Query
import pandas as pd
import numpy as np

app = FastAPI(title="Crypto Screener API", version="1.0")


@app.get("/health")
def health_check():
    """Check service health"""
    return {"status": "ok"}


def generate_fake_data(n: int = 100):
    """Generate mock crypto price data"""
    np.random.seed(42)
    prices = np.cumsum(np.random.randn(n)) + 50000  # Random walk around 50k
    df = pd.DataFrame({"close": prices})
    return df


def compute_rsi(series: pd.Series, period: int = 14):
    """Calculate RSI indicator"""
    delta = series.diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)
    avg_gain = gain.rolling(window=period, min_periods=period).mean()
    avg_loss = loss.rolling(window=period, min_periods=period).mean()
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return rsi


def calculate_indicators(df: pd.DataFrame):
    """Add indicators to DataFrame"""
    df["EMA_10"] = df["close"].ewm(span=10, adjust=False).mean()
    df["RSI"] = compute_rsi(df["close"])
    return df


@app.get("/screener")
def screener(symbol: str = Query("BTCUSDT"), tf: str = Query("1h")):
    """Return fake indicators for a given symbol and timeframe"""
    df = generate_fake_data()
    df = calculate_indicators(df)
    latest = df.iloc[-1]
    return {
        "symbol": symbol,
        "timeframe": tf,
        "ema_10": round(latest["EMA_10"], 2),
        "rsi": round(latest["RSI"], 2)
    }
