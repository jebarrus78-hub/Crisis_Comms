# AI Analysis Compliance Check - Complete Guide

## 🎯 What is the Compliance Check?

The compliance check is an AI-powered feature that analyzes your crisis communications for **regulatory, legal, and industry-specific requirements**. It provides a **percentage score (0-100%)** and identifies potential compliance issues before you publish your communication.

## 📊 How Compliance Scoring Works

### Base Scoring System
- **Starting Score**: 100%
- **Critical Issues**: -50% each
- **Warnings**: -15% each
- **Minimum Score**: 0%

### Score Interpretation
- **90-100%**: 🟢 **Excellent** - Ready to publish
- **75-89%**: 🟡 **Good** - Minor review recommended  
- **50-74%**: 🟠 **Fair** - Review required
- **25-49%**: 🔴 **Poor** - Major revisions needed
- **0-24%**: 🚨 **Critical** - Legal review required

## 🚨 Critical Issues (-50% each)

### 💰 Financial Services
- **Missing SEC Disclosure**: Text mentions "material impact" but doesn't mention "SEC"
- **Prohibited Language**: Using words like "guarantee," "promise," or "assured"

### 🏢 Public Companies  
- **Missing Investor Disclosure**: Mentions "revenue," "profit," or "loss" without investor disclosure language

### 🏥 Healthcare
- **HIPAA Violations**: Mentions "patient," "medical records," or "health information" without HIPAA compliance language

### ⚡ Utilities
- **Missing Safety Info**: Emergency situations without safety guidance or emergency contact info

## ⚠️ Warnings (-15% each)

### Financial Services
- **Missing Investment Disclaimers**: Investment-related content without disclaimers

### Public Companies
- **Missing Forward-Looking Disclaimers**: Uses "expect," "anticipate," "forecast" without disclaimers

### Healthcare
- **Missing Medical Disclaimers**: Medical content without professional disclaimers

### High-Severity Crises
- **Missing Timeline**: Critical/high crisis without specific timeframes
- **Missing Contact Info**: Critical/high crisis without customer support contact

## 📋 Examples by Score Range

### 🟢 100% Score - Perfect Compliance
```
"We are experiencing temporary system maintenance. 
Service will be restored in 1 hour. 
Contact support at help@company.com for assistance."

Context: Technology company, not public, low crisis
Issues: None
```

### 🟡 85% Score - Minor Issues
```
"We are experiencing a critical system outage. 
Our engineering team is working to resolve this issue. 
We will provide regular updates."

Context: Retail company, not public, critical crisis
Issues: Missing contact information (-15%)
```

### 🟠 50% Score - Major Issues
```
"System outage affecting our revenue stream and profit margins for Q4."

Context: Public company, retail industry
Issues: Missing investor disclosure (-50%)
```

### 🚨 0% Score - Critical Violations
```
"We guarantee that trading will resume soon. 
The material impact on portfolios is significant. 
Revenue and profit will be affected."

Context: Financial services, public company, high crisis
Issues: 
- Prohibited guarantee language (-50%)
- Missing SEC disclosure (-50%)
- Missing investor disclosure (-50%)
- Plus multiple warnings (-45%)
```

## 🔍 Why You Might See 0% Compliance

Common scenarios that trigger very low scores:

### 1. Financial Services + Prohibited Language
```
"We guarantee full recovery of all trading losses."
```
**Issues**: Guarantee language + financial promises

### 2. Public Company + Financial Impact
```
"This outage will significantly impact our Q4 earnings and revenue."
```
**Issues**: Material financial information without proper disclosure

### 3. Multiple Critical Issues
```
"We promise patients that their medical records are secure. 
This material impact guarantees revenue loss."
```
**Issues**: Healthcare violations + financial violations + prohibited language

## ✅ How to Achieve High Compliance Scores

### 1. Avoid Prohibited Language
- ❌ Don't use: "guarantee," "promise," "assured"
- ✅ Use instead: "expect," "anticipate," "working toward"

### 2. Include Required Disclaimers
- **Financial**: Mention SEC compliance for material impacts
- **Public Company**: Include investor disclosure language  
- **Healthcare**: Reference HIPAA compliance
- **Utilities**: Include safety information

### 3. Provide Complete Information
- **Timelines**: Specific timeframes for resolution
- **Contact Info**: Customer support details
- **Updates**: When next communication will be sent

### 4. Context-Appropriate Language
- **Executive**: Business-focused language
- **Technical**: Technical accuracy
- **Public**: Customer-friendly tone
- **Internal**: Clear employee guidance

## 🛠 How to Improve Low Scores

### If you get 0-24% (Critical):
1. **Remove prohibited language** (guarantee, promise)
2. **Add required disclaimers** for your industry
3. **Include proper disclosure** for material information
4. **Have legal team review** before publishing

### If you get 25-49% (Poor):
1. **Address critical issues** first
2. **Add missing disclaimers**
3. **Include timeline and contact information**

### If you get 50-74% (Fair):
1. **Add missing information** (timelines, contacts)
2. **Include industry disclaimers**
3. **Review for completeness**

### If you get 75-89% (Good):
1. **Minor tweaks** to language
2. **Add contact information** if missing
3. **Consider additional disclaimers**

## 🎯 Industry-Specific Guidelines

### Financial Services
- Always mention SEC compliance for material impacts
- Avoid guarantee language
- Include forward-looking statement disclaimers
- Consider 8-K filing requirements

### Public Companies
- Include investor disclosure for financial impacts
- Use forward-looking statement disclaimers
- Consider materiality thresholds
- Include appropriate contacts

### Healthcare
- Reference HIPAA compliance
- Avoid patient-specific information
- Include medical disclaimers
- Provide patient advocate contacts

### Utilities
- Include safety information for emergencies
- Provide emergency contacts
- Include estimated resolution times
- Reference safety measures

## 💡 Pro Tips for High Compliance

1. **Fill out context accurately** - Industry and public company status affect scoring
2. **Use conditional language** - "We expect" instead of "We guarantee"
3. **Include timelines** - Specific timeframes boost scores
4. **Add contact information** - Always helpful for crisis communications
5. **Review industry requirements** - Each industry has specific needs
6. **Test different phrasings** - Small changes can improve scores significantly

## 🔧 Technical Notes

- The compliance check runs automatically when you use AI Analysis
- Scoring is real-time and updates as you modify text
- Context fields (industry, public company status) significantly affect scoring
- The system learns from regulatory requirements and best practices
- Scores are calculated server-side using advanced NLP analysis

---

**Remember**: The compliance check is a tool to help identify potential issues, but it doesn't replace professional legal review for high-risk communications. Always consult with your legal team for critical or complex situations.
