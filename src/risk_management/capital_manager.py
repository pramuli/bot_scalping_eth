class CapitalManager:
    def __init__(self, config):
        self.config = config['risk']
        self.initial_capital = self.config['initial_capital']  # ✅ $100 deposit
        self.current_capital = self.initial_capital
        self.used_capital = 0.0
        
    def get_available_capital(self):
        """Hitung capital yang masih available untuk trading"""
        max_usable = self.initial_capital * self.config['max_capital_usage']  # $80
        available = max_usable - self.used_capital
        return max(available, 0)
    
    def can_open_trade(self, required_capital):
        """Cek apakah bisa open trade dengan capital yang ada"""
        available = self.get_available_capital()
        return available >= required_capital
    
    def update_capital_after_trade(self, trade_size, profit_loss):
        """Update capital setelah trade selesai"""
        self.used_capital -= trade_size  # Kembalikan capital yang dipakai
        self.current_capital += profit_loss  # Update deposit dengan PnL
        
        # Log deposit changes
        print(f"💰 DEPOSIT UPDATE: ${self.current_capital:.2f} "
              f"({profit_loss:+.2f} PnL)")  