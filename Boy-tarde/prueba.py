from app.db.database import SessionLocal
from app.db.models import Moneda

db = SessionLocal()
res = db.query(Moneda).all()
print(res)
