# 🚀 Crypto Screener API (FastAPI + Docker)

A lightweight **cryptocurrency screener API** built with **FastAPI**, **Pandas**, and **Docker**.  
This project calculates simple technical indicators such as **EMA** (Exponential Moving Average) and **RSI** (Relative Strength Index) for mock crypto data — great for learning how to build data-driven APIs.

---

## 🧩 Features

✅ RESTful API built with **FastAPI**  
✅ Computes key trading indicators: **EMA** and **RSI**  
✅ Supports query parameters for symbol and timeframe  
✅ Fully containerized with **Docker**  
✅ Clean, simple, and extensible structure — perfect for learning or portfolio use  

---

## 🧠 Tech Stack

| Component | Description |
|------------|-------------|
| **FastAPI** | Modern, high-performance Python web framework |
| **Pandas** | Data analysis library used for indicator calculations |
| **Uvicorn** | ASGI server to run the FastAPI app |
| **Docker** | Containerization for portable deployment |

---

## ⚙️ How to Run (Locally)

```bash
# 1. Clone the repository
git clone https://github.com/arsa1984/crypto-screener-fastapi.git
cd crypto-screener-fastapi

# 2. (Optional) Create & activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate    # On Linux / macOS
# .venv\Scripts\activate     # On Windows PowerShell

# 3. Install dependencies
pip install fastapi uvicorn pandas
# or
# pip install -r requirements.txt

# 4. Run the API
python3 -m uvicorn main:app --host 0.0.0.0 --port 8012 --reload

# 5. Test the endpoints
# Health check
curl http://127.0.0.1:8012/health

# Screener
curl "http://127.0.0.1:8012/screener?symbol=BTCUSDT&tf=1h"

Example response:

```json
{
  "symbol": "BTCUSDT",
  "timeframe": "1h",
  "ema_10": 49990.2,
  "rsi": 48.12
}
```

---
##🚢 Run with Docker

# Build and run
docker build -t crypto-screener .
docker run -p 8012:8012 crypto-screener

# Or using docker-compose
docker compose up --build


