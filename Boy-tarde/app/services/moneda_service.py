from sqlalchemy.orm import Session
from app.db.models import Moneda
from datetime import datetime

class MonedaService:

    @staticmethod
    def guardar_moneda(db: Session, data: dict):

        moneda = Moneda(**data)
        db.merge(moneda)
        db.commit()

        return moneda
    @staticmethod
    def obtener_moneda(db: Session, nombre: str):

        return db.query(Moneda).filter(Moneda.nombre == nombre).first()

    @staticmethod
    def obtener_ultimo_registro(db: Session, nombre: str):

        return(

            db.query(Moneda).filter(Moneda.nombre == nombre).order_by(Moneda.fecha.desc()).first
        )

    @staticmethod
    def filtrar_por_precio_minimo(db: Session, minimo:float):
        return(
            db.query(Moneda).filter(Moneda.precio >= minimo).order_by(Moneda.fecha.desc()).all()
        )
    
    @staticmethod
    def variacion_positiva(db: Session, nombre: str):
        return (
            db.query(Moneda)
            .filter(
                Moneda.nombre == nombre,
                Moneda.precio > Moneda.open24h
            )
            .order_by(Moneda.fecha.desc())
            .all()
        )
    
    @staticmethod
    def filtrar_rango_fechas(db: Session, nombre: str, inicio: datetime, fin: datetime):
        return (
            db.query(Moneda)
            .filter(
                Moneda.nombre == nombre,
                Moneda.fecha >= inicio,
                Moneda.fecha <= fin
            )
            .order_by(Moneda.fecha.asc())
            .all()
        )

    @staticmethod
    def ultimos_n_registros(db: Session, nombre: str, cantidad: int):
        return (
            db.query(Moneda)
            .filter(Moneda.nombre == nombre)
            .order_by(Moneda.fecha.desc())
            .limit(cantidad)
            .all()
        )