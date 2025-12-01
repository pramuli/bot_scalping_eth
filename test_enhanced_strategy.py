# test_enhanced_strategy.py
import sys
import os
import pandas as pd
import numpy as np

sys.path.append('.')

from src.strategy.ml_predictor import MLPredictor

def test_enhanced_strategy():
    print("🧠 TESTING ENHANCED STRATEGY WITH TECHNICAL INDICATORS")
    print("=" * 60)
    
    # Create sample market data
    predictor = MLPredictor()
    
    # Test with different market scenarios
    test_scenarios = [
        {"name": "Bullish Trend", "price": 2600, "trend": "up"},
        {"name": "Bearish Trend", "price": 2400, "trend": "down"}, 
        {"name": "Sideways", "price": 2500, "trend": "flat"},
        {"name": "Oversold", "price": 2300, "trend": "down"},
        {"name": "Overbought", "price": 2700, "trend": "up"},
    ]
    
    for scenario in test_scenarios:
        print(f"\n📈 Testing: {scenario['name']}")
        print("-" * 40)
        
        market_data = {
            'symbol': 'ETH/USDT',
            'price': scenario['price'],
            'high': scenario['price'] * 1.01,
            'low': scenario['price'] * 0.99,
            'volume': 1500,
            'timestamp': pd.Timestamp.now()
        }
        
        # Generate signal
        signal = predictor.generate_signal(market_data)
        
        print(f"   Action: {signal['action']}")
        print(f"   Confidence: {signal['confidence']:.2f}")
        print(f"   Reason: {signal['reason']}")
        print(f"   Buy Score: {signal.get('buy_score', 0)}")
        print(f"   Sell Score: {signal.get('sell_score', 0)}")
        
        # Test feature generation
        historical_data = predictor._create_historical_data(market_data)
        features = predictor.generate_features(historical_data)
        print(f"   Features generated: {len(features.columns)} indicators")
        
        # Show some key features
        key_features = ['rsi', 'ma_5_20_cross', 'bb_position', 'macd_cross']
        available_features = [f for f in key_features if f in features.columns]
        if available_features:
            feature_values = features[available_features].iloc[0]
            print(f"   Key features: {feature_values.to_dict()}")

if __name__ == "__main__":
    test_enhanced_strategy()