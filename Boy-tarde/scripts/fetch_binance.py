from app.services.binance_service import obtener_datos_binance
from app.services.moneda_service import guardar_moneda
from app.db.database import SessionLocal

symbols = ["BTCUSDT", "ETHUSDT"]

db = SessionLocal()

for s in symbols:
    data = obtener_datos_binance(s)
    guardar_moneda(db, data)

db.close()
