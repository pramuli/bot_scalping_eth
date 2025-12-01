# test_install.py - Cuma 5 baris!
try:
    import numpy, pandas, ccxt
    print("✅ SEMUA PACKAGES SIAP!")
except ImportError as e:
    print(f"❌ Error: {e}")  