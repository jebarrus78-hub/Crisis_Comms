#!/usr/bin/env python3
"""
Compliance Check Analysis Demo
Shows how the compliance scoring works and provides examples of high vs low compliance scores.
"""

import requests
import json

def test_compliance_analysis():
    """Test compliance checking with different scenarios"""
    
    print("🔍 COMPLIANCE CHECK ANALYSIS DEMO")
    print("=" * 60)
    print()
    print("The compliance check analyzes crisis communications for:")
    print("1. 📊 Financial services regulatory requirements (SEC)")
    print("2. 🏢 Public company disclosure obligations")
    print("3. 🏥 Healthcare privacy compliance (HIPAA)")
    print("4. ⚡ Utilities safety requirements")
    print()
    
    # Test scenarios
    test_cases = [
        {
            "name": "HIGH COMPLIANCE SCORE",
            "description": "Generic system outage - no regulatory triggers",
            "text": "We are currently experiencing a technical issue with our user portal. Our engineering team is working to resolve this quickly. We will provide updates every 30 minutes.",
            "context": {
                "industry": "technology",
                "public_company": False,
                "crisis_level": "medium"
            }
        },
        {
            "name": "LOW COMPLIANCE SCORE - Financial",
            "description": "Financial services with material impact but no SEC disclosure",
            "text": "Our trading platform is experiencing significant material impact on client portfolios. Revenue processing may be affected during this outage.",
            "context": {
                "industry": "financial",
                "public_company": True,
                "crisis_level": "high"
            }
        },
        {
            "name": "LOW COMPLIANCE SCORE - Public Company",
            "description": "Public company mentioning revenue without proper disclosure",
            "text": "The outage may affect our quarterly profit margins and revenue expectations. Customer loss could be significant.",
            "context": {
                "industry": "retail",
                "public_company": True,
                "crisis_level": "critical"
            }
        },
        {
            "name": "MEDIUM COMPLIANCE SCORE",
            "description": "Financial services with proper considerations",
            "text": "Our system is experiencing technical difficulties. We are working with SEC compliance to ensure proper disclosure of any material impacts.",
            "context": {
                "industry": "financial",
                "public_company": True,
                "crisis_level": "medium"
            }
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"🧪 TEST CASE {i}: {test_case['name']}")
        print("-" * 40)
        print(f"📝 Scenario: {test_case['description']}")
        print(f"🏭 Industry: {test_case['context']['industry']}")
        print(f"🏢 Public Company: {test_case['context']['public_company']}")
        print()
        print("📄 Communication Text:")
        print(f'"{test_case["text"]}"')
        print()
        
        try:
            # Make API request
            response = requests.post(
                "http://localhost:5001/analyze",
                json={
                    "text": test_case["text"],
                    "context": test_case["context"]
                },
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                analysis = response.json()
                compliance = analysis.get('compliance_check', {})
                
                # Show compliance results
                is_compliant = compliance.get('compliant', False)
                issues = compliance.get('issues', [])
                recommendations = compliance.get('recommendations', [])
                
                compliance_score = 100 if is_compliant else max(0, 100 - len(issues) * 50)
                
                print(f"📊 COMPLIANCE ANALYSIS:")
                print(f"   ✅ Compliant: {'YES' if is_compliant else 'NO'}")
                print(f"   📈 Score: {compliance_score}%")
                print(f"   ⚠️  Issues Found: {len(issues)}")
                
                if issues:
                    print(f"   🚨 Compliance Issues:")
                    for issue in issues:
                        print(f"      • {issue}")
                
                if recommendations:
                    print(f"   💡 Recommendations:")
                    for rec in recommendations:
                        print(f"      • {rec}")
                
                print()
            else:
                print(f"❌ API Error: HTTP {response.status_code}")
                print(f"Response: {response.text}")
        
        except requests.exceptions.ConnectionError:
            print("❌ Cannot connect to backend server!")
            print("🔧 Make sure the backend is running: python ai_web_interface.py")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
        
        print("=" * 60)
        print()

def explain_compliance_scoring():
    """Explain how compliance scoring works"""
    
    print("🎓 HOW COMPLIANCE SCORING WORKS")
    print("=" * 50)
    print()
    print("📋 The system checks for specific regulatory triggers:")
    print()
    print("1. 💰 FINANCIAL SERVICES COMPLIANCE:")
    print("   • Trigger: industry = 'financial' + mentions 'material impact'")
    print("   • Requirement: Must mention 'SEC' for proper disclosure")
    print("   • Penalty: -50% if SEC disclosure missing")
    print()
    print("2. 🏢 PUBLIC COMPANY COMPLIANCE:")
    print("   • Trigger: public_company = True + mentions revenue/profit/loss")
    print("   • Requirement: Must verify investor disclosure compliance")
    print("   • Penalty: -50% if disclosure not addressed")
    print()
    print("3. 🏥 HEALTHCARE COMPLIANCE (Future):")
    print("   • Would check for HIPAA compliance")
    print("   • Patient privacy requirements")
    print()
    print("4. ⚡ UTILITIES COMPLIANCE (Future):")
    print("   • Safety measures disclosure")
    print("   • Emergency services coordination")
    print()
    print("📊 SCORING CALCULATION:")
    print("   • Base Score: 100%")
    print("   • Each issue found: -50%")
    print("   • Minimum score: 0%")
    print()
    print("✅ HIGH SCORE (80-100%):")
    print("   • No regulatory triggers detected")
    print("   • All requirements met")
    print("   • Ready for publication")
    print()
    print("⚠️  MEDIUM SCORE (50-79%):")
    print("   • Some compliance considerations needed")
    print("   • Review recommended")
    print()
    print("🚨 LOW SCORE (0-49%):")
    print("   • Major compliance issues detected")
    print("   • Legal review required")
    print("   • Cannot publish without revision")

if __name__ == "__main__":
    explain_compliance_scoring()
    print()
    test_compliance_analysis()
