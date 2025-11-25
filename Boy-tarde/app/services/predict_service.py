from fastapi import BackgroundTasks
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import numpy as np
import torch
import os

from app.red_neuronal.download_data import descargar_data
from app.red_neuronal.poblar_db import insertar_mes
from app.services.analysis_service import AnalysisService
from app.red_neuronal.model import CryptoCNN
from app.db.models import Moneda
import joblib


class PredictService:

    model = None
    scaler = None

    def load_model():
        if PredictService.model is None:

            # --- RUTAS ABSOLUTAS SEGURAS ---
            base_path = os.path.dirname(os.path.abspath(__file__))  
            model_path = os.path.normpath(os.path.join(base_path, "..", "red_neuronal", "crypto_cnn.pth"))
            scaler_path = os.path.normpath(os.path.join(base_path, "..", "red_neuronal", "scaler.pkl"))

            print("Cargando modelo desde:", model_path)
            print("Cargando scaler desde:", scaler_path)

            # --- CARGAR MODELO ---
            model = CryptoCNN()
            state = torch.load(model_path, map_location="cpu")
            model.load_state_dict(state)
            model.eval()

            # --- CARGAR SCALER ---
            scaler = joblib.load(scaler_path)

            PredictService.model = model
            PredictService.scaler = scaler

    @staticmethod
    def update_database():
        print("📌 Actualizando datos de Binance...")
        descargar_data()
        insertar_mes()
        print("✔ Datos actualizados")

    @staticmethod
    def predict_next_price(db: Session, symbol: str, background_tasks: BackgroundTasks):

        # 1. Verificar último registro
        last_row = (
            db.query(Moneda)
            .filter(Moneda.nombre == symbol)
            .order_by(Moneda.fecha.desc())
            .first()
        )

        if last_row:
            diff = datetime.utcnow() - last_row.fecha
            if diff > timedelta(hours=5):
                print("⚠ Últimos datos muy viejos → Se programará actualización en background")
                background_tasks.add_task(PredictService.update_database)

        # 2. Cargar modelo y scaler
        PredictService.load_model()

        # 3. Obtener últimos datos disponibles
        rows = (
            db.query(Moneda)
            .filter(Moneda.nombre == symbol)
            .order_by(Moneda.fecha.desc())
            .limit(200)
            .all()
        )
        rows = rows[::-1]

        prices = np.array([r.precio for r in rows], dtype=float)

        # IA
        scaled = PredictService.scaler.transform(prices[-120:].reshape(-1, 1)).flatten()

        X = torch.tensor(scaled, dtype=torch.float32).unsqueeze(0).unsqueeze(0)
        pred_scaled = PredictService.model(X).item()
        predicted_price = PredictService.scaler.inverse_transform([[pred_scaled]])[0][0]

        current_price = prices[-1]
        variation = (predicted_price - current_price) / current_price * 100

        indicators = AnalysisService.generate_indicator_signals(prices)

        votes = [
            "BUY" if variation > 1 else "SELL" if variation < -1 else "HOLD",
            indicators["indicator_signals"]["ema_cross"],
            indicators["indicator_signals"]["rsi"],
            indicators["indicator_signals"]["macd"],
        ]

        action = max(set(votes), key=votes.count)

        return {
            "symbol": symbol,
            "current_price": float(current_price),
            "predicted_price": float(predicted_price),
            "variation_percent": float(variation),
            "indicators": indicators,
            "action": action,
            "db_updated": diff > timedelta(hours=5) if last_row else True
        }
