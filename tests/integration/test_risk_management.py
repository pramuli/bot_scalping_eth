# test_risk_management.py - FIXED VERSION
import sys
import os

# Add bot_scalping_eth to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'bot_scalping_eth'))

# SMART IMPORT dengan fallback
try:
    # COBA cara pertama - import langsung
    from src.risk_management.position_sizer import PositionSizer
    from src.risk_management.risk_monitor import RiskMonitor
    print("✅ Imports successful via direct path")
except ImportError as e:
    # JIKA gagal, COBA cara kedua - import dengan full path
    try:
        from bot_scalping_eth.src.risk_management.position_sizer import PositionSizer
        from bot_scalping_eth.src.risk_management.risk_monitor import RiskMonitor
        print("✅ Imports successful via fallback path")
    except ImportError:
        print(f"❌ All import attempts failed: {e}")
        raise

def test_risk_management():
    print("🧪 TESTING RISK MANAGEMENT SYSTEM")
    print("=" * 50)
    
    # Test config
    config = {
        'risk': {
            'initial_capital': 100.0,
            'risk_per_trade': 0.02,
            'max_position_size': 0.1,
            'min_position_size': 10.0,
            'leverage': 10,
            'max_leverage': 20,
            'max_daily_trades': 5,
            'max_daily_loss': 0.05
        }
    }
    
    # Test Position Sizer
    print("1. Testing Position Sizer...")
    sizer = PositionSizer(config)
    
    # Test different scenarios
    test_cases = [
        (2500.0, 2462.5),  # Normal case
        (3000.0, 2955.0),  # Higher price
        (2000.0, 1970.0),  # Lower price
    ]
    
    for entry_price, stop_loss in test_cases:
        position = sizer.calculate_position_size(entry_price, stop_loss)
        print(f"   Entry: ${entry_price}, SL: ${stop_loss}")
        print(f"   → Size: ${position['position_size_usdt']}, "
              f"Qty: {position['quantity']:.4f}, "
              f"Leverage: {position['leverage']}x")
    
    # Test Risk Monitor
    print("\n2. Testing Risk Monitor...")
    monitor = RiskMonitor(config)
    
    # Test initial state
    status = monitor.get_risk_status()
    print(f"   Initial - Can trade: {monitor.can_execute_trade()['can_trade']}")
    print(f"   Trades remaining: {status['trades_remaining']}")
    
    # Simulate some trades
    print("\n3. Simulating trades...")
    trades = [15.0, -8.0, 12.0, -5.0]  # PnL values
    
    for i, pnl in enumerate(trades):
        monitor.record_trade(pnl, 50.0, f"ETH/USDT")
        status = monitor.get_risk_status()
        print(f"   Trade {i+1}: PnL=${pnl:.2f}, Daily PnL=${status['daily_pnl']:.2f}")
        print(f"   → Can trade: {monitor.can_execute_trade()['can_trade']}")
    
    # Final status
    print("\n4. Final Risk Status:")
    final_status = monitor.get_risk_status()
    for key, value in final_status.items():
        print(f"   {key}: {value}")
    
    print("✅ Risk Management Test Completed!")

if __name__ == "__main__":
    test_risk_management()