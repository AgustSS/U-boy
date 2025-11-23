# Prototipo A: lectura de excel.

import pandas as pd
import numpy as np
import openpyxl
from datetime import datetime
from openai import OpenAI

# === CONFIGURACIÓN ===
ARCHIVO = r"C:\Users\user\OneDrive\Un-Boy\crypto_base.xlsm"
SYMBOL = "BTCUSDT"

# === LECTURA DE DATOS ===
df = pd.read_excel(ARCHIVO, sheet_name="Datos")

# Ordenar por fecha por si acaso
df = df.sort_values("FechaHora")

# === CÁLCULO DE INDICADORES TÉCNICOS ===

# Promedio móvil (MA)
df["MA_20"] = df["Precio"].rolling(window=20).mean()

# RSI (básico)
delta = df["Precio"].diff()
ganancia = np.where(delta > 0, delta, 0)
perdida = np.where(delta < 0, -delta, 0)
media_g = pd.Series(ganancia).rolling(window=14).mean()
media_p = pd.Series(perdida).rolling(window=14).mean()
rs = media_g / media_p
df["RSI"] = 100 - (100 / (1 + rs))

# MACD
ema12 = df["Precio"].ewm(span=12, adjust=False).mean()
ema26 = df["Precio"].ewm(span=26, adjust=False).mean()
df["MACD"] = ema12 - ema26
df["Signal"] = df["MACD"].ewm(span=9, adjust=False).mean()

# Bandas de Bollinger
df["BB_MA"] = df["Precio"].rolling(window=20).mean()
df["BB_STD"] = df["Precio"].rolling(window=20).std()
df["BB_Upper"] = df["BB_MA"] + 2 * df["BB_STD"]
df["BB_Lower"] = df["BB_MA"] - 2 * df["BB_STD"]

# === PUNTAJE POR INDICADOR ===
score_ma = np.sign(df["Precio"].iloc[-1] - df["MA_20"].iloc[-1]) * 1
score_rsi = 1 if df["RSI"].iloc[-1] < 30 else (-1 if df["RSI"].iloc[-1] > 70 else 0)
score_macd = 1 if df["MACD"].iloc[-1] > df["Signal"].iloc[-1] else -1
score_bb = 1 if df["Precio"].iloc[-1] < df["BB_Lower"].iloc[-1] else (-1 if df["Precio"].iloc[-1] > df["BB_Upper"].iloc[-1] else 0)
score_vol = 0  # luego puedes definir uno por volumen
score_total = score_ma + score_rsi + score_macd + score_bb + score_vol

# === ANÁLISIS CON IA ===
client = OpenAI(api_key="TU_API_KEY_DE_OPENAI")

prompt = f"""
Eres un asistente financiero. Analiza estos indicadores para {SYMBOL}:
MA: {score_ma}, RSI: {df['RSI'].iloc[-1]:.2f}, MACD: {df['MACD'].iloc[-1]:.4f}, Señal: {df['Signal'].iloc[-1]:.4f}, Score Total: {score_total}.
Sugiere una recomendación (COMPRA, VENDE o MANTENER) y explica brevemente la razón.
"""

resp = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}],
    )

interpretacion = resp.choices[0].message.content.strip()

# === CALCULAR PARÁMETROS DE OPERACIÓN ===
entrada = float(df["Precio"].iloc[-1])
stop = round(entrada * 0.98, 2)
objetivo = round(entrada * 1.03, 2)
riesgo = 2.0
tam_pos = 0.1
confianza = f"{int(min(abs(score_total) * 25, 100))}%"
recomendacion = "COMPRA" if score_total > 0 else ("VENDE" if score_total < 0 else "MANTENER")

# === GUARDAR EN HOJA "Analisis" ===
def registrar_analisis_completo(
    symbol, score_ma, score_rsi, score_macd, score_bb, score_vol, score_total,
    recomendacion, confianza, entrada, stop, objetivo, riesgo, tam_pos, interpretacion
):
    try:
        wb = openpyxl.load_workbook(ARCHIVO)
        if "Analisis" not in wb.sheetnames:
            ws = wb.create_sheet("Analisis")
            ws.append([
                "FechaHora", "Activo", 
                "Score_MA", "Score_RSI", "Score_MACD", "Score_BB", "Score_Volumen", "Score_Total",
                "Recomendación", "Confianza", 
                "Entrada", "Stop", "Objetivo", 
                "Riesgo%", "Tamaño_Posición", "Interpretación"
            ])
        else:
            ws = wb["Analisis"]

        ws.append([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            symbol,
            score_ma, score_rsi, score_macd, score_bb, score_vol, score_total,
            recomendacion, confianza,
            entrada, stop, objetivo,
            riesgo, tam_pos, interpretacion
        ])
        wb.save(ARCHIVO)
        print("Registro completo guardado en hoja 'Analisis'.")
    except Exception as e:
        print("Error al registrar el análisis:", e)

registrar_analisis_completo(
    SYMBOL, score_ma, score_rsi, score_macd, score_bb, score_vol, score_total,
    recomendacion, confianza, entrada, stop, objetivo, riesgo, tam_pos, interpretacion
)
