from src.execution.bybit_client import BybitDemoClient

def test_connection():
    print("🔗 Testing Bybit Connection with CCXT...")
    
    try:
        client = BybitDemoClient()
        
        balance = client.get_balance()
        price = client.get_current_price()
        
        print(f"✅ Connection successful!")
        print(f"💰 Balance: {balance} USDT")
        print(f"💹 ETH Price: ${price:.2f}")
        
        # Test get klines
        klines = client.get_klines(limit=5)
        print(f"📊 Got {len(klines)} klines data")
        
        return True
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

if __name__ == "__main__":
    test_connection() 