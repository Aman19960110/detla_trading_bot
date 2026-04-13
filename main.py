from config.config import Config
from market_data.historical_data import get_historical_data
from market_data.candle_builder import CandleBuilder
from market_data.websocket_client import DeltaWebSocket
from logger.log_client import get_logger
import logging
import threading
from event.event_loop import run_event_loop
from strategy.strategy import SMAStrategy
from order_manager.order_manager import OrderManager
from risk_manager.risk_manager import RiskManager


logger = get_logger('main','main.log',level=logging.INFO)





WEBSOCKET_URL = 'wss://socket-ind.testnet.deltaex.org'
config = Config()
logger.info(f"Config loaded | Instrument: {config.INSTRUMENT}, Timeframe: {config.CANDLE_TIMEFRAME}")

logger.debug("Fetching historical data...")
df = get_historical_data(symbol=config.INSTRUMENT,resolution=config.CANDLE_TIMEFRAME)
logger.debug(df.tail())

cb = CandleBuilder(df)
strategy = SMAStrategy(cb,2,5)
order_manager = OrderManager(config.API_KEY,config.API_SECRET,config.BASE_URL,config.PRODUCT_ID,config.ORDER_SIZE)
risk_manager = RiskManager(config.MAX_POSITION_SIZE,config.MAX_TRADE_PER_DAY)
event_thread = threading.Thread(
    target=run_event_loop,
    args=(cb,strategy,risk_manager,order_manager),
    daemon=True
)
event_thread.start()

ws_client = DeltaWebSocket(WEBSOCKET_URL,config.INSTRUMENT,cb)
ws_client.start()