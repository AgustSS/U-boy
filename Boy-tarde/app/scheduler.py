from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.services.binance_service import obtener_datos_binance
from app.services.moneda_service import MonedaService
from app.db.database import SessionLocal

SYMBOLS = ["BTCUSDT", "ETHUSDT"]

def tarea_actualizar():
    db = SessionLocal()

    for symbol in SYMBOLS:
        data = obtener_datos_binance(symbol)
        MonedaService.guardar_moneda(db, data)

    db.close()

def iniciar_scheduler():
    scheduler = AsyncIOScheduler()
    scheduler.add_job(tarea_actualizar, "interval", minutes=5)
    scheduler.start()
