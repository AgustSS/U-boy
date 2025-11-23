from pydantic import BaseModel
from datetime import datetime

class MonedaSchema(BaseModel):

    nombre: str
    fecha: datetime
    precio: float
    volumen24h: float
    max24h: float
    min24h: float
    trades24h: int
    open24h: float

class Config:

    from_attributes = True