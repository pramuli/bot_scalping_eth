class TradingEngine:
    def manage_open_position(self, position, current_price):
        """Manage open position berdasarkan market movement"""
        
        # Hitung unrealized PnL
        unrealized_pnl = self.calculate_unrealized_pnl(position, current_price)
        
        # SCENARIO 1: PROFIT (Market sesuai prediksi)
        if unrealized_pnl > 0:
            return self.manage_profiting_trade(position, current_price, unrealized_pnl)
        
        # SCENARIO 2: LOSS (Market tidak sesuai prediksi)  
        else:
            return self.manage_losing_trade(position, current_price, unrealized_pnl)
    
    def manage_profiting_trade(self, position, current_price, pnl):
        """Market sesuai prediksi - biarkan profit run"""
        
        # 1. Trail stop loss (naikkan SL mengikuti price)
        new_stop_loss = self.calculate_trailing_stop(position, current_price)
        
        # 2. Take partial profit di level tertentu
        if pnl >= position['entry_value'] * 0.02:  # 2% profit
            self.take_partial_profit(position, 0.3)  # Take 30% profit
            
        # 3. Close di target final
        if current_price >= position['take_profit']:
            self.close_position(position, "TAKE_PROFIT_TARGET")
            return "PROFIT_TARGET_HIT"
            
        return "HOLDING_PROFIT"
    
    def manage_losing_trade(self, position, current_price, pnl):
        """Market tidak sesuai prediksi - batasi loss"""
        
        # 1. Stop loss triggered
        if current_price <= position['stop_loss']:
            self.close_position(position, "STOP_LOSS_TRIGGERED")
            return "STOP_LOSS_HIT"
            
        # 2. Emergency stop jika loss terlalu cepat
        time_in_trade = time.time() - position['entry_time']
        if time_in_trade < 300 and pnl < -0.05:  # 5% loss dalam 5 menit
            self.close_position(position, "EMERGENCY_STOP")
            return "EMERGENCY_STOP"
            
        # 3. Add cooldown setelah close loss
        if abs(pnl) > position['entry_value'] * 0.03:  # 3% loss
            self.cooldown_period = 600  # 10 menit cooldown
            
        return "HOLDING_LOSS" 