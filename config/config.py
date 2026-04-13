class Config:

    BASE_URL = "https://cdn-ind.testnet.deltaex.org"
    API_KEY = "Qq2vhYvusJUBRzTBb42C0B1C9bh0xR"
    API_SECRET = "iVrq55jfT0o03KJ6LeeVT8CPPnUYnU3rW71ozJmKqj06mXcrBUR86hqR13x8"

    INSTRUMENT = "BTCUSD"
    PRODUCT_ID = 84
    ORDER_SIZE = 10
    CANDLE_TIMEFRAME = '1m'

    TIMEFRAME_MAP = {
    "1m": "1min",
    "5m": "5min",
    "15m": "15min",
    "1h": "1H"
    }

    #RISK MANAGER
    MAX_TRADE_PER_DAY = 500
    MAX_POSITION_SIZE = 500