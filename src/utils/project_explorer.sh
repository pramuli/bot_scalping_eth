#!/bin/bash
echo "🔍 PROJECT EXPLORER - TRADING BOT ANALYSIS"
echo "==========================================="

echo "📁 PROJECT STRUCTURE:"
find . -type f -name "*.py" | head -15

echo ""
echo "🎯 RISK MANAGEMENT FILES:"
find . -name "*risk*" -type f

echo ""
echo "📊 MAIN COMPONENTS:"
grep -r "class " . --include="*.py" | sed 's/.*class //' | sort

echo ""
echo "🔧 CONFIGURATIONS:"
find . -name "*.env" -o -name "config*" -o -name "settings*"

echo ""
echo "📈 TRADING SPECIFIC:"
grep -r "buy\|sell\|order\|trade" . --include="*.py" -i | wc -l
echo "trading-related lines found"