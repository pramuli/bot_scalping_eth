try:
    import numpy as np
    import ccxt
    import pandas as pd
    import yaml
    print("✅ Semua packages siap!")
    print(f"Numpy: {np.__version__}")
except ImportError as e:
    print(f"❌ Missing: {e}")