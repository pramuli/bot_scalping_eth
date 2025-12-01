# main.py - UPDATED WITH SCALPING STRATEGY
import sys
import os
import time
import yaml
import math
import random

from bybit_client import BybitDemoClient
from src.risk_management.position_sizer import PositionSizer
from src.risk_management.risk_monitor import RiskMonitor
from src.strategy.scalping_strategy import ScalpingStrategy  # ← UPDATED IMPORT

class TradingBot:
    def __init__(self):
        # Load configuration
        self.config = self.load_config()
        
        # Initialize components
        self.client = BybitDemoClient()
        self.position_sizer = PositionSizer(self.config)
        self.risk_monitor = RiskMonitor(self.config)
        self.strategy = ScalpingStrategy(self.config)  # ← UPDATED STRATEGY
        
        print("🤖 Trading Bot with Scalping Strategy Initialized Successfully!")  # ← UPDATED MESSAGE
        
    def load_config(self):
        """Load configuration from YAML files - FIXED"""
        try:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            config_dir = os.path.join(base_dir, 'config')
            
            print(f"🔧 Loading config from: {config_dir}")
            
            # Load main config
            config_path = os.path.join(config_dir, 'config.yaml')
            with open(config_path, 'r') as f:
                config = yaml.safe_load(f) or {}  # ← Ensure not None
            
            # Load API keys
            api_keys_path = os.path.join(config_dir, 'api_keys.yaml')
            with open(api_keys_path, 'r') as f:
                api_config = yaml.safe_load(f) or {}  # ← Ensure not None
            
            # MERGE configs properly
            if not config:
                config = {}
            if api_config:
                config['api'] = api_config  # ← Add api section
            else:
                config['api'] = {'api_key': 'demo', 'api_secret': 'demo'}
                    
            print("✅ Config loaded successfully")
            print(f"🔑 API Key in config: {'api' in config and 'api_key' in config['api']}")
            return config
            
        except Exception as e:
            print(f"❌ Error loading config: {e}")
            return self.get_default_config()
    
    def get_default_config(self):
        """Return default config as fallback"""
        return {
            'risk': {
                'initial_capital': 100.0,
                'risk_per_trade': 0.02,
                'max_position_size': 0.1,
                'min_position_size': 10.0,
                'leverage': 10,
                'max_leverage': 20,
                'max_daily_trades': 5,
                'max_daily_loss': 0.05
            },
            'trading': {
                'symbol': 'ETH/USDT',
                'timeframe': '1m',
                'test_mode': True  # ✅ IMPORTANT: Demo mode protection
            },
            'api': {
                'api_key': 'TEST_KEY',
                'api_secret': 'TEST_SECRET'
            }
        }
    
    def run(self):
        """Main trading loop dengan enhanced strategy"""
        print("🚀 Starting Trading Bot with Scalping Strategy...")
        print("🟡 RUNNING IN DEMO MODE - No real orders will be executed")
        print("Press Ctrl+C to stop")
        
        try:
            while True:
                # Check risk limits
                risk_check = self.risk_monitor.can_execute_trade()
                if not risk_check['can_trade']:
                    print(f"⏸️ Trading paused - {risk_check['reason']}")
                    time.sleep(60)
                    continue
                
                # Get market data
                market_data = self.get_market_data()
                if not market_data:
                    print("❌ No market data, retrying...")
                    time.sleep(5)
                    continue
                
                print(f"📊 Market: ETH/USDT ${market_data['price']:.2f}")
                
                # ✅ ENHANCED: Use scalping strategy signals
                signal = self.strategy.generate_signal(market_data)
                
                print(f"🎯 Strategy Signal: {signal['action']} (Confidence: {signal['confidence']:.2f})")
                print(f"📝 Reason: {signal['reason']}")
                
                # Enhanced trading logic dengan lower threshold untuk scalping
                if signal['action'] in ['BUY', 'SELL'] and signal['confidence'] > 0.5:  # ← LOWER THRESHOLD
                    self.simulate_trade(signal, market_data)
                else:
                    print(f"📈 No trade signal: {signal['reason']}")
                
                time.sleep(10)  # Wait 10 seconds between iterations
                
        except KeyboardInterrupt:
            print("\n🛑 Bot stopped by user")
        except Exception as e:
            print(f"❌ Bot error: {e}")
    
    def get_market_data(self):
        """Fetch current market data dengan realistic volatility"""
        try:
            # Check if client is connected
            if not self.client.exchange:
                # Enhanced realistic demo data dengan dynamic volatility
                base_price = 2500.0
                time_factor = math.sin(time.time() / 100)  # Cyclical pattern
                volatility = random.uniform(-0.015, 0.015) + (time_factor * 0.01)
                
                current_price = base_price * (1 + volatility)
                
                return {
                    'symbol': 'ETH/USDT',
                    'price': current_price,
                    'high': current_price * (1 + abs(volatility) + 0.008),
                    'low': current_price * (1 - abs(volatility) - 0.008),
                    'volume': random.randint(800, 2000),
                    'timestamp': time.time()
                }
            
            ticker = self.client.exchange.fetch_ticker(self.config['trading']['symbol'])
            return {
                'symbol': self.config['trading']['symbol'],
                'price': ticker['last'],
                'high': ticker['high'],
                'low': ticker['low'],
                'volume': ticker['baseVolume'],
                'timestamp': ticker['timestamp']
            }
        except Exception as e:
            print(f"❌ Error fetching market data: {e}")
            # Return enhanced demo data as fallback
            base_price = 2500.0
            volatility = random.uniform(-0.02, 0.02)
            
            return {
                'symbol': 'ETH/USDT',
                'price': base_price * (1 + volatility),
                'high': base_price * 1.025,
                'low': base_price * 0.975,
                'volume': random.randint(500, 1500),
                'timestamp': time.time()
            }
    
    def simulate_trade(self, signal, market_data):
        """SIMULATE trade execution - NEVER execute real orders"""
        print(f"🎯 SIMULATED TRADE SIGNAL: {signal['action']} ETH/USDT")
        
        try:
            # Calculate position size
            if signal['action'] == 'BUY':
                stop_loss = market_data['price'] * 0.985  # 1.5% stop loss
            else:  # SELL
                stop_loss = market_data['price'] * 1.015  # 1.5% stop loss
            
            position = self.position_sizer.calculate_position_size(
                market_data['price'], stop_loss
            )
            
            # Log the simulated trade
            print(f"📊 SIMULATED {signal['action']}:")
            print(f"   Quantity: {position['quantity']:.4f} ETH")
            print(f"   Size: ${position['position_size_usdt']:.2f}")
            print(f"   Leverage: {position['leverage']}x")
            print(f"   Stop Loss: ${stop_loss:.2f}")
            
            # Simulate PnL (random for demo)
            simulated_pnl = random.uniform(-10, 20)
            
            # Record in risk monitor
            self.risk_monitor.record_trade(
                simulated_pnl, 
                position['position_size_usdt'], 
                market_data['symbol']
            )
            
            print(f"💰 Simulated PnL: ${simulated_pnl:.2f}")
            print(f"📈 Daily PnL: ${self.risk_monitor.daily_pnl:.2f}")
            
        except Exception as e:
            print(f"❌ Trade simulation error: {e}")

def main():
    """Main entry point"""
    print("=" * 50)
    print("🤖 ETH Scalping Bot - Starting Up")
    print("⚡ USING SCALPING STRATEGY")
    print("🟡 DEMO TRADING MODE - NO REAL ORDERS")
    print("=" * 50)
    
    try:
        bot = TradingBot()
        bot.run()
    except Exception as e:
        print(f"❌ Failed to start bot: {e}")

if __name__ == "__main__":
    main()