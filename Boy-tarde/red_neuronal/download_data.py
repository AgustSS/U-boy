from binance.client import Client
import pandas as pd
import os

API_KEY = os.getenv("BINANCE_KEY")
API_SECRET = os.getenv("BINANCE_SECRET")

client = Client(API_KEY, API_SECRET)

def descargar_data(symbol="BTCUSDT", interval=Client.KLINE_INTERVAL_1MINUTE, dias=30):

    klines = client.get_historical_klines(symbol, interval, f"{dias} day ago UTC")

    df = pd.DataFrame(klines, columns=[
        "open_time","open","high","low","close","volume",
        "close_time","quote_volume","n_trades","taker_buy_base",
        "taker_buy_quote","ignore"
    ])

    df["open"] = df["open"].astype(float)
    df["high"] = df["high"].astype(float)
    df["low"] = df["low"].astype(float)
    df["close"] = df["close"].astype(float)
    df["volume"] = df["volume"].astype(float)
    df["open_time"] = pd.to_datetime(df["open_time"], unit='ms')

    df.to_csv("train_data.csv", index=False)
    print("✔️ Datos guardados en train_data.csv")

    return df

if __name__ == "__main__":
    descargar_data()
