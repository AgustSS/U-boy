from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.schemas.moneda_schema import MonedaSchema
from app.services.moneda_service import MonedaService
from datetime import datetime




moneda = MonedaService()
router = APIRouter(prefix="/moneda")

def get_db():

    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/{nombre}", response_model=MonedaSchema)
def get_moneda(nombre: str, db: Session = Depends(get_db)):
    return moneda.obtener_moneda(db, nombre)

def get_ultimo(nombre: str, db: Session = Depends(get_db)):
    data = moneda.obtener_ultimo_registro(db, nombre)
    if not data:
        raise HTTPException(404, "No hay registros para esa moneda")
    return data

@router.get("/precio-minimo/{minimo}")
def get_por_precio(minimo: float, db: Session = Depends(get_db)):
    return moneda.filtrar_por_precio_minimo(db, minimo)

@router.get("/variacion-positiva/{nombre}")
def get_variacion(nombre: str, db: Session = Depends(get_db)):
    return moneda.variacion_positiva(db, nombre)

@router.get("/rango-fechas/{nombre}")
def get_rango(nombre: str, inicio: str, fin: str, db: Session = Depends(get_db)):
    inicio_dt = datetime.fromisoformat(inicio)
    fin_dt = datetime.fromisoformat(fin)
    return moneda.filtrar_rango_fechas(db, nombre, inicio_dt, fin_dt)

@router.get("/ultimos/{nombre}/{cantidad}")
def get_ultimos(nombre: str, cantidad: int, db: Session = Depends(get_db)):
    return moneda.ultimos_n_registros(db, nombre, cantidad)