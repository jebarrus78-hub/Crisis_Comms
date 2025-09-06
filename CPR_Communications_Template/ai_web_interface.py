#!/usr/bin/env python3
"""
Advanced AI Crisis Communications Web Interface
Flask API with full ML/NLP capabilities
"""

from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import json
from datetime import datetime
import traceback
from advanced_python_concept import AdvancedCrisisCommAI

app = Flask(__name__)
CORS(app)

# Initialize AI system
print("🤖 Initializing Advanced AI Crisis Communications System...")
ai_system = AdvancedCrisisCommAI()
print("✅ AI System Ready!")

# HTML Template for the web interface
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Advanced AI Crisis Communications</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(45deg, #2c3e50, #3498db);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header p {
            font-size: 1.2em;
            opacity: 0.9;
        }
        
        .main-content {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            padding: 30px;
        }
        
        .input-section {
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
        }
        
        .output-section {
            background: #e8f5e8;
            padding: 25px;
            border-radius: 15px;
        }
        
        .form-group {
            margin-bottom: 20px;
        }
        
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
            color: #2c3e50;
        }
        
        textarea, select, input {
            width: 100%;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 8px;
            font-size: 14px;
            transition: border-color 0.3s;
        }
        
        textarea {
            height: 120px;
            resize: vertical;
        }
        
        textarea:focus, select:focus, input:focus {
            outline: none;
            border-color: #3498db;
        }
        
        .btn {
            background: linear-gradient(45deg, #e74c3c, #f39c12);
            color: white;
            padding: 15px 30px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: transform 0.2s;
            width: 100%;
        }
        
        .btn:hover {
            transform: translateY(-2px);
        }
        
        .btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }
        
        .analysis-result {
            background: white;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 20px;
            border-left: 4px solid #3498db;
        }
        
        .analysis-result h3 {
            color: #2c3e50;
            margin-bottom: 15px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .metric {
            background: #f1f2f6;
            padding: 10px;
            border-radius: 6px;
            margin: 8px 0;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .metric-value {
            font-weight: bold;
            color: #2c3e50;
        }
        
        .improvement-item {
            background: #fff3cd;
            border: 1px solid #ffc107;
            border-radius: 8px;
            padding: 15px;
            margin: 10px 0;
        }
        
        .improvement-type {
            font-weight: bold;
            color: #856404;
            margin-bottom: 8px;
        }
        
        .version-tab {
            background: #e9ecef;
            border: none;
            padding: 10px 15px;
            border-radius: 6px 6px 0 0;
            margin-right: 5px;
            cursor: pointer;
            transition: background-color 0.3s;
        }
        
        .version-tab.active {
            background: #007bff;
            color: white;
        }
        
        .version-content {
            background: white;
            border: 1px solid #dee2e6;
            border-radius: 0 6px 6px 6px;
            padding: 15px;
            margin-top: -1px;
        }
        
        .loading {
            text-align: center;
            padding: 40px;
            color: #666;
        }
        
        .loading::after {
            content: "";
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid #f3f3f3;
            border-top: 3px solid #3498db;
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin-left: 10px;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .badge {
            display: inline-block;
            padding: 4px 8px;
            border-radius: 4px;
            font-size: 12px;
            font-weight: bold;
            text-transform: uppercase;
        }
        
        .badge-success { background: #d4edda; color: #155724; }
        .badge-warning { background: #fff3cd; color: #856404; }
        .badge-danger { background: #f8d7da; color: #721c24; }
        
        @media (max-width: 768px) {
            .main-content {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🤖 Advanced AI Crisis Communications</h1>
            <p>Enterprise-grade ML/NLP analysis powered by Python AI</p>
        </div>
        
        <div class="main-content">
            <div class="input-section">
                <h2>📝 Crisis Communication Input</h2>
                
                <div class="form-group">
                    <label for="crisis-text">Crisis Communication Text:</label>
                    <textarea id="crisis-text" placeholder="Enter your crisis communication text here...">We are currently experiencing some issues with our main system that is causing problems for customers who are trying to access their accounts. Our team is working very hard to fix this as soon as possible and we will let everyone know when everything is back to normal.</textarea>
                </div>
                
                <div class="form-group">
                    <label for="industry">Industry:</label>
                    <select id="industry">
                        <option value="financial">Financial Services</option>
                        <option value="healthcare">Healthcare</option>
                        <option value="retail">Retail/E-commerce</option>
                        <option value="technology">Technology</option>
                        <option value="utilities">Utilities</option>
                        <option value="other">Other</option>
                    </select>
                </div>
                
                <div class="form-group">
                    <label for="crisis-level">Crisis Level:</label>
                    <select id="crisis-level">
                        <option value="low">Low</option>
                        <option value="medium">Medium</option>
                        <option value="high">High</option>
                        <option value="critical">Critical</option>
                    </select>
                </div>
                
                <div class="form-group">
                    <label for="public-company">Public Company:</label>
                    <select id="public-company">
                        <option value="true">Yes</option>
                        <option value="false">No</option>
                    </select>
                </div>
                
                <div class="form-group">
                    <label for="affected-systems">Affected Systems (comma-separated):</label>
                    <input type="text" id="affected-systems" placeholder="e.g., customer portal, mobile app, payment system">
                </div>
                
                <button class="btn" onclick="analyzeText()">🚀 Analyze with AI</button>
            </div>
            
            <div class="output-section">
                <h2>🧠 AI Analysis Results</h2>
                <div id="results">
                    <div class="loading">Click "Analyze with AI" to see the advanced analysis...</div>
                </div>
            </div>
        </div>
    </div>

    <script>
        async function analyzeText() {
            const text = document.getElementById('crisis-text').value;
            const industry = document.getElementById('industry').value;
            const crisisLevel = document.getElementById('crisis-level').value;
            const publicCompany = document.getElementById('public-company').value === 'true';
            const affectedSystems = document.getElementById('affected-systems').value.split(',').map(s => s.trim()).filter(s => s);
            
            if (!text.trim()) {
                alert('Please enter some crisis communication text to analyze.');
                return;
            }
            
            const resultsDiv = document.getElementById('results');
            resultsDiv.innerHTML = '<div class="loading">AI is analyzing your text...</div>';
            
            const context = {
                industry,
                crisis_level: crisisLevel,
                public_company: publicCompany,
                affected_systems: affectedSystems
            };
            
            try {
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ text, context })
                });
                
                const result = await response.json();
                
                if (result.error) {
                    resultsDiv.innerHTML = `<div class="analysis-result"><h3>❌ Error</h3><p>${result.error}</p></div>`;
                    return;
                }
                
                displayResults(result);
            } catch (error) {
                resultsDiv.innerHTML = `<div class="analysis-result"><h3>❌ Error</h3><p>Failed to analyze text: ${error.message}</p></div>`;
            }
        }
        
        function displayResults(analysis) {
            const resultsDiv = document.getElementById('results');
            
            let html = '';
            
            // Crisis Classification
            const crisis = analysis.crisis_type;
            html += `
                <div class="analysis-result">
                    <h3>🔍 Crisis Classification</h3>
                    <div class="metric">
                        <span>Type:</span>
                        <span class="metric-value">${crisis.type}</span>
                    </div>
                    <div class="metric">
                        <span>Confidence:</span>
                        <span class="metric-value">${(crisis.confidence * 100).toFixed(1)}%</span>
                    </div>
                </div>
            `;
            
            // Sentiment Analysis
            const sentiment = analysis.sentiment;
            const sentimentBadge = sentiment.appropriate_for_crisis ? 'badge-success' : 'badge-warning';
            html += `
                <div class="analysis-result">
                    <h3>😊 Sentiment Analysis</h3>
                    <div class="metric">
                        <span>Sentiment:</span>
                        <span class="metric-value">${sentiment.sentiment}</span>
                    </div>
                    <div class="metric">
                        <span>Crisis Appropriate:</span>
                        <span class="badge ${sentimentBadge}">${sentiment.appropriate_for_crisis ? 'Yes' : 'No'}</span>
                    </div>
                    <p><strong>Recommendation:</strong> ${sentiment.recommendation}</p>
                </div>
            `;
            
            // Readability
            const readability = analysis.readability;
            const readabilityBadge = readability.appropriate_for_public ? 'badge-success' : 'badge-warning';
            html += `
                <div class="analysis-result">
                    <h3>📚 Readability Analysis</h3>
                    <div class="metric">
                        <span>Reading Level:</span>
                        <span class="metric-value">${readability.reading_level}</span>
                    </div>
                    <div class="metric">
                        <span>Flesch Score:</span>
                        <span class="metric-value">${readability.flesch_score.toFixed(1)}</span>
                    </div>
                    <div class="metric">
                        <span>Public Appropriate:</span>
                        <span class="badge ${readabilityBadge}">${readability.appropriate_for_public ? 'Yes' : 'No'}</span>
                    </div>
                </div>
            `;
            
            // Compliance
            const compliance = analysis.compliance_check;
            const complianceBadge = compliance.compliant ? 'badge-success' : 'badge-danger';
            html += `
                <div class="analysis-result">
                    <h3>⚖️ Compliance Check</h3>
                    <div class="metric">
                        <span>Compliant:</span>
                        <span class="badge ${complianceBadge}">${compliance.compliant ? 'Yes' : 'No'}</span>
                    </div>
            `;
            if (compliance.issues.length > 0) {
                html += '<h4>Issues:</h4><ul>';
                compliance.issues.forEach(issue => {
                    html += `<li>${issue}</li>`;
                });
                html += '</ul>';
            }
            if (compliance.recommendations.length > 0) {
                html += '<h4>Recommendations:</h4><ul>';
                compliance.recommendations.forEach(rec => {
                    html += `<li>${rec}</li>`;
                });
                html += '</ul>';
            }
            html += '</div>';
            
            // Improvements
            if (analysis.improvements.length > 0) {
                html += `
                    <div class="analysis-result">
                        <h3>🔧 AI-Suggested Improvements</h3>
                `;
                analysis.improvements.forEach(imp => {
                    html += `
                        <div class="improvement-item">
                            <div class="improvement-type">${imp.type.toUpperCase()} (${(imp.confidence * 100).toFixed(0)}% confidence)</div>
                            <p><strong>Reasoning:</strong> ${imp.reasoning}</p>
                            <p><strong>Improved:</strong> "${imp.improved.substring(0, 200)}..."</p>
                        </div>
                    `;
                });
                html += '</div>';
            }
            
            // Alternative Versions
            html += `
                <div class="analysis-result">
                    <h3>👥 Stakeholder-Specific Versions</h3>
                    <div class="version-tabs">
            `;
            
            const versions = analysis.alternative_versions;
            const versionKeys = Object.keys(versions);
            
            versionKeys.forEach((key, index) => {
                html += `<button class="version-tab ${index === 0 ? 'active' : ''}" onclick="showVersion('${key}')">${key.charAt(0).toUpperCase() + key.slice(1)}</button>`;
            });
            
            html += '</div>';
            
            versionKeys.forEach((key, index) => {
                html += `
                    <div id="version-${key}" class="version-content" style="display: ${index === 0 ? 'block' : 'none'}">
                        <p>${versions[key]}</p>
                    </div>
                `;
            });
            
            html += '</div>';
            
            resultsDiv.innerHTML = html;
        }
        
        function showVersion(versionKey) {
            // Hide all version contents
            document.querySelectorAll('.version-content').forEach(el => {
                el.style.display = 'none';
            });
            
            // Remove active class from all tabs
            document.querySelectorAll('.version-tab').forEach(el => {
                el.classList.remove('active');
            });
            
            // Show selected version
            document.getElementById(`version-${versionKey}`).style.display = 'block';
            
            // Add active class to clicked tab
            event.target.classList.add('active');
        }
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    """Serve the main web interface"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/analyze', methods=['POST'])
def analyze_text():
    """Analyze crisis communication text using AI"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        context = data.get('context', {})
        
        if not text.strip():
            return jsonify({'error': 'No text provided for analysis'}), 400
        
        # Perform AI analysis
        analysis = ai_system.analyze_crisis_communication(text, context)
        
        # Convert numpy types to Python types for JSON serialization
        def convert_numpy_types(obj):
            if hasattr(obj, 'item'):
                return obj.item()
            elif isinstance(obj, dict):
                return {key: convert_numpy_types(value) for key, value in obj.items()}
            elif isinstance(obj, list):
                return [convert_numpy_types(item) for item in obj]
            return obj
        
        analysis = convert_numpy_types(analysis)
        
        return jsonify(analysis)
        
    except Exception as e:
        print(f"Error in analysis: {e}")
        print(traceback.format_exc())
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@app.route('/feedback', methods=['POST'])
def record_feedback():
    """Record user feedback for AI improvement"""
    try:
        data = request.get_json()
        original = data.get('original', '')
        suggestion = data.get('suggestion', '')
        action = data.get('action', '')
        
        ai_system.learn_from_feedback(original, suggestion, action)
        
        return jsonify({'success': True, 'message': 'Feedback recorded'})
        
    except Exception as e:
        return jsonify({'error': f'Failed to record feedback: {str(e)}'}), 500

@app.route('/generate-multi-stakeholder', methods=['POST'])
def generate_multi_stakeholder():
    """Generate communications for multiple stakeholder types"""
    try:
        data = request.get_json()
        crisis_data = data.get('crisis_data', {})
        stakeholder_types = data.get('stakeholder_types', ['executive', 'technical', 'public', 'internal'])
        
        # Create formatted text from crisis data
        formatted_text = f"""
{crisis_data.get('executiveSummaryTitle', '')}

Current Status: {crisis_data.get('currentStatus', '')}
Current Impact: {crisis_data.get('currentImpact', '')}
Actions Underway: {crisis_data.get('actionsUnderway', '')}
Next Steps: {crisis_data.get('nextSteps', '')}
Next Update: {crisis_data.get('nextUpdate', '')}
""".strip()
        
        # Generate stakeholder-specific communications
        stakeholder_communications = {}
        
        # Helper function to format in bullet point style with underlines
        def format_bullet_point_output(title, crisis_data, stakeholder_type='standard'):
            # Start with Executive Summary title and underline
            output = f"Executive Summary: {title}\n"
            output += '=' * len(f"Executive Summary: {title}") + '\n\n'
            
            # Add bullet points for main content with spacing
            if crisis_data.get('currentStatus'):
                output += f"• {crisis_data.get('currentStatus')}\n\n"
            if crisis_data.get('currentImpact'):
                output += f"• {crisis_data.get('currentImpact')}\n\n"
            if crisis_data.get('actionsUnderway'):
                output += f"• {crisis_data.get('actionsUnderway')}\n\n"
            if crisis_data.get('nextSteps'):
                output += f"• {crisis_data.get('nextSteps')}\n\n"
            
            # Add CXC Status if provided
            if crisis_data.get('cxcStatus'):
                output += "CXC Status\n"
                output += "==========\n"
                output += f"• {crisis_data.get('cxcStatus')}\n\n"
            
            # Add Next Update if provided
            if crisis_data.get('nextUpdate'):
                output += "Next Update\n"
                output += "===========\n"
                output += f"• {crisis_data.get('nextUpdate')}"
            
            return output
        
        for stakeholder_type in stakeholder_types:
            if stakeholder_type == 'executive':
                # Executive summary - high-level, business focused
                output = f"EXECUTIVE BRIEFING: {crisis_data.get('executiveSummaryTitle', 'Crisis Update')}\n"
                output += '=' * len(f"EXECUTIVE BRIEFING: {crisis_data.get('executiveSummaryTitle', 'Crisis Update')}") + '\n\n'
                
                output += "SITUATION OVERVIEW\n"
                output += "------------------\n"
                if crisis_data.get('currentStatus'):
                    output += f"• Status: {crisis_data.get('currentStatus')}\n"
                if crisis_data.get('currentImpact'):
                    output += f"• Business Impact: {crisis_data.get('currentImpact')}\n\n"
                
                output += "RESPONSE ACTIONS\n"
                output += "----------------\n"
                if crisis_data.get('actionsUnderway'):
                    output += f"• Current Actions: {crisis_data.get('actionsUnderway')}\n"
                if crisis_data.get('nextSteps'):
                    output += f"• Next Steps: {crisis_data.get('nextSteps')}\n\n"
                
                if crisis_data.get('nextUpdate'):
                    output += "COMMUNICATION SCHEDULE\n"
                    output += "----------------------\n"
                    output += f"• Next Update: {crisis_data.get('nextUpdate')}"
                
                stakeholder_communications[stakeholder_type] = output
                
            elif stakeholder_type == 'technical':
                # Technical details - detailed, technical language
                output = f"TECHNICAL INCIDENT REPORT: {crisis_data.get('executiveSummaryTitle', 'System Issue')}\n"
                output += '=' * len(f"TECHNICAL INCIDENT REPORT: {crisis_data.get('executiveSummaryTitle', 'System Issue')}") + '\n\n'
                
                output += "INCIDENT DETAILS\n"
                output += "----------------\n"
                if crisis_data.get('currentStatus'):
                    output += f"• System Status: {crisis_data.get('currentStatus')}\n"
                if crisis_data.get('currentImpact'):
                    output += f"• Technical Impact: {crisis_data.get('currentImpact')}\n\n"
                
                output += "REMEDIATION EFFORTS\n"
                output += "-------------------\n"
                if crisis_data.get('actionsUnderway'):
                    output += f"• Current Remediation: {crisis_data.get('actionsUnderway')}\n"
                if crisis_data.get('nextSteps'):
                    output += f"• Technical Next Steps: {crisis_data.get('nextSteps')}\n\n"
                
                if crisis_data.get('cxcStatus'):
                    output += "SUPPORT COORDINATION\n"
                    output += "--------------------\n"
                    output += f"• Support Status: {crisis_data.get('cxcStatus')}\n\n"
                
                if crisis_data.get('nextUpdate'):
                    output += "UPDATE SCHEDULE\n"
                    output += "---------------\n"
                    output += f"• Next Technical Update: {crisis_data.get('nextUpdate')}"
                
                stakeholder_communications[stakeholder_type] = output
                
            elif stakeholder_type == 'public':
                # Public statement - customer-friendly, reassuring
                output = f"SERVICE UPDATE: {crisis_data.get('executiveSummaryTitle', 'Service Notice')}\n"
                output += '=' * len(f"SERVICE UPDATE: {crisis_data.get('executiveSummaryTitle', 'Service Notice')}") + '\n\n'
                
                output += "Dear Valued Customers,\n\n"
                
                if crisis_data.get('currentStatus'):
                    output += f"We want to inform you that {crisis_data.get('currentStatus').lower()}. "
                if crisis_data.get('currentImpact'):
                    output += f"This may result in {crisis_data.get('currentImpact').lower()}.\n\n"
                
                output += "WHAT WE'RE DOING\n"
                output += "----------------\n"
                if crisis_data.get('actionsUnderway'):
                    output += f"• {crisis_data.get('actionsUnderway')}\n"
                if crisis_data.get('nextSteps'):
                    output += f"• {crisis_data.get('nextSteps')}\n\n"
                
                if crisis_data.get('cxcStatus'):
                    output += "CUSTOMER SUPPORT\n"
                    output += "----------------\n"
                    output += f"• {crisis_data.get('cxcStatus')}\n\n"
                
                if crisis_data.get('nextUpdate'):
                    output += f"We will provide our next update at {crisis_data.get('nextUpdate')}.\n\n"
                
                output += "Thank you for your patience and understanding.\n"
                output += "— The Customer Care Team"
                
                stakeholder_communications[stakeholder_type] = output
                
            elif stakeholder_type == 'internal':
                # Internal memo - detailed, action-oriented
                output = f"INTERNAL MEMO: {crisis_data.get('executiveSummaryTitle', 'Incident Response')}\n"
                output += '=' * len(f"INTERNAL MEMO: {crisis_data.get('executiveSummaryTitle', 'Incident Response')}") + '\n\n'
                
                output += "TO: All Staff\n"
                output += f"FROM: Crisis Response Team\n"
                output += f"DATE: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
                
                output += "INCIDENT SUMMARY\n"
                output += "----------------\n"
                if crisis_data.get('currentStatus'):
                    output += f"• Current Situation: {crisis_data.get('currentStatus')}\n"
                if crisis_data.get('currentImpact'):
                    output += f"• Impact Assessment: {crisis_data.get('currentImpact')}\n\n"
                
                output += "RESPONSE ACTIONS\n"
                output += "----------------\n"
                if crisis_data.get('actionsUnderway'):
                    output += f"• Actions in Progress: {crisis_data.get('actionsUnderway')}\n"
                if crisis_data.get('nextSteps'):
                    output += f"• Planned Next Steps: {crisis_data.get('nextSteps')}\n\n"
                
                if crisis_data.get('cxcStatus'):
                    output += "CUSTOMER SUPPORT STATUS\n"
                    output += "-----------------------\n"
                    output += f"• {crisis_data.get('cxcStatus')}\n\n"
                
                output += "EMPLOYEE GUIDANCE\n"
                output += "-----------------\n"
                output += "• Continue normal operations unless otherwise instructed\n"
                output += "• Direct customer inquiries to support team\n"
                output += "• Do not share incident details on social media\n\n"
                
                if crisis_data.get('nextUpdate'):
                    output += f"Next internal update: {crisis_data.get('nextUpdate')}\n\n"
                
                output += "For questions, contact the Crisis Response Team."
                
                stakeholder_communications[stakeholder_type] = output
        
        # Create formatted output combining all stakeholder communications
        formatted_output = ""
        for stakeholder_type, communication in stakeholder_communications.items():
            formatted_output += f"\n{'='*60}\n"
            formatted_output += f"{stakeholder_type.upper()} COMMUNICATION\n"
            formatted_output += f"{'='*60}\n\n"
            formatted_output += communication + "\n\n"
        
        return jsonify({
            'success': True,
            'stakeholder_communications': stakeholder_communications,
            'formatted_output': formatted_output,
            'generation_timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        print(f"Error in multi-stakeholder generation: {e}")
        return jsonify({'error': f'Multi-stakeholder generation failed: {str(e)}'}), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'ai_system': 'ready'
    })

if __name__ == '__main__':
    print("\n🌐 Starting Advanced AI Crisis Communications Web Server...")
    print("📍 Open your browser to: http://localhost:5001")
    print("🔥 This showcases capabilities impossible in browser JavaScript!")
    print("👀 Features: ML classification, neural sentiment analysis, readability scoring, compliance checking")
    print("\n💡 Press Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5001)
