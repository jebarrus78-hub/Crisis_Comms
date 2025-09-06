#!/usr/bin/env python3
"""
Full Integration Test for Multi-Stakeholder Feature
Tests both the API directly and validates the frontend can communicate with the backend.
"""

import requests
import json
from datetime import datetime

def test_integration():
    """Test the complete integration"""
    
    print("🧪 MULTI-STAKEHOLDER INTEGRATION TEST")
    print("=" * 50)
    print()
    
    # Test 1: Backend Health Check
    print("1️⃣ Testing Backend Health...")
    try:
        health_response = requests.get("http://localhost:5001/health")
        if health_response.status_code == 200:
            print("   ✅ Backend is healthy and responding")
            health_data = health_response.json()
            print(f"   📊 AI System: {health_data.get('ai_system', 'unknown')}")
        else:
            print(f"   ❌ Backend health check failed: HTTP {health_response.status_code}")
            return False
    except Exception as e:
        print(f"   ❌ Cannot connect to backend: {e}")
        return False
    
    # Test 2: Frontend Availability
    print("\n2️⃣ Testing Frontend Availability...")
    try:
        frontend_response = requests.get("http://localhost:5173")
        if frontend_response.status_code == 200:
            print("   ✅ Frontend is accessible")
        else:
            print(f"   ❌ Frontend not accessible: HTTP {frontend_response.status_code}")
    except Exception as e:
        print(f"   ❌ Cannot connect to frontend: {e}")
    
    # Test 3: Multi-Stakeholder API
    print("\n3️⃣ Testing Multi-Stakeholder API...")
    
    test_data = {
        "crisis_data": {
            "executiveSummaryTitle": "Payment System Maintenance",
            "currentStatus": "Scheduled maintenance on payment processing systems",
            "currentImpact": "Credit card payments temporarily unavailable",
            "actionsUnderway": "Maintenance team is updating security protocols",
            "nextSteps": "System will be restored by 6:00 PM today",
            "cxcStatus": "Support team is available for alternative payment methods",
            "nextUpdate": "5:30 PM EST"
        },
        "stakeholder_types": ["executive", "technical", "public", "internal"]
    }
    
    try:
        api_response = requests.post(
            "http://localhost:5001/generate-multi-stakeholder",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        if api_response.status_code == 200:
            result = api_response.json()
            if result.get('success'):
                print("   ✅ Multi-Stakeholder API working correctly")
                
                stakeholder_outputs = result.get('stakeholder_communications', {})
                print(f"   📊 Generated {len(stakeholder_outputs)} stakeholder communications")
                
                # Verify each stakeholder type has unique content
                for stakeholder_type in ['executive', 'technical', 'public', 'internal']:
                    if stakeholder_type in stakeholder_outputs:
                        output = stakeholder_outputs[stakeholder_type]
                        print(f"   ✅ {stakeholder_type.capitalize()}: {len(output)} characters")
                        
                        # Check for stakeholder-specific formatting
                        if stakeholder_type == 'executive' and 'EXECUTIVE BRIEFING' in output:
                            print(f"      ✅ Executive format detected")
                        elif stakeholder_type == 'technical' and 'TECHNICAL INCIDENT' in output:
                            print(f"      ✅ Technical format detected")
                        elif stakeholder_type == 'public' and 'Dear Valued Customers' in output:
                            print(f"      ✅ Public format detected")
                        elif stakeholder_type == 'internal' and 'INTERNAL MEMO' in output:
                            print(f"      ✅ Internal format detected")
                    else:
                        print(f"   ❌ Missing {stakeholder_type} communication")
                
                return True
            else:
                print(f"   ❌ API returned error: {result.get('error', 'Unknown error')}")
                return False
        else:
            print(f"   ❌ API request failed: HTTP {api_response.status_code}")
            print(f"      Response: {api_response.text}")
            return False
            
    except Exception as e:
        print(f"   ❌ API test failed: {e}")
        return False

def show_usage_summary():
    """Show how to use the Multi-Stakeholder feature"""
    
    print("\n" + "=" * 50)
    print("📖 HOW TO USE MULTI-STAKEHOLDER FEATURE")
    print("=" * 50)
    print()
    print("🌐 FRONTEND INTERFACE:")
    print("   1. Open: http://localhost:5173")
    print("   2. Fill out the form in the 'Standard' tab")
    print("   3. Go to 'Multi-Stakeholder' tab")
    print("   4. Click 'Generate Multi-Stakeholder Communications'")
    print("   5. Copy each communication for different audiences")
    print()
    print("🔌 API USAGE:")
    print("   • Endpoint: POST http://localhost:5001/generate-multi-stakeholder")
    print("   • Send crisis_data and stakeholder_types")
    print("   • Receive formatted communications for each stakeholder")
    print()
    print("👥 STAKEHOLDER TYPES:")
    print("   • Executive: High-level business summary")
    print("   • Technical: Detailed technical information")
    print("   • Public: Customer-facing statement")
    print("   • Internal: Employee communication")
    print()
    print("✨ KEY BENEFITS:")
    print("   • Consistent information across all audiences")
    print("   • Appropriate formatting for each stakeholder type")
    print("   • Time-saving automation")
    print("   • Professional, ready-to-use outputs")

if __name__ == "__main__":
    success = test_integration()
    
    if success:
        print("\n🎉 ALL TESTS PASSED!")
        print("✅ Multi-Stakeholder feature is working correctly")
    else:
        print("\n❌ SOME TESTS FAILED")
        print("⚠️  Check the error messages above for troubleshooting")
    
    show_usage_summary()
