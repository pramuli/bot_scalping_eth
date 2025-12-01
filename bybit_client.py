# bybit_client.py - FIXED VERSION
import os
import ccxt
import yaml

class BybitDemoClient:
    def __init__(self):
        # FIX PATH - file sudah di dalam bot_scalping_eth
        base_dir = os.path.dirname(os.path.abspath(__file__))
        config_dir = os.path.join(base_dir, 'config')
        
        print(f"🔧 Config path: {config_dir}")
        
        # DEMO MODE FALLBACK
        self.exchange = None  # Default demo mode
        self.symbol = 'ETH/USDT'
        self.config = {'trading': {'symbol': 'ETH/USDT'}}
        
        try:
            # Load API keys
            api_keys_path = os.path.join(config_dir, 'api_keys.yaml')
            with open(api_keys_path, 'r') as f:
                api_config = yaml.safe_load(f) or {}  # Ensure not None
            
            # VALIDATE api_config
            if not api_config or 'api_key' not in api_config:
                print("❌ API key not found in config, using DEMO MODE")
                return  # Stay in demo mode
            
            # Load main config
            config_path = os.path.join(config_dir, 'config.yaml')
            with open(config_path, 'r') as f:
                self.config = yaml.safe_load(f) or {}
            
            # Initialize Bybit - ONLY if we have valid API keys
            self.exchange = ccxt.bybit({
                'apiKey': api_config['api_key'],
                'secret': api_config['api_secret'],
                'sandbox': False,
                'adjustForTimeDifference': True,
            })
            
            self.symbol = self.config.get('trading', {}).get('symbol', 'ETH/USDT')
            print("✅ Bybit Demo Client initialized successfully")
            
        except Exception as e:
            print(f"❌ Error initializing Bybit client: {e}")
            print("🟡 Falling back to DEMO MODE")
            self.exchange = None  # Demo mode fallback
    
    def get_balance(self, asset='USDT'):
        """Get balance - works in both demo and live mode"""
        if self.exchange is None:
            # Demo mode - return fake balance
            print("🟡 DEMO MODE - Returning fake balance")
            return 1000.0  # Demo balance
        
        try:
            balance = self.exchange.fetch_balance()
            return balance['total'].get(asset, 0)
        except Exception as e:
            print(f"Error getting balance: {e}")
            return 0

    def create_order(self, side, quantity, price=None):
        """Create market order - demo mode safe"""
        if self.exchange is None:
            # Demo mode - just log, don't execute
            print(f"🟡 DEMO MODE - Would {side} {quantity} {self.symbol}")
            return {'id': 'demo_order', 'status': 'closed'}
        
        try:
            order = self.exchange.create_order(
                symbol=self.symbol,
                type='market',
                side=side.lower(),
                amount=quantity
            )
            return order
        except Exception as e:
            print(f"Error creating order: {e}")
            return None