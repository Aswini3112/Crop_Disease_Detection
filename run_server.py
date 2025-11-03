"""
Simple launcher script for the crop disease detection website
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import and run the app
from app import app

if __name__ == '__main__':
    print("=" * 60)
    print("🌿 Crop Disease Detection Website")
    print("=" * 60)
    print("\n✅ Server starting...")
    print("📍 URL: http://127.0.0.1:5000")
    print("👤 Default login: user / pass")
    print("\n⚠️  Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    app.run(debug=True, host='127.0.0.1', port=5000)
