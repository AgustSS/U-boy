from fastapi import FastAPI
from app.api.routes_binance import router as binance_router
from app.api.routes_moneda import router as moneda_router
from app.api.routes_predict import router as predict_router
from app.db.database import Base, engine
from app.db.models import Moneda
from app.scheduler import iniciar_scheduler

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(binance_router)
app.include_router(moneda_router)
app.include_router(predict_router)

@app.on_event("startup")
def startup_event():
    iniciar_scheduler()
