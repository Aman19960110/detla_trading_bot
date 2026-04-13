from logger.log_client import get_logger
from delta_rest_client import DeltaRestClient, OrderType

import logging

logger = get_logger("order_manager", "order_manager.log", level=logging.INFO)

class OrderManager:
    
    def __init__(self,api_key,api_secret,base_url,product_id,size):
        self.client = DeltaRestClient(
            base_url = base_url,
            api_key = api_key,
            api_secret = api_secret
        )
        self.product_id = product_id
        self.size = size
        self.position = None

    def handle_signal(self,signal,product_id):
        action = signal['action']
        
        success = self.place_order(action.lower())

        if success:
            return True   
        else:
            return False

        pos,size = self.get_position(self.product_id)
        print(f"📊 Exchange Position: {pos}, Size: {size}")

        self.position = pos
        

    def place_order(self,side):
        try:
            response = self.client.place_order(
                product_id = self.product_id,
                size= self.size,
                side = side,
                order_type = OrderType.MARKET
            )

            print("📤 Order placed:", response)
            if response:
                return True
            return False


        except Exception as e:
            print("❌ Order error:", e)
            return False

    def get_position(self,product_id):
        try:
            position = self.client.get_position(product_id)
            actual_entry_price = position['entry_price']
            size = position['size']
            if size > 0:
                return 'LONG',size
            elif size < 0:
                return 'SHORT',size

            return 'Flat',0

        except Exception as e:
            print('position fetch error: ',e)
            return 'UNKNOWN',0
