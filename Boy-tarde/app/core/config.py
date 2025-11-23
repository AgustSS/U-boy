from dotenv import load_dotenv
import os

load_dotenv()  # carga variables desde .env

BINANCE_KEY = os.getenv("BINANCE_KEY")
BINANCE_SECRET = os.getenv("BINANCE_SECRET")
