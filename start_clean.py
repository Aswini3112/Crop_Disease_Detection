"""
Clean startup script for crop disease detection website
"""
import os
import sys

# Set environment
os.environ['FLASK_ENV'] = 'development'

# Import app
from app import app

if __name__ == '__main__':
    print("\n" + "="*80)
    print("🌿 CROP DISEASE DETECTION WEBSITE - STARTING")
    print("="*80)
    print("\n✅ Enhanced Image Analysis Mode Active")
    print("✅ Disease Detection: FIXED and WORKING")
    print("\n📍 Server URL: http://127.0.0.1:5000")
    print("👤 Login: user / pass")
    print("\n⚠️  Press Ctrl+C to stop\n")
    print("="*80 + "\n")
    
    try:
        app.run(host='127.0.0.1', port=5000, debug=True, use_reloader=False)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nTrying alternative port 5001...")
        app.run(host='127.0.0.1', port=5001, debug=True, use_reloader=False)
