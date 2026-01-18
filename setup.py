#!/usr/bin/env python3
"""
Setup script for Dataset Cleaner & Insights Generator
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages from requirements.txt"""
    try:
        print("📦 Installing required packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False

def run_app():
    """Run the Gradio application"""
    try:
        print("🚀 Starting Dataset Cleaner & Insights Generator...")
        print("📱 The app will open at: http://localhost:7860")
        print("⏹️  Press Ctrl+C to stop the application")
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error running application: {e}")

def main():
    """Main setup function"""
    print("🔥 Dataset Cleaner & Insights Generator Setup")
    print("=" * 50)
    
    # Check if requirements.txt exists
    if not os.path.exists("requirements.txt"):
        print("❌ requirements.txt not found!")
        return
    
    # Install requirements
    if install_requirements():
        print("\n" + "=" * 50)
        run_app()
    else:
        print("❌ Setup failed. Please check the error messages above.")

if __name__ == "__main__":
    main()