

class SMAStrategy:
    
    def __init__(self,candle_builder,short_window,long_window):
        self.cb = candle_builder
        self.short_window = short_window
        self.long_window = long_window

    def generate_signal(self):

        df = self.cb.candle

        if len(df) < self.long_window:
            return None

        df["sma_short"] = df["close"].rolling(self.short_window).mean()
        df["sma_long"] = df["close"].rolling(self.long_window).mean()

        latest = df.iloc[-2]   # 🔥 use closed candle
        prev = df.iloc[-3]

        # Golden cross
        if prev["sma_short"] < prev["sma_long"] and latest["sma_short"] > latest["sma_long"]:
            return {"type": "SIGNAL", "action": "BUY"}

        # Death cross
        if prev["sma_short"] > prev["sma_long"] and latest["sma_short"] < latest["sma_long"]:
            return {"type": "SIGNAL", "action": "SELL"}

        return None