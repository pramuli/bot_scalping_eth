# risk_monitor.py - UPDATED UNTUK MATCH CONFIG ANDA
import time

class RiskMonitor:
    def __init__(self, config):
        self.config = config
        
        # Match dengan config structure ANDA
        risk_config = config.get('risk', {})
        
        self.initial_capital = 100.0  # Default
        self.max_daily_trades = 5     # Default
        self.max_daily_loss = risk_config.get('daily_loss_limit', 0.02)
        self.max_drawdown = risk_config.get('max_drawdown', 0.05)
        
        # State tracking
        self.daily_pnl = 0.0
        self.trades_today = 0
        self.daily_start_time = time.time()
        self.trade_history = []
        
    def get_risk_status(self):
        """Get current risk status"""
        daily_loss_percent = abs(self.daily_pnl) / self.initial_capital if self.daily_pnl < 0 else 0
        
        return {
            'daily_pnl': self.daily_pnl,
            'daily_pnl_percent': (self.daily_pnl / self.initial_capital) * 100,
            'trades_today': self.trades_today,
            'trades_remaining': max(0, self.max_daily_trades - self.trades_today),
            'daily_loss_percent': daily_loss_percent,
            'max_daily_loss_exceeded': daily_loss_percent > self.max_daily_loss,
            'max_drawdown': self.max_drawdown,
            'can_trade': self._can_execute_trade(),
            'initial_capital': self.initial_capital
        }
    
    def can_execute_trade(self):
        """Check if trading is allowed"""
        status = self.get_risk_status()
        return {
            'can_trade': status['can_trade'],
            'reason': 'Daily trade limit reached' if not status['can_trade'] else 'OK',
            'trades_remaining': status['trades_remaining']
        }
    
    def record_trade(self, pnl, position_size, symbol):
        """Record a completed trade"""
        self.daily_pnl += pnl
        self.trades_today += 1
        
        trade_record = {
            'timestamp': time.time(),
            'symbol': symbol,
            'pnl': pnl,
            'position_size': position_size,
            'daily_pnl': self.daily_pnl
        }
        self.trade_history.append(trade_record)
        
        print(f"📊 Trade recorded: {symbol} PnL=${pnl:.2f}")
    
    def _can_execute_trade(self):
        """Internal method to check trade eligibility"""
        if self.trades_today >= self.max_daily_trades:
            return False
            
        daily_loss_percent = abs(self.daily_pnl) / self.initial_capital if self.daily_pnl < 0 else 0
        if daily_loss_percent > self.max_daily_loss:
            return False
            
        return True
    
    def reset_daily_stats(self):
        """Reset daily statistics (call this at market open)"""
        self.daily_pnl = 0.0
        self.trades_today = 0
        self.daily_start_time = time.time()
        print("🔄 Daily risk stats reset")