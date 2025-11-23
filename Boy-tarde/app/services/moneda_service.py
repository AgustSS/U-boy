from sqlalchemy.orm import Session
from app.db.models import Moneda

def guardar_moneda(db: Session, data: dict):

    moneda = Moneda(**data)
    db.merge(moneda)
    db.commit()
    
    return moneda

def obtener_moneda(db: Session, nombre: str):

    return db.query(Moneda).filter(Moneda.nombre == nombre).first()