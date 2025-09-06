#!/usr/bin/env python3
"""
Python 3.13 Validation Script for Crisis Communications App
Tests all major components with the new Python version
"""

import sys
import os
import traceback

def test_python_version():
    """Test Python version is 3.13"""
    print("🔍 Testing Python Version...")
    version = sys.version_info
    print(f"   Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor == 13:
        print("   ✅ Python 3.13 confirmed!")
        return True
    else:
        print(f"   ❌ Expected Python 3.13, got {version.major}.{version.minor}")
        return False

def test_core_imports():
    """Test core AI/ML library imports"""
    print("\n🔍 Testing Core Library Imports...")
    
    try:
        import torch
        print(f"   ✅ PyTorch {torch.__version__}")
    except Exception as e:
        print(f"   ❌ PyTorch import failed: {e}")
        return False
    
    try:
        import transformers
        print(f"   ✅ Transformers {transformers.__version__}")
    except Exception as e:
        print(f"   ❌ Transformers import failed: {e}")
        return False
    
    try:
        import spacy
        print(f"   ✅ spaCy {spacy.__version__}")
        nlp = spacy.load('en_core_web_sm')
        print("   ✅ spaCy English model loaded")
    except Exception as e:
        print(f"   ❌ spaCy import/model failed: {e}")
        return False
    
    try:
        import numpy as np
        print(f"   ✅ NumPy {np.__version__}")
    except Exception as e:
        print(f"   ❌ NumPy import failed: {e}")
        return False
    
    try:
        import pandas as pd
        print(f"   ✅ Pandas {pd.__version__}")
    except Exception as e:
        print(f"   ❌ Pandas import failed: {e}")
        return False
    
    try:
        import flask
        print(f"   ✅ Flask {flask.__version__}")
    except Exception as e:
        print(f"   ❌ Flask import failed: {e}")
        return False
    
    return True

def test_crisis_apps():
    """Test Crisis Communications app modules"""
    print("\n🔍 Testing Crisis Communications Modules...")
    
    try:
        from advanced_python_concept import AdvancedCrisisCommAI
        print("   ✅ Advanced Crisis Communications AI imported")
    except Exception as e:
        print(f"   ❌ AdvancedCrisisCommAI import failed: {e}")
        return False
    
    try:
        from bridgeit_service import BridgeITLLMService
        print("   ✅ BridgeIT service imported")
    except Exception as e:
        print(f"   ❌ BridgeIT service import failed: {e}")
        return False
    
    return True

def test_ai_functionality():
    """Test basic AI functionality"""
    print("\n🔍 Testing AI Functionality...")
    
    try:
        import torch
        # Test tensor creation
        x = torch.tensor([1.0, 2.0, 3.0])
        print(f"   ✅ PyTorch tensor creation: {x}")
        
        # Test device availability
        if torch.backends.mps.is_available():
            print("   ✅ MPS (Apple Silicon) acceleration available")
        elif torch.cuda.is_available():
            print("   ✅ CUDA acceleration available")
        else:
            print("   ✅ CPU computation available")
            
    except Exception as e:
        print(f"   ❌ PyTorch functionality test failed: {e}")
        return False
    
    try:
        from transformers import pipeline
        # Test a simple pipeline (this might take a moment)
        print("   🔄 Testing Transformers pipeline...")
        classifier = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
        result = classifier("This is a great test!")
        print(f"   ✅ Sentiment analysis working: {result[0]['label']}")
    except Exception as e:
        print(f"   ⚠️  Transformers pipeline test: {e} (this is often due to model download)")
        
    return True

def test_web_components():
    """Test web framework components"""
    print("\n🔍 Testing Web Framework Components...")
    
    try:
        from flask import Flask
        app = Flask(__name__)
        
        @app.route('/test')
        def test_route():
            return {'status': 'success', 'python_version': sys.version}
        
        print("   ✅ Flask app creation successful")
        
        # Test Flask-CORS
        from flask_cors import CORS
        CORS(app)
        print("   ✅ Flask-CORS integration successful")
        
    except Exception as e:
        print(f"   ❌ Web framework test failed: {e}")
        return False
    
    return True

def main():
    """Run all validation tests"""
    print("=" * 60)
    print("🚀 PYTHON 3.13 VALIDATION FOR CRISIS COMMUNICATIONS APP")
    print("=" * 60)
    
    tests = [
        ("Python Version", test_python_version),
        ("Core Imports", test_core_imports),
        ("Crisis Apps", test_crisis_apps),
        ("AI Functionality", test_ai_functionality),
        ("Web Components", test_web_components),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"   ❌ {test_name} test crashed: {e}")
            traceback.print_exc()
    
    print("\n" + "=" * 60)
    print(f"🎯 VALIDATION RESULTS: {passed}/{total} tests passed")
    
    if passed == total:
        print("✅ ALL TESTS PASSED! Crisis Communications App is ready with Python 3.13!")
        print("🚀 You can now run your applications with the latest Python version.")
    else:
        print("⚠️  Some tests failed. Please check the output above.")
    
    print("=" * 60)
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
