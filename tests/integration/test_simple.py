print("1. Testing basic Python...")
try:
    import ccxt
    print("   ✅ CCXT imported")
    
    import yaml
    print("   ✅ YAML imported")
    
    print("2. Testing config files...")
    with open('config/api_keys.yaml', 'r') as f:
        api_config = yaml.safe_load(f)
    print("   ✅ API config loaded")
    
    with open('config/config.yaml', 'r') as f:
        config = yaml.safe_load(f)
    print("   ✅ Main config loaded")
    
    print("3. Testing Bybit connection...")
    exchange = ccxt.bybit({
        'apiKey': api_config['api_key'],
        'secret': api_config['api_secret'],
        'sandbox': True,
    })
    print("   ✅ Bybit exchange created")
    
    print("🎉 ALL BASIC TESTS PASSED!")
    
except Exception as e:
    print(f"❌ ERROR: {e}") 