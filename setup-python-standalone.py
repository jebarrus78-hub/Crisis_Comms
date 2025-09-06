#!/usr/bin/env python3
"""
Enhanced Python Dependency Setup for Standalone Desktop App
Ensures all AI/ML dependencies are properly installed for cross-platform deployment
"""

import sys
import subprocess
import os
import platform
import venv
from pathlib import Path

class StandalonePythonSetup:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.venv_path = self.project_root / '.venv'
        self.requirements_file = self.project_root / 'requirements.txt'
        self.platform = platform.system().lower()
        
    def setup(self):
        """Main setup process"""
        print("🐍 Setting up Python environment for standalone app...")
        print("=" * 50)
        
        try:
            self.check_python_version()
            self.create_virtual_environment()
            self.upgrade_pip()
            self.install_requirements()
            self.download_models()
            self.verify_installation()
            self.create_activation_scripts()
            
            print("\n✅ Python environment setup complete!")
            print(f"📁 Virtual environment: {self.venv_path}")
            print("🚀 Ready for standalone app building!")
            
        except Exception as e:
            print(f"\n❌ Setup failed: {e}")
            sys.exit(1)
    
    def check_python_version(self):
        """Check Python version compatibility"""
        print("🔍 Checking Python version...")
        
        version = sys.version_info
        if version.major < 3 or (version.major == 3 and version.minor < 8):
            raise Exception(f"Python 3.8+ required, found {version.major}.{version.minor}")
        
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
    
    def create_virtual_environment(self):
        """Create virtual environment if it doesn't exist"""
        if self.venv_path.exists():
            print(f"📦 Virtual environment already exists: {self.venv_path}")
            return
        
        print(f"📦 Creating virtual environment: {self.venv_path}")
        venv.create(self.venv_path, with_pip=True)
        print("✅ Virtual environment created")
    
    def get_python_executable(self):
        """Get the Python executable path in the virtual environment"""
        if self.platform == 'windows':
            return self.venv_path / 'Scripts' / 'python.exe'
        else:
            return self.venv_path / 'bin' / 'python'
    
    def get_pip_executable(self):
        """Get the pip executable path in the virtual environment"""
        if self.platform == 'windows':
            return self.venv_path / 'Scripts' / 'pip.exe'
        else:
            return self.venv_path / 'bin' / 'pip'
    
    def upgrade_pip(self):
        """Upgrade pip to latest version"""
        print("⬆️  Upgrading pip...")
        
        pip_exec = self.get_pip_executable()
        subprocess.run([
            str(pip_exec), 'install', '--upgrade', 'pip'
        ], check=True)
        
        print("✅ Pip upgraded")
    
    def install_requirements(self):
        """Install all requirements"""
        if not self.requirements_file.exists():
            raise Exception(f"Requirements file not found: {self.requirements_file}")
        
        print("📦 Installing Python packages...")
        
        pip_exec = self.get_pip_executable()
        
        # Install with optimizations for standalone deployment
        subprocess.run([
            str(pip_exec), 'install', 
            '-r', str(self.requirements_file),
            '--no-cache-dir',  # Don't cache to save space
            '--upgrade'
        ], check=True)
        
        print("✅ Python packages installed")
    
    def download_models(self):
        """Download required NLP models"""
        print("📚 Downloading NLP models...")
        
        python_exec = self.get_python_executable()
        
        # Download spaCy English model
        try:
            subprocess.run([
                str(python_exec), '-m', 'spacy', 'download', 'en_core_web_sm'
            ], check=True)
            print("✅ spaCy English model downloaded")
        except subprocess.CalledProcessError as e:
            print(f"⚠️  Warning: Could not download spaCy model: {e}")
        
        # Download NLTK data
        try:
            subprocess.run([
                str(python_exec), '-c', 
                "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('vader_lexicon')"
            ], check=True)
            print("✅ NLTK data downloaded")
        except subprocess.CalledProcessError as e:
            print(f"⚠️  Warning: Could not download NLTK data: {e}")
    
    def verify_installation(self):
        """Verify all packages are working"""
        print("🔍 Verifying installation...")
        
        python_exec = self.get_python_executable()
        
        # Test script to verify key packages
        test_script = '''
import sys
try:
    # Core packages
    import flask
    import numpy
    import pandas
    import sklearn
    import spacy
    import nltk
    import textblob
    import transformers
    import requests
    
    # Try loading spaCy model
    nlp = spacy.load("en_core_web_sm")
    
    print("✅ All packages verified successfully!")
    print(f"Flask: {flask.__version__}")
    print(f"NumPy: {numpy.__version__}")
    print(f"Pandas: {pandas.__version__}")
    print(f"Scikit-learn: {sklearn.__version__}")
    print(f"spaCy: {spacy.__version__}")
    print(f"NLTK: {nltk.__version__}")
    print(f"TextBlob: {textblob.__version__}")
    print(f"Transformers: {transformers.__version__}")
    
except ImportError as e:
    print(f"❌ Package verification failed: {e}")
    sys.exit(1)
except Exception as e:
    print(f"⚠️  Warning during verification: {e}")
'''
        
        try:
            result = subprocess.run([
                str(python_exec), '-c', test_script
            ], capture_output=True, text=True, check=True)
            
            print(result.stdout)
            
        except subprocess.CalledProcessError as e:
            print(f"⚠️  Verification warnings: {e.stderr}")
    
    def create_activation_scripts(self):
        """Create convenience scripts for activating the environment"""
        print("📝 Creating activation scripts...")
        
        # Windows activation script
        if self.platform == 'windows':
            activate_script = self.project_root / 'activate-env.bat'
            with open(activate_script, 'w') as f:
                f.write(f'@echo off\n')
                f.write(f'call "{self.venv_path}\\Scripts\\activate.bat"\n')
                f.write(f'echo Python environment activated!\n')
                f.write(f'echo Run "python ai_web_interface.py" to start the backend\n')
        
        # Unix activation script
        else:
            activate_script = self.project_root / 'activate-env.sh'
            with open(activate_script, 'w') as f:
                f.write(f'#!/bin/bash\n')
                f.write(f'source "{self.venv_path}/bin/activate"\n')
                f.write(f'echo "Python environment activated!"\n')
                f.write(f'echo "Run \'python ai_web_interface.py\' to start the backend"\n')
            
            # Make executable
            os.chmod(activate_script, 0o755)
        
        print(f"✅ Activation script created: {activate_script}")
    
    def clean_environment(self):
        """Clean up the virtual environment (for rebuilding)"""
        if self.venv_path.exists():
            print(f"🧹 Removing existing virtual environment: {self.venv_path}")
            import shutil
            shutil.rmtree(self.venv_path)
            print("✅ Environment cleaned")

def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Setup Python environment for standalone app')
    parser.add_argument('--clean', action='store_true', help='Clean existing environment first')
    parser.add_argument('--verify-only', action='store_true', help='Only verify existing installation')
    
    args = parser.parse_args()
    
    setup = StandalonePythonSetup()
    
    if args.clean:
        setup.clean_environment()
    
    if args.verify_only:
        setup.verify_installation()
    else:
        setup.setup()

if __name__ == '__main__':
    main()
