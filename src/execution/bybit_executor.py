class BybitExecutor:
    def set_stop_loss_take_profit(self, symbol: str, side: str, quantity: float, 
                                 entry_price: float, sl_price: float, tp_price: float):
        """Set Stop Loss & Take Profit di Bybit"""
        
        # Bybit specific parameters
        params = {
            'stopLoss': str(sl_price),
            'takeProfit': str(tp_price),
            'timeInForce': 'GoodTillCancel',
            'reduceOnly': True,
            'closeOnTrigger': True
        }
        
        try:
            # Untuk Bybit, bisa set SL/TP langsung di main order
            order = self.exchange.create_order(
                symbol=symbol,
                type='market',
                side=side,
                amount=quantity,
                params=params
            )
            return order
        except Exception as e:
            print(f"❌ Error setting SL/TP: {e}")
            # Fallback: set SL/TP sebagai separate orders
            return self.set_separate_sl_tp(symbol, side, quantity, sl_price, tp_price)