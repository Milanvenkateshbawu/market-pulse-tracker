import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI(title="Market Pulse Tracker")
DB_PATH = "alerts.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS alerts (id INTEGER PRIMARY KEY, symbol TEXT, target_price REAL)"
        )

init_db()

class AlertCreate(BaseModel):
    symbol: str
    target_price: float

@app.get("/")
def root():
    return {"message": "Market Pulse Tracker API is running. Visit /docs for Swagger UI."}

@app.get("/price/{coin_id}")
async def get_live_price(coin_id: str):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id.lower()}&vs_currencies=usd"
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, timeout=10.0)
    data = resp.json()
    if coin_id.lower() not in data:
        raise HTTPException(status_code=404, detail="Asset not found")
    return {"asset": coin_id.lower(), "usd": data[coin_id.lower()]["usd"]}

@app.post("/alerts")
def create_alert(alert: AlertCreate):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO alerts (symbol, target_price) VALUES (?, ?)",
            (alert.symbol.lower(), alert.target_price),
        )
    return {"status": "saved", "alert": alert}

@app.get("/alerts")
def list_alerts():
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute("SELECT id, symbol, target_price FROM alerts").fetchall()
    return [{"id": r[0], "symbol": r[1], "target_price": r[2]} for r in rows]
