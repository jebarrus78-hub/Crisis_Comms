# Multi-Stakeholder Communication Feature Guide

## Overview
The Multi-Stakeholder feature generates customized crisis communications for different audience types, ensuring that each stakeholder group receives information formatted appropriately for their needs while maintaining consistent core information.

## How It Works

### 1. Input Phase
Fill out the standard crisis communication form with these fields:
- **Executive Summary Title**: The headline/title of your crisis
- **Current Status**: What's happening right now
- **Current Impact**: How this affects the business/customers
- **Actions Underway**: What you're doing to fix it
- **Next Steps**: What will happen next
- **CXC Status** (optional): Customer support team status
- **Next Update** (optional): When the next update will be provided

### 2. Generation Phase
The system processes your input and creates four distinct communication formats:

#### 🏢 Executive Communication
**Purpose**: For leadership and decision-makers
**Characteristics**:
- High-level business overview
- Structured as "Executive Briefing"
- Focuses on business impact and strategic response
- Concise and action-oriented

**Example Output**:
```
EXECUTIVE BRIEFING: System Outage - Customer Database
=====================================================

SITUATION OVERVIEW
------------------
• Status: Our primary customer database is experiencing intermittent connectivity issues
• Business Impact: Approximately 15% of customers may experience delays accessing their accounts

RESPONSE ACTIONS
----------------
• Current Actions: Engineering team has identified the root cause and is implementing a fix
• Next Steps: Full system restore expected within 2 hours, monitoring continues
```

#### 🔧 Technical Communication
**Purpose**: For technical teams and IT staff
**Characteristics**:
- Detailed technical language
- Structured as "Technical Incident Report"
- Focuses on system status and remediation
- Includes technical coordination details

**Example Output**:
```
TECHNICAL INCIDENT REPORT: System Outage - Customer Database
============================================================

INCIDENT DETAILS
----------------
• System Status: Our primary customer database is experiencing intermittent connectivity issues
• Technical Impact: Approximately 15% of customers may experience delays accessing their accounts

REMEDIATION EFFORTS
-------------------
• Current Remediation: Engineering team has identified the root cause and is implementing a fix
• Technical Next Steps: Full system restore expected within 2 hours, monitoring continues
```

#### 👥 Public Communication
**Purpose**: For customers and external stakeholders
**Characteristics**:
- Customer-friendly language
- Structured as "Service Update"
- Reassuring and empathetic tone
- Clear explanation of customer impact

**Example Output**:
```
SERVICE UPDATE: System Outage - Customer Database
=================================================

Dear Valued Customers,

We want to inform you that our primary customer database is experiencing intermittent connectivity issues. This may result in approximately 15% of customers may experience delays accessing their accounts.

WHAT WE'RE DOING
----------------
• Engineering team has identified the root cause and is implementing a fix
• Full system restore expected within 2 hours, monitoring continues

Thank you for your patience and understanding.
— The Customer Care Team
```

#### 🏢 Internal Communication
**Purpose**: For employees and internal teams
**Characteristics**:
- Structured as formal memo
- Includes employee guidance
- Detailed but accessible language
- Clear action items for staff

**Example Output**:
```
INTERNAL MEMO: System Outage - Customer Database
================================================

TO: All Staff
FROM: Crisis Response Team
DATE: 2025-07-11 14:03

INCIDENT SUMMARY
----------------
• Current Situation: Our primary customer database is experiencing intermittent connectivity issues
• Impact Assessment: Approximately 15% of customers may experience delays accessing their accounts

EMPLOYEE GUIDANCE
-----------------
• Continue normal operations unless otherwise instructed
• Direct customer inquiries to support team
• Do not share incident details on social media
```

### 3. Usage in the Web Interface

#### Step-by-Step Process:
1. **Fill the Form**: Complete the crisis communication form in the "Standard" tab
2. **Navigate**: Go to the "Multi-Stakeholder" tab
3. **Generate**: Click "Generate Multi-Stakeholder Communications"
4. **Review**: View each stakeholder-specific communication
5. **Copy**: Use the copy button next to each communication to copy it to your clipboard
6. **Use**: Paste the appropriate communication for each audience

#### Interface Features:
- **Generate Button**: Triggers the multi-stakeholder generation
- **Loading State**: Shows progress while generating
- **Individual Cards**: Each stakeholder type gets its own formatted display
- **Copy Functionality**: One-click copying of each communication
- **Responsive Design**: Works on desktop and mobile devices

## Key Benefits

### 🎯 Audience-Appropriate Messaging
- **Executive**: Strategic, business-focused language
- **Technical**: Technical detail and remediation focus
- **Public**: Customer-friendly, reassuring tone
- **Internal**: Clear guidance and action items

### ⚡ Time-Saving
- Generate 4 communications from 1 input
- No need to manually rewrite for different audiences
- Consistent information across all outputs

### 📋 Professional Formatting
- Each output is properly structured for its audience
- Consistent formatting standards
- Ready to copy and use immediately

### 🔄 Consistency
- Core information remains the same across all outputs
- Prevents contradictory messages
- Maintains brand voice while adapting to audience

## Best Practices

### Input Quality
- Be specific and clear in your form inputs
- Use professional language in the original form
- Include all relevant information in the initial input

### Audience Selection
- Use **Executive** for board members, C-suite, senior leadership
- Use **Technical** for IT teams, developers, system administrators
- Use **Public** for customers, press releases, public statements
- Use **Internal** for all staff, department heads, general employees

### Review Process
- Always review each generated communication before use
- Customize further if needed for specific organizational requirements
- Ensure the tone matches your organization's communication style

## Technical Implementation

### Backend Processing
- Each stakeholder type uses a different formatting template
- Core information is preserved while presentation is adapted
- Automated formatting ensures consistency

### API Endpoint
- **URL**: `/generate-multi-stakeholder`
- **Method**: POST
- **Input**: Crisis data and stakeholder types
- **Output**: Individual communications for each stakeholder type

### Frontend Integration
- React-based interface with Material UI components
- Real-time generation and display
- Clipboard integration for easy copying
- Responsive design for all devices

## Troubleshooting

### Common Issues
1. **"Nothing happens when I click Generate"**
   - Ensure you've filled out the required fields in the Standard tab first
   - Check that the backend server is running

2. **"All outputs look the same"**
   - This was an issue in earlier versions - should be fixed now
   - Each stakeholder type should have distinct formatting

3. **"Copy button doesn't work"**
   - Make sure your browser supports clipboard API
   - Some browsers require HTTPS for clipboard access

### Error Messages
- **"Failed to generate multi-stakeholder communications"**: Backend connection issue
- **"Please fill out required fields"**: Missing required form data

## Advanced Usage

### Customization
You can modify the backend templates to match your organization's specific communication standards by editing the stakeholder generation logic in `ai_web_interface.py`.

### Integration
The multi-stakeholder feature can be integrated into existing crisis management workflows and automated alert systems.

### API Usage
Direct API calls can be made for programmatic access to the multi-stakeholder generation functionality.

---

*For technical support or feature requests, contact the development team or check the project documentation.*
