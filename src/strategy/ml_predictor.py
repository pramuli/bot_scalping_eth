"""
Enhanced ML Predictor dengan Technical Analysis
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Optional

class MLPredictor:
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.model = None
        self.indicators_history = []
        
    def calculate_technical_indicators(self, data: pd.DataFrame) -> pd.DataFrame:
        """Calculate comprehensive technical indicators"""
        df = data.copy()
        
        # Price-based indicators
        df = self._add_rsi(df, period=14)
        df = self._add_moving_averages(df)
        df = self._add_bollinger_bands(df)
        df = self._add_macd(df)
        df = self._add_stochastic(df)
        df = self._add_atr(df)  # Average True Range for volatility
        df = self._add_volume_indicators(df)
        
        # Price action patterns
        df = self._add_support_resistance(df)
        df = self._add_price_momentum(df)
        
        return df
    
    def _add_rsi(self, df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """Relative Strength Index"""
        delta = df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        df['rsi'] = 100 - (100 / (1 + rs))
        
        # RSI-based signals
        df['rsi_overbought'] = (df['rsi'] > 70).astype(int)
        df['rsi_oversold'] = (df['rsi'] < 30).astype(int)
        df['rsi_trend'] = df['rsi'].diff()
        
        return df
    
    def _add_moving_averages(self, df: pd.DataFrame) -> pd.DataFrame:
        """Multiple Moving Averages"""
        periods = [5, 10, 20, 50]  # Short to long term
        
        for period in periods:
            df[f'ma_{period}'] = df['close'].rolling(window=period).mean()
        
        # MA crossover signals
        df['ma_5_20_cross'] = (df['ma_5'] > df['ma_20']).astype(int)
        df['ma_slope'] = df['ma_5'].diff()  # Momentum
        
        # Distance from MAs (support/resistance levels)
        df['price_vs_ma20'] = (df['close'] - df['ma_20']) / df['ma_20'] * 100
        
        return df
    
    def _add_bollinger_bands(self, df: pd.DataFrame, period: int = 20) -> pd.DataFrame:
        """Bollinger Bands for volatility"""
        df['bb_middle'] = df['close'].rolling(period).mean()
        bb_std = df['close'].rolling(period).std()
        
        df['bb_upper'] = df['bb_middle'] + (bb_std * 2)
        df['bb_lower'] = df['bb_middle'] - (bb_std * 2)
        
        # Bollinger Band signals
        df['bb_position'] = (df['close'] - df['bb_lower']) / (df['bb_upper'] - df['bb_lower'])
        df['bb_squeeze'] = (df['bb_upper'] - df['bb_lower']) / df['bb_middle']
        df['bb_breakout'] = ((df['close'] > df['bb_upper']) | (df['close'] < df['bb_lower'])).astype(int)
        
        return df
    
    def _add_macd(self, df: pd.DataFrame) -> pd.DataFrame:
        """MACD Indicator"""
        ema_12 = df['close'].ewm(span=12).mean()
        ema_26 = df['close'].ewm(span=26).mean()
        df['macd'] = ema_12 - ema_26
        df['macd_signal'] = df['macd'].ewm(span=9).mean()
        df['macd_histogram'] = df['macd'] - df['macd_signal']
        
        # MACD signals
        df['macd_cross'] = (df['macd'] > df['macd_signal']).astype(int)
        df['macd_momentum'] = df['macd_histogram'].diff()
        
        return df
    
    def _add_stochastic(self, df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """Stochastic Oscillator"""
        low_14 = df['low'].rolling(period).min()
        high_14 = df['high'].rolling(period).max()
        
        df['stoch_k'] = 100 * ((df['close'] - low_14) / (high_14 - low_14))
        df['stoch_d'] = df['stoch_k'].rolling(3).mean()
        
        # Stochastic signals
        df['stoch_overbought'] = (df['stoch_k'] > 80).astype(int)
        df['stoch_oversold'] = (df['stoch_k'] < 20).astype(int)
        
        return df
    
    def _add_atr(self, df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """Average True Range for volatility"""
        high_low = df['high'] - df['low']
        high_close = np.abs(df['high'] - df['close'].shift())
        low_close = np.abs(df['low'] - df['close'].shift())
        
        true_range = np.maximum(np.maximum(high_low, high_close), low_close)
        df['atr'] = true_range.rolling(period).mean()
        df['atr_percent'] = df['atr'] / df['close'] * 100  # Normalized ATR
        
        return df
    
    def _add_volume_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """Volume-based indicators"""
        if 'volume' in df.columns:
            df['volume_ma'] = df['volume'].rolling(20).mean()
            df['volume_ratio'] = df['volume'] / df['volume_ma']
            df['volume_spike'] = (df['volume_ratio'] > 2.0).astype(int)
            df['volume_trend'] = df['volume'].pct_change()
        
        return df
    
    def _add_support_resistance(self, df: pd.DataFrame, window: int = 20) -> pd.DataFrame:
        """Simple Support/Resistance levels"""
        df['resistance'] = df['high'].rolling(window).max()
        df['support'] = df['low'].rolling(window).min()
        
        # Proximity to S/R levels
        df['near_resistance'] = ((df['close'] / df['resistance']) > 0.98).astype(int)
        df['near_support'] = ((df['close'] / df['support']) < 1.02).astype(int)
        
        return df
    
    def _add_price_momentum(self, df: pd.DataFrame) -> pd.DataFrame:
        """Price momentum and trend indicators"""
        # Multiple timeframes momentum
        for period in [1, 3, 5, 10]:
            df[f'momentum_{period}'] = df['close'].pct_change(period)
        
        # Trend strength
        df['trend_strength'] = df['momentum_5'].abs()
        
        # Price acceleration
        df['acceleration'] = df['momentum_1'].diff()
        
        return df
    
    def generate_features(self, data: pd.DataFrame) -> pd.DataFrame:
        """Generate comprehensive features for ML model"""
        if len(data) < 50:  # Need sufficient data for indicators
            return self._generate_basic_features(data)
        
        # Calculate all technical indicators
        df_with_indicators = self.calculate_technical_indicators(data)
        
        # Use latest row for prediction
        latest = df_with_indicators.iloc[-1:].copy()
        
        # Select key features
        feature_columns = [
            'rsi', 'rsi_overbought', 'rsi_oversold', 'rsi_trend',
            'ma_5_20_cross', 'ma_slope', 'price_vs_ma20',
            'bb_position', 'bb_squeeze', 'bb_breakout',
            'macd', 'macd_cross', 'macd_momentum',
            'stoch_k', 'stoch_overbought', 'stoch_oversold',
            'atr_percent', 'volume_ratio', 'volume_spike',
            'near_resistance', 'near_support',
            'momentum_1', 'momentum_5', 'trend_strength', 'acceleration'
        ]
        
        # Filter available features
        available_features = [col for col in feature_columns if col in latest.columns]
        features = latest[available_features].fillna(0)
        
        return features
    
    def _generate_basic_features(self, data: pd.DataFrame) -> pd.DataFrame:
        """Fallback basic features when data is insufficient"""
        latest = data.iloc[-1:].copy()
        
        basic_features = {
            'rsi': 50,  # Neutral
            'price_change': latest['close'].pct_change().iloc[-1] if len(data) > 1 else 0,
            'volume_ratio': 1.0,
            'momentum_1': latest['close'].pct_change().iloc[-1] if len(data) > 1 else 0,
        }
        
        return pd.DataFrame([basic_features])
    
    def generate_signal(self, market_data: Dict) -> Dict:
        """Generate trading signal based on technical analysis"""
        try:
            # Convert market data to DataFrame format
            if isinstance(market_data, dict):
                # For real-time data, create a small historical window
                df = self._create_historical_data(market_data)
            else:
                df = market_data
            
            # Generate features
            features = self.generate_features(df)
            
            # Simple rule-based strategy (bisa diganti dengan ML model nanti)
            signal = self._rule_based_strategy(features, df)
            
            return signal
            
        except Exception as e:
            print(f"Signal generation error: {e}")
            return {'action': 'HOLD', 'confidence': 0.5, 'reason': 'Error fallback'}
    
    def _create_historical_data(self, current_data: Dict) -> pd.DataFrame:
        """Create synthetic historical data from current market data"""
        # In real implementation, you'd fetch real historical data
        # This is a simplified version for demo
        price = current_data.get('price', 2500)
        
        # Create synthetic price movement
        prices = [price * (1 + i * 0.001) for i in range(-49, 1)]  # 50 data points
        volumes = [1000 + i * 10 for i in range(50)]
        
        df = pd.DataFrame({
            'open': prices,
            'high': [p * 1.002 for p in prices],
            'low': [p * 0.998 for p in prices],
            'close': prices,
            'volume': volumes
        })
        
        return df
    
    def _rule_based_strategy(self, features: pd.DataFrame, data: pd.DataFrame) -> Dict:
        """Simple rule-based trading strategy"""
        current_features = features.iloc[0]
        current_price = data['close'].iloc[-1]
        
        # Initialize scores
        buy_score = 0
        sell_score = 0
        reasons = []
        
        # RSI Rules
        if current_features.get('rsi', 50) < 35:
            buy_score += 2
            reasons.append("RSI Oversold")
        elif current_features.get('rsi', 50) > 65:
            sell_score += 2
            reasons.append("RSI Overbought")
        
        # Moving Average Rules
        if current_features.get('ma_5_20_cross', 0) == 1:
            buy_score += 1
            reasons.append("MA Bullish Cross")
        elif current_features.get('ma_5_20_cross', 0) == 0:
            sell_score += 1
            reasons.append("MA Bearish Cross")
        
        # Bollinger Bands Rules
        bb_position = current_features.get('bb_position', 0.5)
        if bb_position < 0.2:
            buy_score += 1
            reasons.append("Near BB Lower Band")
        elif bb_position > 0.8:
            sell_score += 1
            reasons.append("Near BB Upper Band")
        
        # MACD Rules
        if current_features.get('macd_cross', 0) == 1:
            buy_score += 1
            reasons.append("MACD Bullish")
        else:
            sell_score += 1
            reasons.append("MACD Bearish")
        
        # Determine final signal
        confidence = min(0.9, (abs(buy_score - sell_score) / 5))
        
        if buy_score > sell_score + 1:
            return {
                'action': 'BUY',
                'confidence': confidence,
                'reason': ', '.join(reasons),
                'buy_score': buy_score,
                'sell_score': sell_score
            }
        elif sell_score > buy_score + 1:
            return {
                'action': 'SELL', 
                'confidence': confidence,
                'reason': ', '.join(reasons),
                'buy_score': buy_score,
                'sell_score': sell_score
            }
        else:
            return {
                'action': 'HOLD',
                'confidence': 0.5,
                'reason': 'No clear signal',
                'buy_score': buy_score,
                'sell_score': sell_score
            }
    
    def predict(self, data: pd.DataFrame):
        """ML prediction interface (compatibility)"""
        # For now, use rule-based strategy
        # Can be replaced with real ML model later
        signal = self.generate_signal(data)
        
        # Convert to probability format for compatibility
        if signal['action'] == 'BUY':
            return np.array([[0.8, 0.2]])  # 80% up, 20% down
        elif signal['action'] == 'SELL':
            return np.array([[0.2, 0.8]])  # 20% up, 80% down
        else:
            return np.array([[0.5, 0.5]])  # Neutral