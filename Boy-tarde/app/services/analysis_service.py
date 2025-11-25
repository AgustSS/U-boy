import numpy as np
import pandas as pd

class AnalysisService:

    @staticmethod
    def ema(values, window):
        return pd.Series(values).ewm(span=window, adjust=False).mean().values

    @staticmethod
    def rsi(values, period=14):
        delta = np.diff(values)
        gain = np.where(delta > 0, delta, 0)
        loss = np.where(delta < 0, -delta, 0)

        avg_gain = pd.Series(gain).rolling(period).mean()
        avg_loss = pd.Series(loss).rolling(period).mean()

        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        return np.concatenate([[50] * period, rsi[period:]])

    @staticmethod
    def macd(values):
        ema12 = AnalysisService.ema(values, 12)
        ema26 = AnalysisService.ema(values, 26)
        macd_line = ema12 - ema26
        signal_line = pd.Series(macd_line).ewm(span=9, adjust=False).mean().values
        histogram = macd_line - signal_line
        return macd_line, signal_line, histogram

    @staticmethod
    def generate_indicator_signals(values):
        """ Devuelve señales Buy / Sell basadas en indicadores """

        ema20 = AnalysisService.ema(values, 20)
        ema50 = AnalysisService.ema(values, 50)
        rsi = AnalysisService.rsi(values)
        macd_line, signal_line, hist = AnalysisService.macd(values)

        signals = {}

        # EMA20 vs EMA50
        if ema20[-1] > ema50[-1] and ema20[-2] <= ema50[-2]:
            signals["ema_cross"] = "BUY"
        elif ema20[-1] < ema50[-1] and ema20[-2] >= ema50[-2]:
            signals["ema_cross"] = "SELL"
        else:
            signals["ema_cross"] = "HOLD"

        # RSI
        if rsi[-1] < 30:
            signals["rsi"] = "BUY"
        elif rsi[-1] > 70:
            signals["rsi"] = "SELL"
        else:
            signals["rsi"] = "HOLD"

        # MACD
        if macd_line[-1] > signal_line[-1] and macd_line[-2] <= signal_line[-2]:
            signals["macd"] = "BUY"
        elif macd_line[-1] < signal_line[-1] and macd_line[-2] >= signal_line[-2]:
            signals["macd"] = "SELL"
        else:
            signals["macd"] = "HOLD"

        return {
            "ema20": float(ema20[-1]),
            "ema50": float(ema50[-1]),
            "rsi": float(rsi[-1]),
            "macd": float(macd_line[-1]),
            "signal": float(signal_line[-1]),
            "indicator_signals": signals
        }
