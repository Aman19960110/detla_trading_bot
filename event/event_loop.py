from event.event_queue import event_queue
from logger.log_client import get_logger
import logging

logger = get_logger("event_loop", "event_loop.log", level=logging.INFO)


def run_event_loop(candle_builder,strategy,risk_manager,order_manager):
    while True:
        event = event_queue.get()

        if event['type'] == 'TICK':

            price = event['price']

            sl_signal = risk_manager.check_stop_loss(price)
            if sl_signal:
                order_manager.handle_signal(sl_signal)
                risk_manager.update_position(sl_signal,price)


            result = candle_builder.on_tick(
                event['price'],
                event['timestamp']
            )

            if result == 'NEW_CANDLE':
                logger.info("🟢 New Candle Formed")
                logger.info(candle_builder.candle.tail(3))

                signal = strategy.generate_signal()

                if signal:
                    logger.info(f"🚀 SIGNAL: {signal}")
                    approved_signal = risk_manager.check_risk(signal)
                    if approved_signal:
                        success = order_manager.handle_signal(approved_signal,order_manager.product_id)
                        if success:
                            risk_manager.update_position(approved_signal,price)
                        else:
                            print("⚠️ Order failed → position NOT updated")