from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.services.binance_service import obtener_datos_binance
from app.services.moneda_service import MonedaService


moneda = MonedaService()
router = APIRouter(prefix="/binance")

def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

@router.post("/actualizar/{symbol}")
def actualizar(symbol: str, db:Session = Depends(get_db)):

    data = obtener_datos_binance(symbol)
    moneda.guardar_moneda(db, data)
    return {"status": "ok", "symbol": symbol}