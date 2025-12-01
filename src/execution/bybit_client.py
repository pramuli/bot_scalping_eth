"""
Bybit Demo Trading Client using CCXT - V3 API
"""
import ccxt
import yaml

class BybitDemoClient:
    def __init__(self):
        # Load API keys
        with open('config/api_keys.yaml', 'r') as f:
            api_config = yaml.safe_load(f)
        
        with open('config/config.yaml', 'r') as f:
            self.config = yaml.safe_load(f)
        
        # Initialize Bybit with CCXT - Force V3
        self.exchange = ccxt.bybit({
            'apiKey': api_config['api_key'],
            'secret': api_config['api_secret'],
            'sandbox': True,
            'options': {
                'defaultType': 'spot',  # Force spot trading
            }
        })
        
        self.symbol = 'ETH/USDT'  # Format CCXT
    
    def get_balance(self):
        """Get USDT balance"""
        try:
            balance = self.exchange.fetch_balance({'type': 'spot'})
            return float(balance['USDT']['free'])
        except Exception as e:
            print(f"Error getting balance: {e}")
            return 0
    
    def get_current_price(self):
        """Get current price"""
        try:
            ticker = self.exchange.fetch_ticker(self.symbol)
            return float(ticker['last'])
        except Exception as e:
            print(f"Error getting price: {e}")
            return 0
    
    def get_klines(self, interval='1m', limit=100):
        """Get historical klines data"""
        try:
            ohlcv = self.exchange.fetch_ohlcv(self.symbol, interval, limit=limit)
            return ohlcv
        except Exception as e:
            print(f"Error getting klines: {e}")
            return []