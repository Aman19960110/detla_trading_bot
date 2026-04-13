import pandas as pd
from config.config import Config
from logger.log_client import get_logger
import logging

logger = get_logger("CandleBuilder", "candle_builder.log", level=logging.INFO)

config = Config()
class CandleBuilder:
    
    def __init__(self,candle_df,timeframe=Config.CANDLE_TIMEFRAME):
        self.config = Config()
        self.candle = candle_df.copy()
        self.timeframe = config.TIMEFRAME_MAP[timeframe]

        self.last_candle_time = self.candle.iloc[-1]['time']

    def _get_candle_time(self,timestamp):
        return pd.to_datetime(timestamp,unit='s',utc=True).floor(self.timeframe)

    def on_tick(self, price, timestamp):
        logger.debug(f"Incoming tick | price={price}, timestamp={timestamp}")
        tick_time = self._get_candle_time(timestamp)

        if tick_time == self.last_candle_time:
            idx = self.candle.index[-1]

            self.candle.at[idx, "close"] = price
            self.candle.at[idx, "high"] = max(self.candle.at[idx, "high"], price)
            self.candle.at[idx, "low"] = min(self.candle.at[idx, "low"], price)

        elif tick_time > self.last_candle_time:

            next_time = self.last_candle_time
            last_close = self.candle.iloc[-1]["close"]
            logger.info(f"New candle created at {next_time}")

            while next_time < tick_time:
                next_time = next_time + pd.Timedelta(self.timeframe)

                new_candle = {
                    "time": next_time,
                    "open": last_close,
                    "high": last_close,
                    "low": last_close,
                    "close": last_close,
                    "volume": 0
                }

                self.candle = pd.concat(
                    [self.candle, pd.DataFrame([new_candle])],
                    ignore_index=True
                )

            self.last_candle_time = self.candle.iloc[-1]['time']
            logger.debug(f"Updated candle: {self.candle.iloc[-1].to_dict()}")
            return "NEW_CANDLE"

        return "UPDATE"