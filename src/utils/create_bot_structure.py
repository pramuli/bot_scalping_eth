import os

def create_bot_structure(base_dir="bot_scalping_eth"):
    """
    Membuat struktur folder untuk bot trading scalping
    """
    
    # Struktur folder
    directories = [
        base_dir,
        f"{base_dir}/config",
        f"{base_dir}/src/data_feed",
        f"{base_dir}/src/strategy", 
        f"{base_dir}/src/execution",
        f"{base_dir}/src/risk_management",
        f"{base_dir}/src/utils",
        f"{base_dir}/models",
        f"{base_dir}/tests",
        f"{base_dir}/logs", 
        f"{base_dir}/data/historical",
        f"{base_dir}/data/real_time",
        f"{base_dir}/docs"
    ]
    
    # Buat semua folder
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created: {directory}")
    
    # File yang perlu dibuat
    files = [
        f"{base_dir}/main.py",
        f"{base_dir}/config/config.yaml",
        f"{base_dir}/config/api_keys.yaml",
        f"{base_dir}/src/__init__.py",
        f"{base_dir}/src/data_feed/__init__.py",
        f"{base_dir}/src/data_feed/real_time.py",
        f"{base_dir}/src/data_feed/historical.py",
        f"{base_dir}/src/strategy/__init__.py",
        f"{base_dir}/src/strategy/base_strategy.py",
        f"{base_dir}/src/strategy/ml_predictor.py",
        f"{base_dir}/src/strategy/signal_generator.py",
        f"{base_dir}/src/execution/__init__.py",
        f"{base_dir}/src/execution/exchange_client.py",
        f"{base_dir}/src/execution/order_manager.py",
        f"{base_dir}/src/risk_management/__init__.py",
        f"{base_dir}/src/risk_management/position_sizer.py",
        f"{base_dir}/src/risk_management/risk_monitor.py",
        f"{base_dir}/src/utils/__init__.py",
        f"{base_dir}/src/utils/logger.py",
        f"{base_dir}/src/utils/helpers.py",
        f"{base_dir}/models/__init__.py",
        f"{base_dir}/models/model_training.py",
        f"{base_dir}/tests/__init__.py",
        f"{base_dir}/tests/test_strategy.py",
        f"{base_dir}/tests/test_execution.py",
        f"{base_dir}/docs/strategy.md",
        f"{base_dir}/docs/setup.md"
    ]
    
    # Template untuk file penting
    templates = {
        f"{base_dir}/main.py": '''"""
Bot Trading Scalping ETH/USDT
Main execution file
"""
import asyncio

class TradingBot:
    def __init__(self):
        print("Bot initialized - ready for development")
    
    async def run(self):
        """Main trading loop"""
        print("Bot trading started...")
        while True:
            try:
                # Implementasi logika trading di sini
                await asyncio.sleep(1)
            except Exception as e:
                print(f"Error: {e}")
                break

if __name__ == "__main__":
    bot = TradingBot()
    asyncio.run(bot.run())
''',
        
        f"{base_dir}/config/config.yaml": '''# Konfigurasi Bot Trading
trading:
  symbol: "ETH/USDT"
  timeframe: "1m"
  position_size: 0.1
  
strategy:
  prediction_horizon: 5
  confidence_threshold: 0.65
  
risk:
  max_drawdown: 0.05
  daily_loss_limit: 0.02
  max_position_size: 1.0

exchange:
  name: "binance"
  testnet: true
''',
        
        f"{base_dir}/config/api_keys.yaml": '''# API Keys (JANGAN di-commit ke GitHub!)
# Rename file ini menjadi api_keys.yaml dan isi dengan credential Anda
api_key: "YOUR_API_KEY_HERE"
api_secret: "YOUR_API_SECRET_HERE"
''',
        
        f"{base_dir}/src/strategy/ml_predictor.py": '''"""
Machine Learning Predictor untuk Trading Scalping
"""
import pandas as pd
import numpy as np

class MLPredictor:
    def __init__(self, model_path=None):
        self.model_path = model_path
        self.model = None
        
    def calculate_rsi(self, prices, period=14):
        """Menghitung RSI"""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    
    def generate_features(self, data):
        """Generate features untuk model ML"""
        features = {}
        
        # Price-based features
        features['rsi'] = self.calculate_rsi(data['close']).iloc[-1]
        features['price_change'] = (data['close'].iloc[-1] - data['close'].iloc[-2]) / data['close'].iloc[-2]
        
        return pd.DataFrame([features])
    
    def predict(self, data):
        """Generate prediction berdasarkan data terbaru"""
        try:
            features = self.generate_features(data)
            
            # Jika model tersedia, gunakan model ML
            if self.model:
                prediction = self.model.predict_proba(features)
                return prediction
            else:
                # Fallback ke strategy sederhana
                rsi = features['rsi'].iloc[0]
                if rsi < 30:
                    return np.array([[0.8, 0.2]])  # 80% probability UP
                elif rsi > 70:
                    return np.array([[0.2, 0.8]])  # 80% probability DOWN
                else:
                    return np.array([[0.5, 0.5]])  # Neutral
                    
        except Exception as e:
            print(f"Prediction error: {e}")
            return np.array([[0.5, 0.5]])
'''
    }
    
    # Buat semua file
    for file_path in files:
        content = templates.get(file_path, '')
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✓ Created: {file_path}")
    
    # Buat file .gitignore
    gitignore_content = '''# API keys
config/api_keys.yaml

# Logs
logs/*

# Data
data/real_time/*

# Models
models/trained_model.pkl

# Python cache
__pycache__/
*.py[cod]
*$py.class

# Virtual environment
venv/
env/
'''
    
    with open(f"{base_dir}/.gitignore", 'w', encoding='utf-8') as f:
        f.write(gitignore_content)
    print(f"✓ Created: {base_dir}/.gitignore")
    
    print(f"\\n🎉 Struktur bot '{base_dir}' berhasil dibuat!")
    print("📁 Silakan buka folder tersebut dan mulai development.")

if __name__ == "__main__":
    create_bot_structure()
