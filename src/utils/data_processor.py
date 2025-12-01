import pandas as pd
import numpy as np

def calculate_technical_indicators(df):
    """Calculate technical indicators dari price data"""
    # RSI
    delta = df['close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    df['rsi'] = 100 - (100 / (1 + rs))
    
    # Moving Averages
    df['sma_20'] = df['close'].rolling(window=20).mean()
    df['ema_12'] = df['close'].ewm(span=12).mean()
    
    return df

def detect_market_regime(df):
    """Detect market regime (trending/ranging)"""
    volatility = df['close'].pct_change().std()
    if volatility > 0.02:
        return "HIGH_VOLATILITY"
    else:
        return "LOW_VOLATILITY"