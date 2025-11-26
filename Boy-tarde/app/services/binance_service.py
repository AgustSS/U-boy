from binance.client import Client
from app.core.config import BINANCE_KEY, BINANCE_SECRET
from sqlalchemy.orm import Session
from app.db.models import Moneda
import os
import datetime

client = Client(BINANCE_KEY, BINANCE_SECRET)

def obtener_datos_binance(db:Session, symbol: str):

    ticker = client.get_ticker(symbol = symbol)

    data = {
        "nombre": symbol,
        "fecha": datetime.datetime.fromtimestamp(ticker["closeTime"] / 1000),
        "precio": float(ticker["lastPrice"]),
        "volumen24h": float(ticker["volume"]),
        "max24h": float(ticker["highPrice"]),
        "min24h": float(ticker["lowPrice"]),
        "trades24h": ticker["count"],
        "open24h": float(ticker["openPrice"]),
    }

    moneda = Moneda(**data)
    db.merge(moneda)
    db.commit()

    return data