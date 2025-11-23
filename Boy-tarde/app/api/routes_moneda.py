from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.schemas.moneda_schema import MonedaSchema
from app.services.moneda_service import obtener_moneda


router = APIRouter(prefix="/moneda")

def get_db():

    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/{nombre}", response_model=MonedaSchema)
def get_moneda(nombre: str, db: Session = Depends(get_db)):
    return obtener_moneda(db, nombre)



