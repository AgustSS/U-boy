from sqlalchemy import Column, String, DateTime, DECIMAL, Integer
from app.db.database import Base

class Moneda(Base):
    __tablename__ = "moneda"

    id = Column(Integer, primary_key=True, autoincrement=True)

    nombre = Column(String(20), nullable=False)
    fecha = Column(DateTime, nullable=False, index=True)
    precio = Column(DECIMAL(15, 5))
    volumen24h = Column(DECIMAL(15, 7))
    max24h = Column(DECIMAL(15, 7))
    min24h = Column(DECIMAL(15, 7))
    trades24h = Column(Integer)
    open24h = Column(DECIMAL(15, 7))
