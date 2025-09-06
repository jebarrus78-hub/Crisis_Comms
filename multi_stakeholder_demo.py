#!/usr/bin/env python3
"""
Multi-Stakeholder Communication Demo
Demonstrates how the multi-stakeholder feature works with different outputs for different audiences.
"""

import requests
import json
from datetime import datetime

# API endpoint
API_BASE = "http://localhost:5001"

def test_multi_stakeholder():
    """Test the multi-stakeholder endpoint with sample data"""
    
    # Sample crisis data
    crisis_data = {
        "executiveSummaryTitle": "System Outage - Customer Database",
        "currentStatus": "Our primary customer database is experiencing intermittent connectivity issues",
        "currentImpact": "Approximately 15% of customers may experience delays accessing their accounts",
        "actionsUnderway": "Engineering team has identified the root cause and is implementing a fix",
        "nextSteps": "Full system restore expected within 2 hours, monitoring continues",
        "cxcStatus": "Customer support team has been notified and is handling inquiries",
        "nextUpdate": "Next update scheduled for 4:00 PM EST"
    }
    
    # Stakeholder types to generate
    stakeholder_types = ['executive', 'technical', 'public', 'internal']
    
    print("🚀 Testing Multi-Stakeholder Communication Generator")
    print("=" * 60)
    print(f"⏰ Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"📊 Crisis: {crisis_data['executiveSummaryTitle']}")
    print(f"👥 Stakeholder Types: {', '.join(stakeholder_types)}")
    print()
    
    try:
        # Make API request
        response = requests.post(
            f"{API_BASE}/generate-multi-stakeholder",
            json={
                "crisis_data": crisis_data,
                "stakeholder_types": stakeholder_types
            },
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get('success'):
                print("✅ Multi-Stakeholder Generation Successful!")
                print()
                
                # Display each stakeholder communication
                stakeholder_communications = data.get('stakeholder_communications', {})
                
                for stakeholder_type, communication in stakeholder_communications.items():
                    print(f"📋 {stakeholder_type.upper()} COMMUNICATION")
                    print("=" * 50)
                    print(communication)
                    print()
                    print("-" * 50)
                    print()
                
                print("🎯 KEY DIFFERENCES TO NOTICE:")
                print("• Executive: High-level summary for leadership")
                print("• Technical: Same content but formatted for technical teams")
                print("• Public: Customer-facing language")
                print("• Internal: Employee-focused communication")
                print()
                print("📋 The AI system formats each communication appropriately")
                print("   for its target audience while maintaining consistent information.")
                
            else:
                print("❌ Generation failed:", data.get('error', 'Unknown error'))
        
        else:
            print(f"❌ API Error: HTTP {response.status_code}")
            print(f"Response: {response.text}")
    
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend server!")
        print("🔧 Make sure the backend is running: python ai_web_interface.py")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def explain_how_it_works():
    """Explain how the multi-stakeholder feature works"""
    
    print("\n" + "=" * 60)
    print("🎓 HOW MULTI-STAKEHOLDER WORKS")
    print("=" * 60)
    print()
    print("1. 📝 INPUT: You fill out the standard crisis communication form")
    print("   - Executive Summary Title")
    print("   - Current Status")
    print("   - Current Impact")
    print("   - Actions Underway")
    print("   - Next Steps")
    print("   - CXC Status (optional)")
    print("   - Next Update (optional)")
    print()
    print("2. 🎯 PROCESSING: The system takes your input and generates")
    print("   customized versions for different stakeholder types:")
    print("   - Executive: Leadership summary")
    print("   - Technical: Technical team details")
    print("   - Public: Customer-facing statement")
    print("   - Internal: Employee communication")
    print()
    print("3. 📤 OUTPUT: You get 4 different formatted communications")
    print("   that you can copy and use for different audiences")
    print()
    print("4. 🔄 USAGE IN FRONTEND:")
    print("   - Fill out the form in the 'Standard' tab")
    print("   - Go to 'Multi-Stakeholder' tab")
    print("   - Click 'Generate Multi-Stakeholder Communications'")
    print("   - View and copy individual communications")
    print()
    print("💡 PRO TIP: Each output maintains the same core information")
    print("   but is formatted appropriately for its target audience!")

if __name__ == "__main__":
    explain_how_it_works()
    print()
    test_multi_stakeholder()
