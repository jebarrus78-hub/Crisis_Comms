#!/usr/bin/env python3
"""
Integration Test Suite - Python AI + React Frontend
Tests all major endpoints and functionality
"""

import requests
import json
import time
import sys

# Configuration
BASE_URL = "http://localhost:5001"
FRONTEND_URL = "http://localhost:5173"

def test_health_endpoint():
    """Test if the backend is responding"""
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Health Check: Backend is running")
            print(f"   Status: {data.get('status')}")
            print(f"   AI System: {data.get('ai_system')}")
            return True
        else:
            print("❌ Health Check: Backend returned error")
            return False
    except Exception as e:
        print(f"❌ Health Check: Backend not accessible - {e}")
        return False

def test_analysis_endpoint():
    """Test the AI analysis endpoint"""
    test_data = {
        "text": "We are experiencing temporary service disruptions affecting customer login capabilities. Our engineering team is actively working to restore full functionality.",
        "industry": "financial",
        "crisis_level": "medium", 
        "public_company": True,
        "affected_systems": ["authentication", "user_portal"]
    }
    
    try:
        print("\n🧠 Testing AI Analysis Endpoint...")
        start_time = time.time()
        
        response = requests.post(f"{BASE_URL}/analyze", 
                               json=test_data, 
                               timeout=30)
        
        end_time = time.time()
        processing_time = end_time - start_time
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ AI Analysis: Completed in {processing_time:.2f} seconds")
            
            # Check key components
            if 'sentiment_analysis' in data:
                sentiment = data['sentiment_analysis']
                print(f"   📊 Sentiment Score: {sentiment.get('compound_score', 'N/A')}")
                
            if 'crisis_type' in data:
                crisis = data['crisis_type']
                print(f"   🎯 Crisis Type: {crisis.get('predicted_type', 'N/A')} ({crisis.get('confidence', 0)*100:.1f}%)")
                
            if 'readability' in data:
                readability = data['readability']
                print(f"   📖 Readability: Grade {readability.get('flesch_kincaid_grade', 'N/A')}")
                
            if 'compliance_check' in data:
                compliance = data['compliance_check']
                print(f"   ⚖️ Compliance: {'✅ Compliant' if compliance.get('compliant') else '❌ Issues found'}")
                
            return True
        else:
            print(f"❌ AI Analysis: Error {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ AI Analysis: Failed - {e}")
        return False

def test_multi_stakeholder_generation():
    """Test multi-stakeholder output generation"""
    test_data = {
        "crisis_data": {
            "executiveSummaryTitle": "Service Disruption - Customer Login Systems",
            "currentStatus": "Authentication services experiencing intermittent failures",
            "currentImpact": "20% of customers unable to access accounts",
            "actionsUnderway": "Engineering team implementing hotfix",
            "nextSteps": "Full service restoration expected within 2 hours",
            "nextUpdate": "Update in 30 minutes"
        },
        "stakeholder_types": ["executive", "technical", "public", "internal"]
    }
    
    try:
        print("\n👥 Testing Multi-Stakeholder Generation...")
        start_time = time.time()
        
        response = requests.post(f"{BASE_URL}/generate-multi-stakeholder",
                               json=test_data,
                               timeout=30)
        
        end_time = time.time()
        processing_time = end_time - start_time
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Multi-Stakeholder: Generated in {processing_time:.2f} seconds")
            
            if 'stakeholder_communications' in data:
                stakeholders = data['stakeholder_communications']
                print(f"   📋 Generated communications for {len(stakeholders)} stakeholder types")
                for stakeholder_type in stakeholders:
                    print(f"      • {stakeholder_type.title()}")
                    
            return True
        else:
            print(f"❌ Multi-Stakeholder: Error {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Multi-Stakeholder: Failed - {e}")
        return False

def test_frontend_accessibility():
    """Test if frontend is accessible"""
    try:
        response = requests.get(FRONTEND_URL, timeout=5)
        if response.status_code == 200:
            print("✅ Frontend: React app is accessible")
            return True
        else:
            print("❌ Frontend: Not responding correctly")
            return False
    except Exception as e:
        print(f"❌ Frontend: Not accessible - {e}")
        return False

def run_performance_test():
    """Run a quick performance test"""
    print("\n⚡ Performance Test - Multiple Concurrent Requests...")
    
    test_data = {
        "text": "Emergency: Critical system failure detected",
        "industry": "technology",
        "crisis_level": "critical",
        "public_company": True
    }
    
    start_time = time.time()
    success_count = 0
    
    for i in range(5):
        try:
            response = requests.post(f"{BASE_URL}/analyze", 
                                   json=test_data, 
                                   timeout=10)
            if response.status_code == 200:
                success_count += 1
        except:
            pass
    
    end_time = time.time()
    total_time = end_time - start_time
    
    print(f"   📈 Completed {success_count}/5 requests in {total_time:.2f} seconds")
    print(f"   ⚡ Average response time: {total_time/5:.2f} seconds per request")

def main():
    """Run the complete integration test suite"""
    print("🚀 INTEGRATION TEST SUITE")
    print("=" * 50)
    print("Testing Python AI + React Frontend Integration")
    print()
    
    tests_passed = 0
    total_tests = 0
    
    # Test 1: Health Check
    total_tests += 1
    if test_health_endpoint():
        tests_passed += 1
    
    # Test 2: Frontend
    total_tests += 1
    if test_frontend_accessibility():
        tests_passed += 1
    
    # Test 3: AI Analysis
    total_tests += 1
    if test_analysis_endpoint():
        tests_passed += 1
    
    # Test 4: Multi-Stakeholder
    total_tests += 1
    if test_multi_stakeholder_generation():
        tests_passed += 1
    
    # Performance Test
    run_performance_test()
    
    # Summary
    print("\n" + "=" * 50)
    print(f"📊 TEST SUMMARY: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("🎉 ALL TESTS PASSED - System is fully operational!")
        print("\n🌐 Access the application at:")
        print(f"   Frontend: {FRONTEND_URL}")
        print(f"   AI Backend: {BASE_URL}")
    else:
        print("⚠️  Some tests failed - please check the logs above")
        sys.exit(1)

if __name__ == "__main__":
    main()
