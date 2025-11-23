from sqlalchemy import Column, String, DateTime, DECIMAL, Integer
from app.db.database import Base

class Moneda(Base):

    __tablename__ = "moneda"

    nombre = Column(String(20), primary_key=True)
    fecha = Column(DateTime, nullable=False)
    precio = Column(DECIMAL(15, 5))
    volumen24h = Column(DECIMAL(15, 7))
    max24h = Column(DECIMAL(15, 7))
    min24h = Column(DECIMAL(15, 7))
    trades24h = Column(Integer)
    open24h = Column(DECIMAL(15, 7))