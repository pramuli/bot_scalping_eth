"""
Enhanced Scalping Strategy untuk Trading Bot
"""
import pandas as pd
import numpy as np
import random
from typing import Dict

class ScalpingStrategy:
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.last_signals = []
        
    def generate_signal(self, market_data: Dict) -> Dict:
        """Generate aggressive scalping signals"""
        try:
            price = market_data.get('price', 2500)
            volume = market_data.get('volume', 1000)
            
            # Scalping-specific indicators
            signal = self._scalping_logic(price, volume, market_data)
            return signal
            
        except Exception as e:
            print(f"Scalping strategy error: {e}")
            return self._fallback_signal()
    
    def _scalping_logic(self, price: float, volume: float, market_data: Dict) -> Dict:
        """Aggressive scalping logic dengan multiple timeframes"""
        signals = []
        confidence_scores = []
        
        # 1. Price Momentum Scalping
        momentum_signal = self._momentum_scalping(price)
        signals.append(momentum_signal)
        confidence_scores.append(momentum_signal['confidence'])
        
        # 2. Volume-based Scalping
        volume_signal = self._volume_scalping(volume, price)
        signals.append(volume_signal)
        confidence_scores.append(volume_signal['confidence'])
        
        # 3. Mean Reversion Scalping
        mean_signal = self._mean_reversion_scalping(price)
        signals.append(mean_signal)
        confidence_scores.append(mean_signal['confidence'])
        
        # 4. Breakout Scalping
        breakout_signal = self._breakout_scalping(price, market_data)
        signals.append(breakout_signal)
        confidence_scores.append(breakout_signal['confidence'])
        
        # Aggregate signals
        final_signal = self._aggregate_signals(signals, confidence_scores)
        self.last_signals.append(final_signal)
        
        return final_signal
    
    def _momentum_scalping(self, price: float) -> Dict:
        """Momentum-based scalping signals"""
        # Simulate price momentum (in real trading, use real data)
        momentum = random.uniform(-0.01, 0.01)
        
        if momentum > 0.005:
            return {'action': 'BUY', 'confidence': 0.7, 'reason': 'Strong Uptrend Momentum'}
        elif momentum < -0.005:
            return {'action': 'SELL', 'confidence': 0.7, 'reason': 'Strong Downtrend Momentum'}
        elif momentum > 0.002:
            return {'action': 'BUY', 'confidence': 0.6, 'reason': 'Moderate Uptrend'}
        elif momentum < -0.002:
            return {'action': 'SELL', 'confidence': 0.6, 'reason': 'Moderate Downtrend'}
        else:
            return {'action': 'HOLD', 'confidence': 0.4, 'reason': 'Weak Momentum'}
    
    def _volume_scalping(self, volume: float, price: float) -> Dict:
        """Volume-based scalping signals"""
        volume_threshold = 1200
        
        if volume > volume_threshold * 1.5:
            # High volume + random direction for demo
            if random.random() > 0.5:
                return {'action': 'BUY', 'confidence': 0.75, 'reason': 'High Volume Breakout'}
            else:
                return {'action': 'SELL', 'confidence': 0.75, 'reason': 'High Volume Breakdown'}
        elif volume > volume_threshold:
            return {'action': 'BUY', 'confidence': 0.65, 'reason': 'Above Average Volume'}
        else:
            return {'action': 'HOLD', 'confidence': 0.5, 'reason': 'Normal Volume'}
    
    def _mean_reversion_scalping(self, price: float) -> Dict:
        """Mean reversion scalping strategy"""
        mean_price = 2500  # Base mean price
        
        deviation = (price - mean_price) / mean_price
        
        if deviation < -0.02:  # 2% below mean
            return {'action': 'BUY', 'confidence': 0.8, 'reason': 'Oversold Mean Reversion'}
        elif deviation > 0.02:  # 2% above mean
            return {'action': 'SELL', 'confidence': 0.8, 'reason': 'Overbought Mean Reversion'}
        elif deviation < -0.01:
            return {'action': 'BUY', 'confidence': 0.65, 'reason': 'Slightly Oversold'}
        elif deviation > 0.01:
            return {'action': 'SELL', 'confidence': 0.65, 'reason': 'Slightly Overbought'}
        else:
            return {'action': 'HOLD', 'confidence': 0.5, 'reason': 'Near Mean Price'}
    
    def _breakout_scalping(self, price: float, market_data: Dict) -> Dict:
        """Breakout detection for scalping"""
        high = market_data.get('high', price * 1.01)
        low = market_data.get('low', price * 0.99)
        
        resistance = 2600  # Simulated resistance
        support = 2400     # Simulated support
        
        if price > resistance * 0.995:  # Near resistance
            if random.random() > 0.7:
                return {'action': 'SELL', 'confidence': 0.7, 'reason': 'Resistance Breakout Failed'}
            else:
                return {'action': 'BUY', 'confidence': 0.6, 'reason': 'Testing Resistance'}
        elif price < support * 1.005:   # Near support
            if random.random() > 0.7:
                return {'action': 'BUY', 'confidence': 0.7, 'reason': 'Support Bounce'}
            else:
                return {'action': 'SELL', 'confidence': 0.6, 'reason': 'Testing Support'}
        else:
            # Random breakout signals for demo
            if random.random() > 0.8:
                direction = 'BUY' if random.random() > 0.5 else 'SELL'
                return {'action': direction, 'confidence': 0.65, 'reason': 'Random Breakout Signal'}
            else:
                return {'action': 'HOLD', 'confidence': 0.5, 'reason': 'No Clear Breakout'}
    
    def _aggregate_signals(self, signals: list, confidence_scores: list) -> Dict:
        """Aggregate multiple signals into final decision"""
        buy_count = sum(1 for s in signals if s['action'] == 'BUY')
        sell_count = sum(1 for s in signals if s['action'] == 'SELL')
        hold_count = sum(1 for s in signals if s['action'] == 'HOLD')
        
        avg_confidence = np.mean(confidence_scores)
        
        reasons = [s['reason'] for s in signals if s['reason']]
        
        if buy_count >= 3:
            return {
                'action': 'BUY',
                'confidence': min(0.9, avg_confidence + 0.2),
                'reason': f'Strong Buy Consensus: {", ".join(set(reasons))}',
                'buy_signals': buy_count,
                'total_signals': len(signals)
            }
        elif sell_count >= 3:
            return {
                'action': 'SELL',
                'confidence': min(0.9, avg_confidence + 0.2),
                'reason': f'Strong Sell Consensus: {", ".join(set(reasons))}',
                'sell_signals': sell_count,
                'total_signals': len(signals)
            }
        elif buy_count > sell_count:
            return {
                'action': 'BUY',
                'confidence': avg_confidence,
                'reason': f'Buy Bias: {", ".join(set(reasons))}',
                'buy_signals': buy_count,
                'sell_signals': sell_count
            }
        elif sell_count > buy_count:
            return {
                'action': 'SELL',
                'confidence': avg_confidence,
                'reason': f'Sell Bias: {", ".join(set(reasons))}',
                'buy_signals': buy_count,
                'sell_signals': sell_count
            }
        else:
            return {
                'action': 'HOLD',
                'confidence': max(0.3, avg_confidence),
                'reason': f'Mixed Signals: {", ".join(set(reasons))}',
                'buy_signals': buy_count,
                'sell_signals': sell_count
            }
    
    def _fallback_signal(self) -> Dict:
        """Fallback signal when strategy fails"""
        return {
            'action': 'HOLD',
            'confidence': 0.3,
            'reason': 'Strategy Error - Fallback'
        }