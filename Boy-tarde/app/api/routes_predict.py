from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.services.predict_service import PredictService

router = APIRouter(prefix="/predict", tags=["Predicción"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/predict/{symbol}")
def predict_price(symbol: str, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    return PredictService.predict_next_price(db, symbol, background_tasks)
