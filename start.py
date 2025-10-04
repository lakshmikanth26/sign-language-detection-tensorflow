#!/usr/bin/env python3
"""
Start script for Sign Language Recognition Flask App
Automatically sets up virtual environment, installs dependencies, and launches the app
"""

import os
import sys
import subprocess
import platform
import webbrowser
import time
from pathlib import Path

def print_banner():
    """Print a nice banner"""
    print("\n" + "="*60)
    print("🤟  Sign Language Recognition - Setup & Start")
    print("="*60 + "\n")

def get_venv_path():
    """Get the path to the virtual environment"""
    return Path(__file__).parent / "venv"

def get_python_executable():
    """Get the path to the Python executable in the virtual environment"""
    venv_path = get_venv_path()
    if platform.system() == "Windows":
        return venv_path / "Scripts" / "python.exe"
    else:
        return venv_path / "bin" / "python"

def get_pip_executable():
    """Get the path to pip in the virtual environment"""
    venv_path = get_venv_path()
    if platform.system() == "Windows":
        return venv_path / "Scripts" / "pip.exe"
    else:
        return venv_path / "bin" / "pip"

def create_venv():
    """Create a virtual environment"""
    venv_path = get_venv_path()
    
    if venv_path.exists():
        print("✓ Virtual environment already exists")
        return True
    
    print("📦 Creating virtual environment...")
    try:
        subprocess.run([sys.executable, "-m", "venv", str(venv_path)], check=True)
        print("✓ Virtual environment created successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to create virtual environment: {e}")
        return False

def install_dependencies():
    """Install dependencies from requirements.txt"""
    requirements_file = Path(__file__).parent / "requirements.txt"
    
    if not requirements_file.exists():
        print("✗ requirements.txt not found!")
        return False
    
    print("\n📥 Installing dependencies (this may take a few minutes)...")
    pip_executable = get_pip_executable()
    
    try:
        # Upgrade pip first
        print("  → Upgrading pip...")
        subprocess.run(
            [str(pip_executable), "install", "--upgrade", "pip"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        
        # Install dependencies
        print("  → Installing packages from requirements.txt...")
        subprocess.run(
            [str(pip_executable), "install", "-r", str(requirements_file)],
            check=True
        )
        
        # Install flask-cors if not in requirements
        print("  → Installing flask-cors...")
        subprocess.run(
            [str(pip_executable), "install", "flask-cors"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        
        print("✓ All dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install dependencies: {e}")
        return False

def check_model_files():
    """Check if required model files exist"""
    model_path = Path(__file__).parent / "keras" / "keras_model.h5"
    labels_path = Path(__file__).parent / "keras" / "labels.txt"
    
    if not model_path.exists():
        print(f"✗ Model file not found: {model_path}")
        return False
    
    if not labels_path.exists():
        print(f"✗ Labels file not found: {labels_path}")
        return False
    
    print("✓ Model files found")
    return True

def open_browser(url, delay=2):
    """Open the browser after a delay"""
    time.sleep(delay)
    print(f"\n🌐 Opening browser at {url}...")
    webbrowser.open(url)

def run_flask_app():
    """Run the Flask application"""
    app_file = Path(__file__).parent / "app.py"
    
    if not app_file.exists():
        print("✗ app.py not found!")
        return False
    
    print("\n🚀 Starting Flask application...")
    print("-" * 60)
    
    python_executable = get_python_executable()
    
    # Start browser opener in background
    import threading
    browser_thread = threading.Thread(target=open_browser, args=("http://127.0.0.1:5001",))
    browser_thread.daemon = True
    browser_thread.start()
    
    try:
        # Run Flask app
        subprocess.run([str(python_executable), str(app_file)], check=True)
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Flask application exited with error: {e}")
        return False

def main():
    """Main function"""
    print_banner()
    
    # Change to script directory
    os.chdir(Path(__file__).parent)
    
    # Step 1: Check if venv exists, create if not
    if not create_venv():
        print("\n❌ Setup failed: Could not create virtual environment")
        return 1
    
    # Step 2: Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed: Could not install dependencies")
        return 1
    
    # Step 3: Check model files
    print("\n🔍 Checking model files...")
    if not check_model_files():
        print("\n❌ Setup failed: Model files missing")
        return 1
    
    # Step 4: Run Flask app
    print("\n" + "="*60)
    print("✅ Setup complete! Starting application...")
    print("="*60)
    
    run_flask_app()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())

