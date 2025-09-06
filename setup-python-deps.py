#!/usr/bin/env python3
"""
Python Dependencies Setup for Crisis Communications Generator
This script ensures all Python dependencies are properly installed for the standalone app.
"""

import subprocess
import sys
import os
import platform
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def create_virtual_environment():
    """Create virtual environment if it doesn't exist"""
    venv_path = Path('.venv')
    
    if venv_path.exists():
        print("✅ Virtual environment already exists")
        return True
    
    try:
        print("📦 Creating virtual environment...")
        subprocess.run([sys.executable, '-m', 'venv', '.venv'], check=True)
        print("✅ Virtual environment created")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create virtual environment: {e}")
        return False

def get_pip_command():
    """Get the appropriate pip command for the platform"""
    system = platform.system()
    venv_path = Path('.venv')
    
    if system == "Windows":
        return str(venv_path / 'Scripts' / 'pip.exe')
    else:
        return str(venv_path / 'bin' / 'pip')

def install_dependencies():
    """Install Python dependencies"""
    pip_cmd = get_pip_command()
    
    if not Path(pip_cmd).exists():
        print("❌ Pip not found in virtual environment")
        return False
    
    requirements_file = Path('requirements.txt')
    if not requirements_file.exists():
        print("❌ requirements.txt not found")
        return False
    
    try:
        print("📦 Installing Python dependencies...")
        subprocess.run([pip_cmd, 'install', '--upgrade', 'pip'], check=True)
        subprocess.run([pip_cmd, 'install', '-r', 'requirements.txt'], check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def download_spacy_models():
    """Download required spaCy models"""
    pip_cmd = get_pip_command()
    
    try:
        print("📦 Downloading spaCy language models...")
        subprocess.run([pip_cmd, 'install', 'en_core_web_sm'], check=True)
        print("✅ spaCy models installed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"⚠️  Warning: Failed to install spaCy models: {e}")
        print("   The app will still work, but some NLP features may be limited")
        return True

def test_imports():
    """Test that critical imports work"""
    python_cmd = sys.executable
    if Path('.venv').exists():
        system = platform.system()
        if system == "Windows":
            python_cmd = str(Path('.venv') / 'Scripts' / 'python.exe')
        else:
            python_cmd = str(Path('.venv') / 'bin' / 'python')
    
    test_script = '''
try:
    import flask
    import transformers
    import torch
    import sklearn
    import spacy
    print("✅ All critical imports successful")
except ImportError as e:
    print(f"❌ Import error: {e}")
    exit(1)
'''
    
    try:
        result = subprocess.run([python_cmd, '-c', test_script], 
                              capture_output=True, text=True, check=True)
        print(result.stdout.strip())
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Import test failed: {e.stderr}")
        return False

def main():
    """Main setup function"""
    print("🚀 Setting up Crisis Communications Generator")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Download spaCy models
    download_spacy_models()
    
    # Test imports
    if not test_imports():
        print("⚠️  Some dependencies may not be working correctly")
        print("   Try running: pip install -r requirements.txt")
    
    print("=" * 50)
    print("✅ Setup complete!")
    print()
    print("🎯 Next steps:")
    print("   1. Build the app: npm run build")
    print("   2. Run standalone: npm run electron-enhanced")
    print("   3. Create installer: npm run dist-enhanced")
    print()
    print("💡 The app will include all AI capabilities:")
    print("   • Multi-stakeholder communications")
    print("   • AI analysis and compliance checking")
    print("   • Real-time sentiment analysis")
    print("   • Industry-specific templates")

if __name__ == "__main__":
    main()
