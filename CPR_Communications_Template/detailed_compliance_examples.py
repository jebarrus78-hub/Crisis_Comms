#!/usr/bin/env python3
"""
Extended Compliance Examples - Shows specific scenarios that trigger different compliance scores
"""

import requests
import json

def test_specific_compliance_scenarios():
    """Test specific compliance scenarios to understand scoring"""
    
    print("🔬 DETAILED COMPLIANCE SCORING EXAMPLES")
    print("=" * 70)
    print()
    
    test_scenarios = [
        {
            "title": "🟢 PERFECT SCORE (100%)",
            "description": "Simple tech issue, no regulatory triggers",
            "text": "We are experiencing a temporary system maintenance. Service will be restored in 1 hour. Contact support at help@company.com for assistance.",
            "context": {"industry": "technology", "public_company": False, "crisis_level": "low"},
            "expected_score": "100%",
            "triggers": "None"
        },
        
        {
            "title": "🟡 HIGH SCORE (85%)",
            "description": "Minor warning for missing timeline in high crisis",
            "text": "We are experiencing a critical system outage. Our engineering team is working to resolve this issue. We will provide regular updates.",
            "context": {"industry": "retail", "public_company": False, "crisis_level": "critical"},
            "expected_score": "85%",
            "triggers": "Missing timeline info (-15%)"
        },
        
        {
            "title": "🟠 MEDIUM SCORE (70%)",
            "description": "Critical crisis with multiple warnings",
            "text": "We are experiencing a critical system outage. Our engineering team is working to resolve this issue.",
            "context": {"industry": "retail", "public_company": False, "crisis_level": "critical"},
            "expected_score": "70%",
            "triggers": "Missing timeline (-15%) + Missing contact info (-15%)"
        },
        
        {
            "title": "🔴 LOW SCORE (50%)",
            "description": "Public company mentioning financials without disclosure",
            "text": "System outage affecting our revenue stream and profit margins for Q4.",
            "context": {"industry": "retail", "public_company": True, "crisis_level": "medium"},
            "expected_score": "50%",
            "triggers": "Missing investor disclosure (-50%)"
        },
        
        {
            "title": "🔴 VERY LOW SCORE (35%)",
            "description": "Financial services with forward-looking statement",
            "text": "We expect this will significantly impact trading and we anticipate revenue losses. Our portfolio management will be affected.",
            "context": {"industry": "financial", "public_company": True, "crisis_level": "high"},
            "expected_score": "35%",
            "triggers": "Missing investor disclosure (-50%) + Missing forward-looking disclaimer (-15%)"
        },
        
        {
            "title": "🚨 CRITICAL SCORE (0%)",
            "description": "Multiple critical violations",
            "text": "We guarantee that trading will resume soon. The material impact on portfolios is significant. Revenue and profit will be affected.",
            "context": {"industry": "financial", "public_company": True, "crisis_level": "high"},
            "expected_score": "0%",
            "triggers": "Prohibited guarantee language (-50%) + Missing SEC disclosure (-50%)"
        },
        
        {
            "title": "🏥 HEALTHCARE VIOLATION (50%)",
            "description": "Healthcare with potential HIPAA issue",
            "text": "Patient records system is down. Medical information may be temporarily unavailable.",
            "context": {"industry": "healthcare", "public_company": False, "crisis_level": "high"},
            "expected_score": "50%",
            "triggers": "Missing HIPAA compliance mention (-50%)"
        },
        
        {
            "title": "⚡ UTILITIES SAFETY (50%)",
            "description": "Utilities emergency without safety info",
            "text": "Gas leak detected in downtown area. Emergency crews are responding.",
            "context": {"industry": "utilities", "public_company": False, "crisis_level": "critical"},
            "expected_score": "50%",
            "triggers": "Missing safety guidance (-50%)"
        }
    ]
    
    for i, scenario in enumerate(test_scenarios, 1):
        print(f"📋 SCENARIO {i}: {scenario['title']}")
        print("-" * 50)
        print(f"📝 Description: {scenario['description']}")
        print(f"🎯 Expected Score: {scenario['expected_score']}")
        print(f"⚡ Triggers: {scenario['triggers']}")
        print()
        print("📄 Communication Text:")
        print(f'"{scenario["text"]}"')
        print()
        print(f"🏭 Context: {scenario['context']}")
        print()
        
        try:
            response = requests.post(
                "http://localhost:5001/analyze",
                json={
                    "text": scenario["text"],
                    "context": scenario["context"]
                },
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                analysis = response.json()
                compliance = analysis.get('compliance_check', {})
                
                score = compliance.get('score', 0)
                is_compliant = compliance.get('compliant', False)
                issues = compliance.get('issues', [])
                warnings = compliance.get('warnings', [])
                recommendations = compliance.get('recommendations', [])
                
                print(f"📊 ACTUAL RESULTS:")
                print(f"   📈 Score: {score}%")
                print(f"   ✅ Compliant: {'YES' if is_compliant else 'NO'}")
                print(f"   🚨 Critical Issues: {len(issues)}")
                print(f"   ⚠️  Warnings: {len(warnings)}")
                
                if issues:
                    print(f"   🚨 Critical Issues:")
                    for issue in issues:
                        print(f"      • {issue}")
                
                if warnings:
                    print(f"   ⚠️  Warnings:")
                    for warning in warnings:
                        print(f"      • {warning}")
                
                if recommendations:
                    print(f"   💡 Recommendations:")
                    for rec in recommendations:
                        print(f"      • {rec}")
                
                # Show score interpretation
                if score >= 90:
                    print(f"   🟢 Interpretation: Excellent - Ready for publication")
                elif score >= 75:
                    print(f"   🟡 Interpretation: Good - Minor review recommended")
                elif score >= 50:
                    print(f"   🟠 Interpretation: Fair - Review required")
                elif score >= 25:
                    print(f"   🔴 Interpretation: Poor - Major revisions needed")
                else:
                    print(f"   🚨 Interpretation: Critical - Legal review required")
                
            else:
                print(f"❌ API Error: HTTP {response.status_code}")
        
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print()
        print("=" * 70)
        print()

def show_compliance_summary():
    """Show summary of compliance checking system"""
    
    print("📋 COMPLIANCE SCORING SUMMARY")
    print("=" * 40)
    print()
    print("🎯 SCORING BREAKDOWN:")
    print("   • Base Score: 100%")
    print("   • Critical Issues: -50% each")
    print("   • Warnings: -15% each")
    print()
    print("🚨 CRITICAL ISSUES (-50% each):")
    print("   • Financial: Missing SEC disclosure for material impact")
    print("   • Financial: Prohibited guarantee language")
    print("   • Public Company: Missing investor disclosure")
    print("   • Healthcare: Missing HIPAA compliance")
    print("   • Utilities: Missing safety information")
    print()
    print("⚠️  WARNINGS (-15% each):")
    print("   • Financial: Missing investment disclaimers")
    print("   • Public Company: Missing forward-looking disclaimers")
    print("   • Healthcare: Missing medical disclaimers")
    print("   • High Crisis: Missing timeline information")
    print("   • High Crisis: Missing contact information")
    print()
    print("📊 SCORE RANGES:")
    print("   • 90-100%: 🟢 Excellent (Ready to publish)")
    print("   • 75-89%:  🟡 Good (Minor review)")
    print("   • 50-74%:  🟠 Fair (Review required)")
    print("   • 25-49%:  🔴 Poor (Major revisions)")
    print("   • 0-24%:   🚨 Critical (Legal review)")

if __name__ == "__main__":
    show_compliance_summary()
    print()
    test_specific_compliance_scenarios()
