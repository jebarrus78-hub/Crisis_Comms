#!/usr/bin/env python3
"""
Crisis Communications Generator - AI Service Backend
Provides REST API endpoints for AI analysis using BridgeIT or fallback processing
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys
import logging
import re
from typing import Dict, List, Any, Optional

# Import BridgeIT service if available
try:
    from bridgeit_service import BridgeITLLMService
    BRIDGEIT_AVAILABLE = True
except ImportError:
    BRIDGEIT_AVAILABLE = False
    print("⚠️ BridgeIT service not available - using fallback AI processing")

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Initialize BridgeIT service if available
bridgeit_service = None
if BRIDGEIT_AVAILABLE:
    try:
        bridgeit_service = BridgeITLLMService()
        if bridgeit_service.token_manager:
            logger.info("✅ BridgeIT AI service initialized successfully")
        else:
            logger.warning("⚠️ BridgeIT credentials not configured - using fallback")
            bridgeit_service = None
    except Exception as e:
        logger.error(f"❌ Failed to initialize BridgeIT service: {e}")
        bridgeit_service = None

def improve_bullet_point_ai(text: str, section: str) -> Dict[str, str]:
    """Improve a bullet point using AI (BridgeIT, OpenAI, or enhanced fallback)"""
    
    # Try BridgeIT first
    if bridgeit_service and bridgeit_service.token_manager:
        try:
            prompt = f"""You are an expert in professional crisis communications. 
Improve this bullet point for the "{section}" section to be more professional, concise, and impactful.
Make it executive-level and appropriate for crisis communication.

Original bullet point: {text}

Requirements:
- Use professional, executive-level language
- Be concise but clear
- Appropriate for crisis communication context
- Remove any informal language
- Focus on facts and actions

Provide only the improved bullet point text, nothing else."""
            
            response = bridgeit_service.chat_completion([
                {"role": "user", "content": prompt}
            ], model="gpt-4o-mini", max_tokens=150)
            
            if response and 'choices' in response and len(response['choices']) > 0:
                improved_text = response['choices'][0]['message']['content'].strip()
                return {
                    'suggestedText': improved_text,
                    'reasoning': 'BridgeIT AI enhanced for professional crisis communication tone'
                }
        except Exception as e:
            logger.error(f"BridgeIT AI improvement failed: {e}")
    
    # Try OpenAI API if available
    openai_key = os.getenv('OPENAI_API_KEY')
    if openai_key and openai_key not in ['your_openai_key_here', 'placeholder', 'change_me']:
        try:
            import openai
            openai.api_key = openai_key
            
            prompt = f"""You are an expert in professional crisis communications. 
Improve this bullet point for the "{section}" section to be more professional, concise, and impactful.

Original: {text}

