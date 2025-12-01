# position_sizer.py - UPDATED UNTUK MATCH CONFIG ANDA
class PositionSizer:
    def __init__(self, config):
        self.config = config
        
        # Flexible config access - match dengan config.yaml ANDA
        try:
            # Akses risk config
            risk_config = config.get('risk', {})
            
            # Gunakan values dari config ANDA, dengan fallback defaults
            self.initial_capital = 100.0  # Default, karena tidak ada di config Anda
            self.risk_per_trade = 0.02    # Default
            self.max_position_size = risk_config.get('max_position_size', 0.1)
            self.min_position_size = 10.0  # Default
            self.leverage = 10            # Default
            self.max_leverage = 20        # Default
            
            # Additional from your config
            self.max_drawdown = risk_config.get('max_drawdown', 0.05)
            self.daily_loss_limit = risk_config.get('daily_loss_limit', 0.02)
            
        except Exception as e:
            print(f"⚠️ Config error, using defaults: {e}")
            self._set_defaults()
    
    def _set_defaults(self):
        """Set default values if config loading fails"""
        self.initial_capital = 100.0
        self.risk_per_trade = 0.02
        self.max_position_size = 0.1
        self.min_position_size = 10.0
        self.leverage = 10
        self.max_leverage = 20
        self.max_drawdown = 0.05
        self.daily_loss_limit = 0.02
    
    def calculate_position_size(self, entry_price, stop_loss):
        """Calculate position size based on risk management rules"""
        try:
            # Calculate risk amount (2% of capital)
            risk_amount = self.initial_capital * self.risk_per_trade
            
            # Calculate price difference (risk per unit)
            price_diff = abs(entry_price - stop_loss)
            if price_diff == 0:
                return self._zero_risk_position()
                
            # Calculate quantity based on risk
            quantity = risk_amount / price_diff
            
            # Apply position size limits from YOUR config
            position_size_usdt = quantity * entry_price
            position_size_usdt = max(
                self.min_position_size, 
                min(position_size_usdt, self.max_position_size)
            )
            
            # Recalculate quantity based on capped position size
            quantity = position_size_usdt / entry_price
            
            # Apply leverage safely
            leverage = min(self.leverage, self.max_leverage)
            
            return {
                'position_size_usdt': position_size_usdt,
                'quantity': quantity,
                'leverage': leverage,
                'risk_amount': risk_amount,
                'entry_price': entry_price,
                'stop_loss': stop_loss,
                'max_drawdown': self.max_drawdown,
                'daily_loss_limit': self.daily_loss_limit
            }
            
        except Exception as e:
            print(f"Error calculating position size: {e}")
            return self._zero_risk_position()
    
    def _zero_risk_position(self):
        """Return zero position when calculation fails"""
        return {
            'position_size_usdt': 0,
            'quantity': 0,
            'leverage': 1,
            'risk_amount': 0,
            'entry_price': 0,
            'stop_loss': 0,
            'max_drawdown': self.max_drawdown,
            'daily_loss_limit': self.daily_loss_limit
        }