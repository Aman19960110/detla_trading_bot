

class RiskManager:
    def __init__(self,max_position_size=10,max_trades_per_day = 10,stop_loss_pct=0.5):
        self.max_position_size = max_position_size
        self.max_trade_per_day = max_trades_per_day
        self.stop_loss_pct = stop_loss_pct

        self.current_position = 0
        self.trades_today = 0

        self.entry_price = None

    def check_risk(self,signal):
        if self.trades_today >= self.max_trade_per_day:
            print("⚠️ Max trades reached")
            return None

        action = signal['action']

        if action == 'BUY':
            if self.current_position >= self.max_position_size:
                print("⚠️ Max long position reached")
                return None

            return signal

        if action == 'SELL':
            if self.current_position <=  -self.max_position_size:
                print("⚠️ Max short position reached")
                return None

            return signal

        return None

    def update_position(self,signal,price):
        action = signal['action']

        if action == "BUY":
            self.current_position += 1
            self.entry_price = price

        elif action == "SELL":
            self.current_position -= 1
            self.entry_price = price
        
        self.trades_today += 1

        print(f"📊 Position: {self.current_position}, Entry: {self.entry_price}")

    def check_stop_loss(self, current_price):

        if self.current_position == 0 or self.entry_price is None:
            return None
        
        pnl_pct = ((current_price - self.entry_price) / self.entry_price) * 100

        # For SHORT positions
        if self.current_position < 0:
            pnl_pct *= -1

        print(f"📊 PnL: {pnl_pct:.2f}%")

        if pnl_pct < -self.stop_loss_pct:
            print("🛑 Stop Loss Triggered")

            return {
                "type": "SIGNAL",
                "action": "SELL" if self.current_position > 0 else "BUY"
            }

        return None