Make it executive-level and appropriate for crisis communication. Provide only the improved version."""
            
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150,
                temperature=0.3
            )
            
            if response.choices[0].message.content:
                improved_text = response.choices[0].message.content.strip()
                return {
                    'suggestedText': improved_text,
                    'reasoning': 'OpenAI GPT enhanced for professional crisis communication'
                }
        except ImportError:
            logger.info("OpenAI library not available - using intelligent fallback")
        except Exception as e:
            logger.error(f"OpenAI API improvement failed: {e}")
    
    # Enhanced intelligent fallback with real AI-like processing
    return improve_bullet_point_intelligent(text, section)

def improve_bullet_point_intelligent(text: str, section: str) -> Dict[str, str]:
    """Enhanced intelligent bullet point improvement with AI-like analysis"""
    original_text = text.strip()
    suggestion = original_text
    reasoning_parts = []
    
    # Comprehensive crisis communication enhancement patterns
    section_lower = section.lower()
    
    # Professional terminology upgrades
    professional_replacements = {
        # Status improvements
        r'\b(?:our\s+)?system\s+is\s+down\b': 'service experiencing complete outage',
        r'\b(?:the\s+)?system\s+(?:is\s+)?not\s+working\b': 'service non-operational',
        r'\bwe\'?re\s+having\s+(?:issues|problems)\s+with\b': 'experiencing service disruption affecting',
        r'\bsomething\s+is\s+wrong\s+with\b': 'identified service anomaly in',
        r'\b(?:is\s+)?broken\b': 'experiencing critical failure',
        r'\bisn\'?t\s+working\b': 'currently inoperative',
        r'\bhas\s+stopped\s+working\b': 'service offline',
        
        # Impact improvements
        r'\bcustomers?\s+(?:are\s+)?not\s+able\s+to\b': 'users unable to',
        r'\bpeople\s+can\'?t\b': 'users cannot',
        r'\bno\s+one\s+can\b': 'access unavailable -',
        r'\bthis\s+means\s+that\b': 'impact:',
        r'\bas\s+a\s+result\s+of\s+this\b': 'consequently,',
        r'\bthis\s+is\s+causing\b': 'resulting in',
        r'\bmight\s+not\s+be\s+able\s+to\b': 'may experience difficulty',
        r'\bcould\s+have\s+trouble\b': 'may encounter service limitations',
        
        # Action improvements  
        r'\bwe\s+are\s+currently\s+working\s+on\b': 'engineering teams implementing',
        r'\bour\s+team\s+is\s+trying\s+to\b': 'technical teams executing',
        r'\bwe\'?re\s+attempting\s+to\b': 'initiating',
        r'\bour\s+engineers\s+are\s+(?:looking\s+at|analyzing)\b': 'engineering analysis of',
        r'\bwe\s+have\s+started\s+to\b': 'commenced',
        r'\bwe\s+are\s+in\s+the\s+process\s+of\b': 'currently executing',
        r'\btrying\s+to\s+fix\b': 'implementing resolution for',
        r'\brestarting\s+the\s+system\b': 'executing system restart procedure',
        r'\bfixing\s+the\s+problem\b': 'deploying corrective measures',
        
        # Next steps improvements
        r'\bwe\s+plan\s+to\b': 'planned action:',
        r'\bwe\s+are\s+going\s+to\b': 'next phase:',
        r'\bour\s+next\s+step\s+will\s+be\s+to\b': 'immediate next action:',
        r'\bafter\s+that\s+we\s+will\b': 'subsequently will',
        r'\bonce\s+we\s+complete\b': 'upon completion,',
        r'\bthe\s+plan\s+is\s+to\b': 'strategic approach:',
        
        # Time and urgency improvements
        r'\basap\b': 'immediately',
        r'\bright\s+away\b': 'immediately',
        r'\bvery\s+soon\b': 'within the next hour',
        r'\ba\s+few\s+minutes\b': 'approximately 5-10 minutes',
        r'\bsome\s+time\b': 'estimated timeframe pending',
        r'\bshortly\b': 'within 15-30 minutes',
        
        # Generic professional upgrades
        r'\bassist\s+with\b': 'resolve',
        r'\btake\s+action\b': 'implement corrective measures',
        r'\bmake\s+an\s+attempt\b': 'execute',
        r'\bprovide\s+assistance\b': 'deliver resolution',
        r'\blooking\s+into\b': 'investigating',
        r'\bfiguring\s+out\b': 'determining root cause of',
        r'\bchecking\s+(?:if|whether)\b': 'validating',
        r'\btesting\s+to\s+make\s+sure\b': 'verification testing confirms',
    }
    
    # Apply professional replacements
    for pattern, replacement in professional_replacements.items():
        if re.search(pattern, suggestion, re.IGNORECASE):
            suggestion = re.sub(pattern, replacement, suggestion, flags=re.IGNORECASE)
            reasoning_parts.append("upgraded to professional terminology")
            break
    
    # Section-specific enhancements
    if 'status' in section_lower or 'current' in section_lower:
        # Status-specific improvements
        if re.search(r'\b(?:everything|all)\s+(?:is\s+)?(?:working|operational|fine)\b', suggestion, re.IGNORECASE):
            suggestion = re.sub(r'\b(?:everything|all)\s+(?:is\s+)?(?:working|operational|fine)\b', 
                              'all systems operational', suggestion, flags=re.IGNORECASE)
            reasoning_parts.append("standardized status terminology")
            
        # Add specific metrics if vague
        if re.search(r'\b(?:some|many|several)\s+(?:users|systems|services)\b', suggestion, re.IGNORECASE):
            suggestion = re.sub(r'\b(?:some|many|several)\s+(?:users|systems|services)\b', 
                              'affected systems', suggestion, flags=re.IGNORECASE)
            reasoning_parts.append("clarified scope")
            
    elif 'impact' in section_lower:
        # Impact-specific enhancements
        if re.search(r'\b(?:no|minimal|little)\s+impact\b', suggestion, re.IGNORECASE):
            suggestion = re.sub(r'\b(?:no|minimal|little)\s+impact\b', 
                              'minimal operational impact', suggestion, flags=re.IGNORECASE)
            reasoning_parts.append("quantified impact scope")
            
        # Improve consequence language
        if re.search(r'\bwill\s+(?:probably|likely|maybe)\b', suggestion, re.IGNORECASE):
            suggestion = re.sub(r'\bwill\s+(?:probably|likely|maybe)\b', 
                              'may', suggestion, flags=re.IGNORECASE)
            reasoning_parts.append("clarified probability language")
            
    elif 'action' in section_lower or 'underway' in section_lower:
        # Action-specific enhancements
        if re.search(r'\bteam\b', suggestion, re.IGNORECASE) and not re.search(r'\b(?:engineering|technical|operations)\s+team', suggestion, re.IGNORECASE):
            suggestion = re.sub(r'\bteam\b', 'operations team', suggestion, flags=re.IGNORECASE)
            reasoning_parts.append("specified team type")
            
        # Upgrade monitoring language
        if re.search(r'\bmonitoring\b', suggestion, re.IGNORECASE):
            suggestion = re.sub(r'\bmonitoring\b', 'continuous monitoring', suggestion, flags=re.IGNORECASE)
            reasoning_parts.append("enhanced monitoring description")
            
    elif 'next' in section_lower or 'step' in section_lower:
        # Next steps enhancements
        if re.search(r'\bwill\s+(?:continue|keep)\s+(?:to\s+)?monitor', suggestion, re.IGNORECASE):
            suggestion = re.sub(r'\bwill\s+(?:continue|keep)\s+(?:to\s+)?monitor', 
                              'will maintain continuous monitoring of', suggestion, flags=re.IGNORECASE)
            reasoning_parts.append("enhanced ongoing action description")
            
    # Remove redundant words and phrases
    redundant_patterns = [
        (r'\bat\s+this\s+(?:point\s+in\s+)?time\b', ''),
        (r'\bcurrently\s+at\s+this\s+point\b', 'currently'),
        (r'\bin\s+order\s+to\b', 'to'),
        (r'\bdue\s+to\s+the\s+fact\s+that\b', 'because'),
        (r'\bfor\s+the\s+purpose\s+of\b', 'to'),
        (r'\bplease\s+be\s+advised\s+that\b', ''),
        (r'\bit\s+should\s+be\s+noted\s+that\b', ''),
        (r'\bwe\s+would\s+like\s+to\s+(?:inform\s+you\s+that|update\s+you\s+that)\b', ''),
        (r'\bvery\b(?!\s+(?:high|low|critical))', ''),
        (r'\breally\b', ''),
        (r'\bquite\b', ''),
        (r'\bactually\b', ''),
        (r'\bobviously\b', ''),
        (r'\bclearly\b', ''),
        (r'\bbasically\b', ''),
        (r'\bessentially\b', ''),
    ]
    
    for pattern, replacement in redundant_patterns:
        if re.search(pattern, suggestion, re.IGNORECASE):
            suggestion = re.sub(pattern, replacement, suggestion, flags=re.IGNORECASE)
            if not reasoning_parts or "removed redundant language" not in reasoning_parts:
                reasoning_parts.append("removed redundant language")
    
    # Improve passive voice to active
    passive_improvements = [
        (r'\bis\s+being\s+(?:investigated|analyzed)\s+by\b', 'under investigation by'),
        (r'\bwill\s+be\s+(?:resolved|fixed)\s+by\b', 'resolution targeted by'),
        (r'\bhas\s+been\s+identified\s+by\b', 'identified by'),
        (r'\bis\s+being\s+worked\s+on\b', 'in active development'),
        (r'\bwill\s+be\s+implemented\b', 'implementation scheduled'),
        (r'\bis\s+being\s+tested\b', 'under verification'),
        (r'\bwill\s+be\s+monitored\b', 'monitoring implemented'),
    ]
    
    for pattern, replacement in passive_improvements:
        if re.search(pattern, suggestion, re.IGNORECASE):
            suggestion = re.sub(pattern, replacement, suggestion, flags=re.IGNORECASE)
            reasoning_parts.append("converted to active voice")
            break
    
    # Enhance specificity
    vague_patterns = [
        (r'\bsoon\b', 'within the next 2-4 hours'),
        (r'\blater\b(?!\s+today)', 'in subsequent phase'),
        (r'\beventually\b', 'in final implementation phase'),
        (r'\bwhen\s+possible\b', 'pending resource availability'),
    ]
    
    for pattern, replacement in vague_patterns:
        if re.search(pattern, suggestion, re.IGNORECASE):
            suggestion = re.sub(pattern, replacement, suggestion, flags=re.IGNORECASE)
            reasoning_parts.append("increased specificity")
            break
    
    # Clean up formatting
    suggestion = re.sub(r'\s+', ' ', suggestion)  # Multiple spaces to single
    suggestion = re.sub(r'\s*,\s*', ', ', suggestion)  # Proper comma spacing
    suggestion = re.sub(r'\s*\.\s*', '. ', suggestion)  # Proper period spacing
    suggestion = suggestion.strip()
    
    # Ensure proper capitalization
    if suggestion:
        suggestion = suggestion[0].upper() + suggestion[1:] if len(suggestion) > 1 else suggestion.upper()
        # Ensure proper punctuation
        if not suggestion.endswith(('.', '!', '?', ':')):
            suggestion += '.'
    
    # Calculate improvement metrics
    original_words = len(original_text.split())
    new_words = len(suggestion.split())
    
    # Only return if meaningfully different
    if suggestion.lower().replace(' ', '').replace('.', '') == original_text.lower().replace(' ', '').replace('.', ''):
        return {
            'suggestedText': original_text,
            'reasoning': 'Text already meets professional crisis communication standards'
        }
    
    # Build reasoning explanation
    reasoning = "Enhanced for professional crisis communication"
    if reasoning_parts:
        reasoning += f": {', '.join(reasoning_parts)}"
    
    if original_words != new_words:
        word_change = new_words - original_words
        if word_change > 0:
            reasoning += f". Expanded by {word_change} words for clarity"
        elif word_change < 0:
            reasoning += f". Reduced by {abs(word_change)} words for conciseness"
    
    return {
        'suggestedText': suggestion,
        'reasoning': reasoning
    }
    """Fallback rule-based improvement for bullet points"""
    suggestion = text.strip()
    reasoning = ''

    # Section-specific improvements
    if section.lower().find('status') != -1 or section.lower().find('current') != -1:
        suggestion = re.sub(r'\bour system is down\b', 'System experiencing outage', suggestion, flags=re.IGNORECASE)
        suggestion = re.sub(r'\bthe system is not working\b', 'System non-operational', suggestion, flags=re.IGNORECASE)
        suggestion = re.sub(r'\bwe\'?re having issues with\b', 'Experiencing disruption to', suggestion, flags=re.IGNORECASE)
        suggestion = re.sub(r'\bthere are problems with\b', 'Service degradation affecting', suggestion, flags=re.IGNORECASE)
        suggestion = re.sub(r'\bsomething is wrong with\b', 'Issue identified with', suggestion, flags=re.IGNORECASE)
        reasoning = 'Converted to concise, professional status language'
        
    elif section.lower().find('impact') != -1:
        suggestion = re.sub(r'\bcustomers are not able to\b', 'Users unable to', suggestion, flags=re.IGNORECASE)
        suggestion = re.sub(r'\bpeople can\'?t\b', 'Users cannot', suggestion, flags=re.IGNORECASE)
        suggestion = re.sub(r'\bno one can\b', 'Access unavailable to', suggestion, flags=re.IGNORECASE)
        suggestion = re.sub(r'\bthis means that\b', 'Result:', suggestion, flags=re.IGNORECASE)
        reasoning = 'Enhanced for clear impact communication'
        
    elif section.lower().find('action') != -1 or section.lower().find('underway') != -1:
        suggestion = re.sub(r'\bwe are currently working on\b', 'Engineering implementing', suggestion, flags=re.IGNORECASE)
        suggestion = re.sub(r'\bour team is trying to\b', 'Team executing', suggestion, flags=re.IGNORECASE)
        suggestion = re.sub(r'\bwe\'?re attempting to\b', 'Initiating', suggestion, flags=re.IGNORECASE)
        suggestion = re.sub(r'\btrying to fix\b', 'implementing solution for', suggestion, flags=re.IGNORECASE)
        reasoning = 'Condensed to action-focused executive language'

    # Universal improvements
    suggestion = re.sub(r'\bvery\b', '', suggestion, flags=re.IGNORECASE)
    suggestion = re.sub(r'\breally\b', '', suggestion, flags=re.IGNORECASE)
    suggestion = re.sub(r'\bat this time\b', '', suggestion, flags=re.IGNORECASE)
    suggestion = re.sub(r'\bcurrently at this point\b', 'currently', suggestion, flags=re.IGNORECASE)
    suggestion = re.sub(r'\bin order to\b', 'to', suggestion, flags=re.IGNORECASE)
    
    # Clean up spacing
    suggestion = re.sub(r'\s+', ' ', suggestion).strip()
    
    # Ensure proper capitalization
    if suggestion:
        suggestion = suggestion[0].upper() + suggestion[1:] if len(suggestion) > 1 else suggestion.upper()
        if not suggestion.endswith(('.', '!', '?', ':')):
            suggestion += '.'
    
    # Only return if meaningfully different
    if suggestion.lower().replace(' ', '') == text.lower().replace(' ', ''):
        return {
            'suggestedText': text,
            'reasoning': 'Text is already appropriately professional and concise'
        }
    
    return {
        'suggestedText': suggestion,
        'reasoning': reasoning or 'Enhanced for professional tone and conciseness'
    }

@app.route('/api/analyze', methods=['POST'])
def analyze_output():
    """Analyze crisis communication output and provide AI suggestions"""
    try:
        data = request.get_json()
        if not data or 'text' not in data:
            return jsonify({'error': 'Missing text parameter'}), 400
        
        text = data['text']
        suggestions = []
        
        # Parse the output into sections and analyze bullet points
        lines = text.split('\n')
        current_section = ''
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Detect section headers
            if '=' in line or (not line.startswith('•') and line and '•' not in line):
                if '=' not in line:
                    current_section = line
                continue
            
            # Process bullet points
            if line.startswith('•'):
                original_bullet = line
                bullet_text = line[1:].strip()  # Remove bullet
                
                if len(bullet_text) > 10:  # Only analyze substantial bullets
                    improved = improve_bullet_point_ai(bullet_text, current_section)
                    if improved['suggestedText'] != bullet_text:
                        suggestions.append({
                            'section': current_section or 'General',
                            'originalText': original_bullet,
                            'suggestedText': '• ' + improved['suggestedText'],
                            'reasoning': improved['reasoning']
                        })
        
        ai_provider = 'BridgeIT AI' if (bridgeit_service and bridgeit_service.token_manager) else 'Rule-based AI'
        
        return jsonify({
            'suggestions': suggestions,
            'aiProvider': ai_provider,
            'analyzed': len([line for line in lines if line.strip().startswith('•')]),
            'improved': len(suggestions)
        })
        
    except Exception as e:
        logger.error(f"Analysis error: {e}")
        return jsonify({'error': 'Analysis failed', 'details': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    status = {
        'status': 'healthy',
        'bridgeit_available': BRIDGEIT_AVAILABLE,
        'bridgeit_configured': bridgeit_service is not None and bridgeit_service.token_manager is not None,
        'timestamp': time.time()
    }
    return jsonify(status)

@app.route('/')
def serve_app():
    """Serve the main application"""
    return send_from_directory('.', 'Crisis-Communications-Enhanced-Standalone.html')

@app.route('/<path:filename>')
def serve_static(filename):
    """Serve static files"""
    return send_from_directory('.', filename)

if __name__ == '__main__':
    import time
    
    print("🚀 Starting Crisis Communications Generator AI Service...")
    print("=" * 60)
    
    # Check AI provider status
    ai_status = []
    if BRIDGEIT_AVAILABLE:
        print("✅ BridgeIT service module loaded")
        if bridgeit_service and bridgeit_service.token_manager:
            print("✅ BridgeIT AI configured and ready")
            ai_status.append("BridgeIT")
        else:
            print("⚠️  BridgeIT credentials not configured")
    else:
        print("⚠️  BridgeIT service not available")
    
    # Check OpenAI
    openai_key = os.getenv('OPENAI_API_KEY')
    if openai_key and openai_key not in ['your_openai_key_here', 'placeholder', 'change_me']:
        try:
            import openai
            print("✅ OpenAI API key configured")
            ai_status.append("OpenAI")
        except ImportError:
            print("⚠️  OpenAI library not installed (pip install openai)")
    else:
        print("⚠️  OpenAI API key not configured")
    
    if ai_status:
        print(f"🤖 AI Providers: {', '.join(ai_status)} + Enhanced Intelligent Fallback")
    else:
        print("🤖 AI Provider: Enhanced Intelligent Fallback (rule-based with professional patterns)")
        
    print("🎯 Intelligent Analysis: Advanced pattern recognition and professional enhancement")
    
    # Environment info
    print(f"📁 Working directory: {os.getcwd()}")
    print(f"🐍 Python version: {sys.version}")
    
    # Check for HTML file
    html_file = 'Crisis-Communications-Enhanced-Standalone.html'
    if os.path.exists(html_file):
        print(f"✅ Found application file: {html_file}")
    else:
        print(f"⚠️  Application file not found: {html_file}")
    
    print("=" * 60)
    print("🌐 Starting web server...")
    print("📱 Access the application at: http://localhost:5001")
    print("🔄 API endpoint available at: http://localhost:5001/api/analyze")
    print("💡 Press Ctrl+C to stop the server")
    print("=" * 60)
    
    try:
        app.run(
            host='0.0.0.0',
            port=5001,
            debug=False,
            threaded=True
        )
    except KeyboardInterrupt:
        print("\n👋 Shutting down Crisis Communications Generator...")
    except Exception as e:
        print(f"❌ Server error: {e}")
