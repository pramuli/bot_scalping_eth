# quick_check.py - Simple version
import os

def quick_status():
    print("🔍 QUICK PROJECT STATUS")
    print(f"📍 Location: {os.getcwd()}")
    
    # Check essentials
    checks = [
        ("venv/", "Virtual Environment"),
        ("bot_scalping_eth/main.py", "Main Bot File"),
        ("bot_scalping_eth/config/", "Config Folder"),
        ("bot_scalping_eth/src/", "Source Code")
    ]
    
    for path, description in checks:
        if os.path.exists(path):
            print(f"✅ {description}")
        else:
            print(f"❌ {description}")
    
    print("\n🚀 Next: python bot_scalping_eth/main.py")

if __name__ == "__main__":
    quick_status()