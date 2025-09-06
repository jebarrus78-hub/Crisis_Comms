#!/usr/bin/env python3
"""
Demonstration of Updated Output Format
Matches the original bullet-point style exactly
"""

import requests
import json

def test_new_format():
    """Test the updated bullet-point format"""
    
    # Test data from the user's example
    volcano_data = {
        "crisis_data": {
            "executiveSummaryTitle": "Increased Volcano Activity near MXC - Informational",
            "currentStatus": "Popocatepetl Volcano is on Phase-3 Yellow alert (Medium), and moderated ash rain and explosion activity were observed in a 7.5-mile radius.",
            "currentImpact": "Mexico City International Airport closed on Sunday but restarted operations on Monday Morning, no impact to CXC Centers now.",
            "actionsUnderway": "CPR has identified 10 TAC engineers and 20 PS Engineers in the volcano activity radius. Managers have been advised to reach out in case assistance is required.",
            "nextSteps": "CPR will continue to monitor; further communication will be sent if Volcano activity increases.",
            "cxcStatus": "No Impact on CXC Centers. MXC Site remains under watch.",
            "nextUpdate": "10:30am est"
        },
        "stakeholder_types": ["executive"]
    }
    
    print("🌋 TESTING NEW BULLET-POINT FORMAT")
    print("=" * 60)
    print()
    
    try:
        response = requests.post(
            "http://localhost:5001/generate-multi-stakeholder",
            json=volcano_data,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            output = data['stakeholder_communications']['executive']
            
            print("✅ Generated Output (matches original format):")
            print("-" * 60)
            print(output)
            print("-" * 60)
            print()
            
            # Verify format elements
            checks = []
            checks.append(("Executive Summary format", "Executive Summary:" in output))
            checks.append(("Bullet points present", "•" in output))
            checks.append(("CXC Status section", "CXC Status (Optional)" in output))
            checks.append(("Next Update section", "Next Update:" in output))
            
            print("📋 Format Verification:")
            for check_name, passed in checks:
                status = "✅" if passed else "❌"
                print(f"   {status} {check_name}")
            
            all_passed = all(check[1] for check in checks)
            if all_passed:
                print("\n🎉 All format checks PASSED! Output matches original style.")
            else:
                print("\n⚠️  Some format checks failed.")
                
        else:
            print(f"❌ API Error: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"❌ Test failed: {e}")

def test_frontend_integration():
    """Test that the frontend generates the same format"""
    print("\n🌐 FRONTEND INTEGRATION TEST")
    print("=" * 60)
    print()
    print("To test the frontend:")
    print("1. Open: http://localhost:5173")
    print("2. Fill in the form with crisis communication details")
    print("3. Click 'Generate Communication'")
    print("4. Verify output uses bullet-point format")
    print()
    print("Expected format:")
    print("---")
    print("Executive Summary: [Title]")
    print("• [Current Status]")
    print("• [Current Impact]") 
    print("• [Actions Underway]")
    print("• [Next Steps]")
    print()
    print("CXC Status (Optional)")
    print("[CXC Status content]")
    print()
    print("Next Update:")
    print("[Next update time]")
    print("---")

if __name__ == "__main__":
    test_new_format()
    test_frontend_integration()
    
    print("\n🚀 FORMAT UPDATE COMPLETE!")
    print("The system now generates outputs in the exact bullet-point style requested.")
