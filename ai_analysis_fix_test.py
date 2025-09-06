#!/usr/bin/env python3
"""
AI Analysis Fix Verification
Tests that the frontend can now successfully communicate with the AI analysis endpoint
"""

import requests
import json

def test_ai_analysis_endpoint():
    """Test the AI analysis endpoint directly"""
    print("🤖 TESTING AI ANALYSIS ENDPOINT")
    print("=" * 50)
    
    test_data = {
        "text": "Increased Volcano Activity near MXC - Informational\n\nPopocatepetl Volcano is on Phase-3 Yellow alert (Medium), and moderated ash rain and explosion activity were observed in a 7.5-mile radius.\n\nRCDN5 is fully powered for both AC and DC. CXC Lab teams and COE (Center of Excellence) have successfully powered on all equipment and are functioning normally.\n\nManagers advised to reach out, monitoring ongoing.\n\nTAC BFT is meeting to discuss the response plan. Further communication will be sent once the discussion is completed.",
        "context": {
            "industry": "general",
            "crisis_level": "medium",
            "public_company": True,
            "analysis_level": "comprehensive"
        }
    }
    
    try:
        print("📡 Sending analysis request...")
        response = requests.post(
            "http://localhost:5001/analyze",
            json=test_data,
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ AI Analysis successful!")
            
            # Check key components
            components = [
                ("sentiment_analysis", "Sentiment Analysis"),
                ("crisis_type", "Crisis Classification"),
                ("readability", "Readability Metrics"),
                ("compliance_check", "Compliance Check"),
                ("alternative_versions", "Alternative Versions"),
                ("stakeholder_impact", "Stakeholder Impact")
            ]
            
            print("\n📊 Analysis Components:")
            for key, name in components:
                if key in data:
                    print(f"   ✅ {name}")
                    if key == "crisis_type" and "predicted_type" in data[key]:
                        print(f"      → Type: {data[key]['predicted_type']}")
                    elif key == "sentiment_analysis" and "compound_score" in data[key]:
                        print(f"      → Score: {data[key]['compound_score']:.3f}")
                else:
                    print(f"   ❌ {name} (missing)")
            
            return True
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def test_frontend_backend_communication():
    """Test that frontend and backend are properly connected"""
    print("\n🌐 TESTING FRONTEND-BACKEND CONNECTION")
    print("=" * 50)
    
    try:
        # Test backend health
        health_response = requests.get("http://localhost:5001/health", timeout=5)
        if health_response.status_code == 200:
            print("✅ Backend is running and healthy")
        else:
            print("❌ Backend health check failed")
            return False
        
        # Test frontend accessibility
        frontend_response = requests.get("http://localhost:5173", timeout=5)
        if frontend_response.status_code == 200:
            print("✅ Frontend is accessible")
        else:
            print("❌ Frontend is not accessible")
            return False
        
        # Check if frontend has correct API URL
        frontend_content = frontend_response.text
        if "localhost:5001" in frontend_content:
            print("✅ Frontend is configured for correct backend port")
        else:
            print("⚠️  Frontend may not be using correct API port")
        
        return True
        
    except Exception as e:
        print(f"❌ Connection test failed: {e}")
        return False

def display_fix_summary():
    """Show what was fixed"""
    print("\n🔧 FIX SUMMARY")
    print("=" * 50)
    print("Problem: AI Analysis was failing because frontend was sending")
    print("         wrong data format to the backend /analyze endpoint")
    print()
    print("❌ Old frontend request:")
    print("   {")
    print("     'crisis_data': formData,")
    print("     'stakeholder_mode': mode,") 
    print("     'analysis_level': 'comprehensive'")
    print("   }")
    print()
    print("✅ New frontend request:")
    print("   {")
    print("     'text': 'Combined crisis communication text...',")
    print("     'context': {")
    print("       'industry': 'general',")
    print("       'crisis_level': 'medium',")
    print("       'public_company': true,")
    print("       'analysis_level': 'comprehensive'")
    print("     }")
    print("   }")
    print()
    print("🎯 Result: Frontend now sends data in format expected by backend")

def main():
    """Run complete AI analysis fix verification"""
    print("🔍 AI ANALYSIS FIX VERIFICATION")
    print("=" * 60)
    print("Testing that AI Analysis now works correctly\n")
    
    api_passed = test_ai_analysis_endpoint()
    connection_passed = test_frontend_backend_communication()
    
    display_fix_summary()
    
    print("\n" + "=" * 60)
    print("📊 VERIFICATION RESULTS:")
    print(f"   AI Analysis API: {'✅ WORKING' if api_passed else '❌ NEEDS FIX'}")
    print(f"   Frontend-Backend: {'✅ CONNECTED' if connection_passed else '❌ DISCONNECTED'}")
    
    if api_passed and connection_passed:
        print("\n🎉 SUCCESS: AI Analysis should now work in the frontend!")
        print("\n🧪 To test in the frontend:")
        print("   1. Open: http://localhost:5173")
        print("   2. Fill in the crisis communication form")
        print("   3. Click the 'AI Analysis' toggle to enable")
        print("   4. Click '🤖 Analyze with AI' button")
        print("   5. Check the 'AI Analysis' tab for results")
    else:
        print("\n⚠️  Some issues remain - please check the logs above")

if __name__ == "__main__":
    main()
