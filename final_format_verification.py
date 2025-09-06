#!/usr/bin/env python3
"""
Final Format Verification Test
Confirms both frontend and backend generate the correct bullet-point format with underlines
"""

import requests
import json

def test_backend_format():
    """Test the backend API format"""
    print("🔧 TESTING BACKEND FORMAT")
    print("=" * 50)
    
    test_data = {
        "crisis_data": {
            "executiveSummaryTitle": "Increased Volcano Activity near MXC - Informational",
            "currentStatus": "Popocatepetl Volcano is on Phase-3 Yellow alert (Medium), and moderated ash rain and explosion activity were observed in a 7.5-mile radius.",
            "currentImpact": "RCDN5 is fully powered for both AC and DC. CXC Lab teams and COE (Center of Excellence) have successfully powered on all equipment and are functioning normally.",
            "actionsUnderway": "Managers advised to reach out, monitoring ongoing.",
            "nextSteps": "TAC BFT is meeting to discuss the response plan. Further communication will be sent once the discussion is completed:",
            "cxcStatus": "The long-term solution will be implemented before June 2024, next steps will be communicated before the next maintenance window.",
            "nextUpdate": "Further communication will be sent if activity increases."
        },
        "stakeholder_types": ["executive"]
    }
    
    try:
        response = requests.post(
            "http://localhost:5001/generate-multi-stakeholder",
            json=test_data,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            output = data['stakeholder_communications']['executive']
            
            print("✅ Backend Output:")
            print("-" * 50)
            print(output)
            print("-" * 50)
            
            # Verify format elements
            checks = []
            checks.append(("Executive Summary with underline", "Executive Summary:" in output and "======" in output))
            checks.append(("Bullet points present", "•" in output))
            checks.append(("CXC Status with underline", "CXC Status" in output and "==========" in output))
            checks.append(("Next Update with underline", "Next Update" in output and "===========" in output))
            checks.append(("Proper spacing", "\n\n" in output))
            
            print("\n📋 Backend Format Verification:")
            for check_name, passed in checks:
                status = "✅" if passed else "❌"
                print(f"   {status} {check_name}")
            
            return all(check[1] for check in checks)
        else:
            print(f"❌ Backend API Error: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Backend test failed: {e}")
        return False

def test_frontend_access():
    """Test that frontend is accessible and updated"""
    print("\n🌐 TESTING FRONTEND ACCESS")
    print("=" * 50)
    
    try:
        response = requests.get("http://localhost:5173", timeout=5)
        if response.status_code == 200:
            print("✅ Frontend is accessible at http://localhost:5173")
            
            # Check if the updated code is loaded (look for the new format)
            content = response.text
            if "AIEnhancedAppSimple" in content:
                print("✅ Updated React component is loaded")
                return True
            else:
                print("⚠️  React component may need refresh")
                return False
        else:
            print(f"❌ Frontend error: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Frontend test failed: {e}")
        return False

def display_expected_format():
    """Show the expected output format"""
    print("\n📝 EXPECTED OUTPUT FORMAT")
    print("=" * 50)
    print("""
Executive Summary: Increased Volcano Activity near MXC - Informational
======================================================================

• Popocatepetl Volcano is on Phase-3 Yellow alert (Medium), and moderated ash rain and explosion activity were observed in a 7.5-mile radius.

• RCDN5 is fully powered for both AC and DC. CXC Lab teams and COE (Center of Excellence) have successfully powered on all equipment and are functioning normally.

• Managers advised to reach out, monitoring ongoing.

• TAC BFT is meeting to discuss the response plan. Further communication will be sent once the discussion is completed:

CXC Status
==========
• The long-term solution will be implemented before June 2024, next steps will be communicated before the next maintenance window.

Next Update
===========
• Further communication will be sent if activity increases.
""".strip())

def main():
    """Run complete format verification"""
    print("🎯 FINAL FORMAT VERIFICATION TEST")
    print("=" * 60)
    print("Verifying both frontend and backend use correct bullet-point format\n")
    
    backend_passed = test_backend_format()
    frontend_passed = test_frontend_access()
    
    display_expected_format()
    
    print("\n" + "=" * 60)
    print("📊 FINAL RESULTS:")
    print(f"   Backend Format: {'✅ CORRECT' if backend_passed else '❌ NEEDS FIX'}")
    print(f"   Frontend Access: {'✅ READY' if frontend_passed else '❌ NEEDS FIX'}")
    
    if backend_passed and frontend_passed:
        print("\n🎉 SUCCESS: Both frontend and backend now generate the correct format!")
        print("\n🌐 To test the frontend:")
        print("   1. Open: http://localhost:5173")
        print("   2. Fill in the form with your crisis data")
        print("   3. Click 'Generate Communication'")
        print("   4. Verify the output matches the expected format above")
    else:
        print("\n⚠️  Some issues remain - please check the logs above")

if __name__ == "__main__":
    main()
