import ccxt
import yaml

print("🔗 Testing CCXT with Bybit...")

# Load config
with open('config/api_keys.yaml', 'r') as f:
    api_config = yaml.safe_load(f)

try:
    # Method 1: Bybit with options
    exchange = ccxt.bybit({
        'apiKey': api_config['api_key'],
        'secret': api_config['api_secret'],
        'sandbox': True,
        'options': {'defaultType': 'spot'}
    })
    
    print("1. Testing balance...")
    balance = exchange.fetch_balance({'type': 'spot'})
    print(f"   Balance: {balance['USDT']['free']} USDT")
    
    print("2. Testing price...")
    ticker = exchange.fetch_ticker('ETH/USDT')
    print(f"   ETH Price: ${ticker['last']}")
    
    print("✅ CCXT Bybit V3 WORKING!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    
    # Try Binance as fallback
    print("\n🔄 Trying Binance instead...")
    try:
        exchange = ccxt.binance({
            'apiKey': api_config['api_key'],
            'secret': api_config['api_secret'],
            'sandbox': True,
        })
        ticker = exchange.fetch_ticker('ETH/USDT')
        print(f"✅ Binance Price: ${ticker['last']}")
    except Exception as e2:
        print(f"❌ Binance also failed: {e2}") 