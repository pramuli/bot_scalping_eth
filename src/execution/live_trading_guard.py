class LiveTradingGuard:
    def __init__(self, config):
        self.config = config
        self.live_trading_enabled = False
        self.max_daily_loss_live = 0.02  # 2% max loss di live
        
    def enable_live_trading(self, confirmation_code: str = None):
        """Enable live trading dengan confirmation"""
        if confirmation_code != "CONFIRM_LIVE_123":
            raise Exception("Invalid confirmation code for live trading")
            
        self.live_trading_enabled = True
        self.logger.warning("🚀 LIVE TRADING ENABLED - REAL MONEY AT RISK!")
        
    def validate_live_trade(self, position_size: float) -> bool:
        """Validate trade untuk live trading"""
        if not self.live_trading_enabled:
            return False
            
        # Additional checks untuk live trading
        if position_size > 1000:  # Max $1000 per trade di live
            self.logger.error("Position size too large for live trading")
            return False
            
        return True