# Multi-Stakeholder Feature - Complete Explanation & Usage Guide

## 🎯 What is Multi-Stakeholder Communication?

The Multi-Stakeholder feature automatically generates **4 different versions** of your crisis communication, each tailored for a specific audience:

1. **Executive** - For leadership and decision-makers
2. **Technical** - For IT teams and technical staff  
3. **Public** - For customers and external stakeholders
4. **Internal** - For employees and internal teams

## 🔧 How It Works

### Step 1: Fill Out the Standard Form
First, complete the crisis communication form in the "Standard" tab with these fields:

- **Executive Summary Title**: The main headline (e.g., "Payment System Maintenance")
- **Current Status**: What's happening (e.g., "Scheduled maintenance on payment processing systems")
- **Current Impact**: How it affects people (e.g., "Credit card payments temporarily unavailable")
- **Actions Underway**: What you're doing (e.g., "Maintenance team is updating security protocols")
- **Next Steps**: What happens next (e.g., "System will be restored by 6:00 PM today")
- **CXC Status** (optional): Customer support info
- **Next Update** (optional): When the next update will be

### Step 2: Generate Multi-Stakeholder Communications
1. Go to the **"Multi-Stakeholder"** tab
2. Click **"Generate Multi-Stakeholder Communications"**
3. Wait for the system to process (usually 2-3 seconds)
4. View the 4 different communications that are generated

### Step 3: Copy and Use
Each communication has its own **copy button** - click it to copy that specific version to your clipboard, then paste it wherever you need to send it.

## 📋 What Each Output Looks Like

### 🏢 Executive Communication
**Purpose**: For C-suite, board members, senior leadership
**Format**: Professional briefing style
**Example**:
```
EXECUTIVE BRIEFING: Payment System Maintenance
==============================================

SITUATION OVERVIEW
------------------
• Status: Scheduled maintenance on payment processing systems
• Business Impact: Credit card payments temporarily unavailable

RESPONSE ACTIONS
----------------
• Current Actions: Maintenance team is updating security protocols
• Next Steps: System will be restored by 6:00 PM today
```

### 🔧 Technical Communication
**Purpose**: For IT teams, developers, system administrators
**Format**: Technical incident report
**Example**:
```
TECHNICAL INCIDENT REPORT: Payment System Maintenance
====================================================

INCIDENT DETAILS
----------------
• System Status: Scheduled maintenance on payment processing systems
• Technical Impact: Credit card payments temporarily unavailable

REMEDIATION EFFORTS
-------------------
• Current Remediation: Maintenance team is updating security protocols
• Technical Next Steps: System will be restored by 6:00 PM today
```

### 👥 Public Communication
**Purpose**: For customers, press releases, social media
**Format**: Customer-friendly service update
**Example**:
```
SERVICE UPDATE: Payment System Maintenance
==========================================

Dear Valued Customers,

We want to inform you that scheduled maintenance on payment processing systems. 
This may result in credit card payments temporarily unavailable.

WHAT WE'RE DOING
----------------
• Maintenance team is updating security protocols
• System will be restored by 6:00 PM today

Thank you for your patience and understanding.
— The Customer Care Team
```

### 🏢 Internal Communication
**Purpose**: For all employees, department heads
**Format**: Internal memo with staff guidance
**Example**:
```
INTERNAL MEMO: Payment System Maintenance
========================================

TO: All Staff
FROM: Crisis Response Team
DATE: 2025-07-11 14:03

INCIDENT SUMMARY
----------------
• Current Situation: Scheduled maintenance on payment processing systems
• Impact Assessment: Credit card payments temporarily unavailable

EMPLOYEE GUIDANCE
-----------------
• Continue normal operations unless otherwise instructed
• Direct customer inquiries to support team
• Do not share incident details on social media
```

## ✨ Key Benefits

### 🎯 **Audience-Appropriate Language**
- **Executive**: Business-focused, strategic language
- **Technical**: Technical details and system information
- **Public**: Customer-friendly, reassuring tone
- **Internal**: Clear guidance and action items for staff

### ⚡ **Time-Saving**
- Write once, get 4 different versions automatically
- No need to manually rewrite for different audiences
- Saves hours of communication preparation time

### 📋 **Consistent Information**
- All versions contain the same core facts
- Prevents contradictory messages across channels
- Maintains accuracy while adapting presentation

### 🏆 **Professional Quality**
- Each output is properly formatted for its audience
- Ready to copy and use immediately
- Follows communication best practices

## 🚀 How to Access & Use

### Option 1: Web Interface (Recommended)
1. **Open**: http://localhost:5173 in your browser
2. **Fill Form**: Complete the crisis communication form in "Standard" tab
3. **Generate**: Go to "Multi-Stakeholder" tab and click the generate button
4. **Copy**: Use the copy buttons to get each version
5. **Send**: Paste the appropriate version for each audience

### Option 2: Direct API (For Developers)
```bash
curl -X POST http://localhost:5001/generate-multi-stakeholder \
  -H "Content-Type: application/json" \
  -d '{
    "crisis_data": {
      "executiveSummaryTitle": "Your Crisis Title",
      "currentStatus": "What is happening",
      "currentImpact": "How it affects people",
      "actionsUnderway": "What you are doing",
      "nextSteps": "What happens next"
    },
    "stakeholder_types": ["executive", "technical", "public", "internal"]
  }'
```

## 🎯 When to Use Each Output

### 📊 **Executive Version** - Send to:
- CEO, CTO, CFO, other C-suite executives
- Board members
- Senior leadership team
- Department heads who need strategic overview

### 🔧 **Technical Version** - Send to:
- IT teams and system administrators
- Developers and engineers
- Technical support staff
- Anyone who needs to understand system details

### 👥 **Public Version** - Send to:
- Customers via email, website, or app notifications
- Social media channels
- Press releases
- Customer support for reference

### 🏢 **Internal Version** - Send to:
- All employees via company-wide email
- Department managers
- Internal communications channels
- HR for staff guidance

## 🔍 Real Example in Action

**Scenario**: Database outage affecting customer accounts

**Your Input**:
- Title: "Customer Database Connectivity Issue"
- Status: "Primary customer database experiencing intermittent connectivity"
- Impact: "15% of customers may have trouble accessing accounts"
- Actions: "Engineering team implementing fix"
- Next Steps: "Full restore expected in 2 hours"

**Generated Outputs**:
- **Executive**: Business-focused briefing for leadership decisions
- **Technical**: Technical details for the engineering team
- **Public**: Reassuring customer notice with empathy
- **Internal**: Employee memo with clear guidance on handling inquiries

## 🛠 Troubleshooting

### "Nothing happens when I click Generate"
- Make sure you filled out the required fields in the Standard tab first
- Check that both servers are running (backend on :5001, frontend on :5173)

### "All outputs look the same"
- This was fixed in recent updates - each should now have distinct formatting
- Try refreshing the page and generating again

### "Copy button doesn't work"
- Your browser might not support clipboard API
- You can manually select and copy the text instead

## 🎉 Success Verification

To verify everything is working:
1. Fill out a complete form in the Standard tab
2. Go to Multi-Stakeholder tab
3. Click Generate - you should see 4 distinct outputs
4. Each should have different headers and formatting
5. Copy buttons should work to copy each version

**Perfect! The Multi-Stakeholder feature is now fully operational and ready for production use.**

---

*For technical support or questions about the Multi-Stakeholder feature, refer to the project documentation or contact the development team.*
