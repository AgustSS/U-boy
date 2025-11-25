import pandas as pd
from sqlalchemy.orm import Session
from app.db.database import SessionLocal, engine, Base
from app.db.models import Moneda
from datetime import datetime

# Asegurar que las tablas existen
Base.metadata.create_all(bind=engine)

# Cargar datos de Binance
df = pd.read_csv("app/red_neuronal/train_data.csv")

def insertar_mes(symbol="BTCUSDT"):
    db: Session = SessionLocal()

    registros = []

    for _, row in df.iterrows():
        registro = Moneda(
            nombre=symbol,
            fecha=pd.to_datetime(row["open_time"]),
            precio=row["close"],
            volumen24h=row["volume"],
            max24h=row["high"],
            min24h=row["low"],
            trades24h=row["n_trades"],
            open24h=row["open"]
        )
        registros.append(registro)

    db.add_all(registros)
    db.commit()
    db.close()
