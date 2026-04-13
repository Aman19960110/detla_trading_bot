import websocket
import json
from logger.log_client import get_logger
import logging
from event.event_queue import event_queue


logger = get_logger("WebSocket", "websocket.log", level=logging.INFO)



class DeltaWebSocket:

    def __init__(self, url, symbol, candle_builder):
        self.url = url
        self.symbol = symbol
        self.cb = candle_builder

    def on_message(self, ws, message):
        data = json.loads(message)
        logger.debug(data)  

        if data.get('type') != 'v2/ticker':
            return

        try:
            price = float(data['close'])

            # microseconds → seconds
            timestamp = int(data['timestamp']) // 1_000_000

            event = {
                'type': "TICK",
                'price': price,
                'timestamp': timestamp
            }

            event_queue.put(event)


        except Exception as e:
            logger.error(f"Error processing message: {e}", exc_info=True)
           

    def on_open(self, ws):
        logger.info("Connected to Delta WebSocket")

        subscribe_msg = {
            'type': 'subscribe',
            'payload': {
                'channels': [
                    {
                        'name': 'v2/ticker',   # ✅ FIXED
                        'symbols': [self.symbol]
                    }
                ]
            }
        }

        ws.send(json.dumps(subscribe_msg))

    def on_error(self, ws, error):
        logger.error(f"Error processing message: {e}", exc_info=True)

    def on_close(self, ws, close_status_code, close_msg):
        logger.warning("WebSocket connection closed")

    def start(self):
        self.ws_app = websocket.WebSocketApp(
            self.url,
            on_message=self.on_message,
            on_open=self.on_open,
            on_error=self.on_error,
            on_close=self.on_close
        )

        self.ws_app.run_forever()