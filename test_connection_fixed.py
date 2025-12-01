# bot_scalping_eth/test_connection_fixed.py - SIMPLE VERSION
import ccxt
import asyncio

async def test_bybit_public():
    """Test public connection tanpa API keys"""
    print("🤖 BYBIT PUBLIC CONNECTION TEST")
    print("=" * 50)
    
    try:
        # Initialize dengan public access saja
        exchange = ccxt.bybit({
            'sandbox': True,  # testnet
        })
        
        print("📡 Fetching public market data...")
        
        # Load markets
        markets = exchange.load_markets()
        print(f"✅ Markets: {len(markets)} symbols")
        
        # Get ETH/USDT ticker
        ticker = exchange.fetch_ticker('ETH/USDT')
        print(f"✅ ETH/USDT Price: ${ticker['last']}")
        print(f"✅ 24h Change: {ticker['percentage']:.2f}%")
        
        # Get order book
        orderbook = exchange.fetch_order_book('ETH/USDT')
        print(f"✅ Order Book: {len(orderbook['bids'])} bids, {len(orderbook['asks'])} asks")
        
        print("\n🎯 PUBLIC CONNECTION: SUCCESS!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    print("🚀 Testing Bybit Connection (Public Data)")
    print("💡 No API keys needed for this test")
    print("=" * 50)
    
    success = asyncio.run(test_bybit_public())
    
    if success:
        print("\n✅ BOT CAN CONNECT TO BYBIT!")
        print("💡 Next: Add API keys to config/api_keys.yaml for trading")
    else:
        print("\n❌ CONNECTION FAILED")
        print("💡 Check internet connection or try again")

if __name__ == "__main__":
    main()