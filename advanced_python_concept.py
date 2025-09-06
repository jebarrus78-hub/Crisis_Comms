#!/usr/bin/env python3
"""
Advanced Crisis Communications AI - Python Concept
Demonstrates dramatically enhanced capabilities vs. browser JavaScript implementation
"""

import spacy
import torch
from transformers import pipeline
from textstat import flesch_reading_ease, automated_readability_index
import re
from datetime import datetime
from typing import Dict, List, Tuple, Optional
import json
import warnings
warnings.filterwarnings("ignore")

class AdvancedCrisisCommAI:
    """
    Advanced AI for Crisis Communications with ML/NLP capabilities
    Far beyond rule-based regex replacements
    """
    
    def __init__(self):
        # Load pre-trained models
        self.nlp = spacy.load("en_core_web_sm")
        
        # Summarization model
        self.summarizer = pipeline(
            "summarization", 
            model="facebook/bart-large-cnn",
            device=0 if torch.cuda.is_available() else -1
        )
        
        # Sentiment analysis
        self.sentiment_analyzer = pipeline(
            "sentiment-analysis",
            model="cardiffnlp/twitter-roberta-base-sentiment-latest"
        )
        
        # Professional tone transfer
        self.tone_transformer = pipeline(
            "text2text-generation",
            model="grammarly/coedit-large"
        )
        
        # Crisis classification model
        self.crisis_classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli"
        )
        
        # Crisis communication database (would be loaded from training data)
        self.effective_patterns = self._load_effective_patterns()
        self.compliance_rules = self._load_compliance_rules()
        
    def analyze_crisis_communication(self, text: str, context: Dict) -> Dict:
        """
        Comprehensive AI analysis of crisis communication
        Returns detailed insights and improvements
        """
        analysis = {
            'crisis_type': self._classify_crisis_type(text),
            'sentiment': self._analyze_sentiment(text),
            'readability': self._assess_readability(text),
            'stakeholder_impact': self._analyze_stakeholder_impact(text),
            'compliance_check': self._check_compliance(text, context),
            'entity_extraction': self._extract_entities(text),
            'improvements': self._generate_improvements(text, context),
            'alternative_versions': self._generate_stakeholder_versions(text, context)
        }
        
        return analysis
    
    def _classify_crisis_type(self, text: str) -> Dict:
        """ML-based crisis type classification"""
        crisis_types = [
            "Technical outage",
            "Security incident", 
            "Natural disaster",
            "Operational disruption",
            "Regulatory issue",
            "Public relations crisis"
        ]
        
        result = self.crisis_classifier(text, crisis_types)
        return {
            'type': result['labels'][0],
            'confidence': result['scores'][0],
            'all_scores': dict(zip(result['labels'], result['scores']))
        }
    
    def _analyze_sentiment(self, text: str) -> Dict:
        """Analyze emotional tone and appropriateness"""
        sentiment = self.sentiment_analyzer(text)[0]
        
        # Crisis communications should be calm, confident, not negative
        appropriate_tone = sentiment['label'] in ['NEUTRAL', 'POSITIVE'] and sentiment['score'] > 0.7
        
        return {
            'sentiment': sentiment['label'],
            'confidence': sentiment['score'],
            'appropriate_for_crisis': appropriate_tone,
            'recommendation': self._get_tone_recommendation(sentiment)
        }
    
    def _assess_readability(self, text: str) -> Dict:
        """Assess reading difficulty and accessibility"""
        flesch_score = flesch_reading_ease(text)
        ari_score = automated_readability_index(text)
        
        # Target: 9th-12th grade level for general public
        target_range = (60, 80)  # Flesch score
        
        return {
            'flesch_score': flesch_score,
            'ari_score': ari_score,
            'reading_level': self._flesch_to_grade_level(flesch_score),
            'appropriate_for_public': target_range[0] <= flesch_score <= target_range[1],
            'improvement_needed': flesch_score < target_range[0]
        }
    
    def _analyze_stakeholder_impact(self, text: str) -> Dict:
        """Identify which stakeholders are affected and how"""
        doc = self.nlp(text)
        
        stakeholder_keywords = {
            'customers': ['customer', 'user', 'client', 'subscriber'],
            'employees': ['employee', 'staff', 'team', 'worker'],
            'investors': ['investor', 'shareholder', 'market', 'stock'],
            'regulators': ['regulatory', 'compliance', 'authority', 'SEC'],
            'media': ['press', 'media', 'journalist', 'reporter'],
            'community': ['community', 'public', 'local', 'neighbor']
        }
        
        affected_stakeholders = {}
        for stakeholder, keywords in stakeholder_keywords.items():
            mentions = sum(1 for token in doc if any(kw in token.text.lower() for kw in keywords))
            if mentions > 0:
                affected_stakeholders[stakeholder] = mentions
        
        return affected_stakeholders
    
    def _extract_entities(self, text: str) -> Dict:
        """Extract key entities (times, dates, systems, people)"""
        doc = self.nlp(text)
        
        entities = {
            'times': [],
            'dates': [],
            'organizations': [],
            'systems': [],
            'locations': [],
            'people': []
        }
        
        for ent in doc.ents:
            if ent.label_ in ['TIME']:
                entities['times'].append(ent.text)
            elif ent.label_ in ['DATE']:
                entities['dates'].append(ent.text)
            elif ent.label_ in ['ORG']:
                entities['organizations'].append(ent.text)
            elif ent.label_ in ['GPE', 'LOC']:
                entities['locations'].append(ent.text)
            elif ent.label_ in ['PERSON']:
                entities['people'].append(ent.text)
        
        # Custom system detection
        system_patterns = r'\b([A-Z]{2,}|[A-Z][a-z]+\s+(System|Server|Service|Platform))\b'
        entities['systems'] = list(set(re.findall(system_patterns, text)))
        
        return entities
    
    def _generate_improvements(self, text: str, context: Dict) -> List[Dict]:
        """Generate ML-powered improvements"""
        improvements = []
        
        # 1. Professional tone enhancement
        professional_version = self._enhance_professional_tone(text)
        if professional_version != text:
            improvements.append({
                'type': 'tone_enhancement',
                'original': text,
                'improved': professional_version,
                'reasoning': 'Enhanced for executive-level professional tone',
                'confidence': 0.9
            })
        
        # 2. Conciseness improvement
        concise_version = self._make_concise(text)
        if len(concise_version) < len(text) * 0.8:  # 20% reduction
            improvements.append({
                'type': 'conciseness',
                'original': text,
                'improved': concise_version,
                'reasoning': f'Reduced length by {len(text) - len(concise_version)} characters while maintaining meaning',
                'confidence': 0.85
            })
        
        # 3. Clarity improvement
        clear_version = self._improve_clarity(text)
        if clear_version != text:
            improvements.append({
                'type': 'clarity',
                'original': text,
                'improved': clear_version,
                'reasoning': 'Simplified complex sentences for better comprehension',
                'confidence': 0.8
            })
        
        return improvements
    
    def _generate_stakeholder_versions(self, text: str, context: Dict) -> Dict[str, str]:
        """Generate different versions for different audiences"""
        versions = {}
        
        # Executive summary (high-level, business impact focused)
        versions['executive'] = self._create_executive_version(text)
        
        # Customer version (reassuring, action-focused)
        versions['customer'] = self._create_customer_version(text)
        
        # Technical team version (detailed, technical)
        versions['technical'] = self._create_technical_version(text)
        
        # Media version (fact-focused, quotable)
        versions['media'] = self._create_media_version(text)
        
        return versions
    
    def _enhance_professional_tone(self, text: str) -> str:
        """Use ML model to enhance professional tone"""
        try:
            # Use a model trained on professional communication
            prompt = f"Make this text more professional and executive-appropriate: {text}"
            result = self.tone_transformer(prompt, max_length=200, do_sample=False)
            return result[0]['generated_text']
        except:
            # Fallback to rule-based if model fails
            return self._rule_based_professional_enhancement(text)
    
    def _make_concise(self, text: str) -> str:
        """Use summarization model for conciseness"""
        if len(text) < 100:
            return text  # Too short to summarize
        
        try:
            summary = self.summarizer(text, max_length=len(text.split())//2, min_length=10)
            return summary[0]['summary_text']
        except:
            return self._rule_based_conciseness(text)
    
    def _check_compliance(self, text: str, context: Dict) -> Dict:
        """Check against regulatory and legal requirements"""
        compliance_issues = []
        compliance_warnings = []
        
        text_lower = text.lower()
        
        # Financial services compliance checks
        if context.get('industry') == 'financial':
            # Critical: SEC disclosure requirements
            if 'material impact' in text_lower and 'sec' not in text_lower:
                compliance_issues.append("Financial services: Missing SEC disclosure for material impact")
            
            # Warning: Investment advice without disclaimers
            if any(word in text_lower for word in ['invest', 'portfolio', 'trading']) and 'disclaimer' not in text_lower:
                compliance_warnings.append("Financial services: Consider investment disclaimer")
            
            # Critical: Prohibited language
            if any(word in text_lower for word in ['guarantee', 'promise', 'assured']):
                compliance_issues.append("Financial services: Prohibited guarantee language detected")
        
        # Public company compliance checks
        if context.get('public_company', False):
            # Critical: Material information disclosure
            if any(word in text_lower for word in ['revenue', 'profit', 'loss', 'earnings']):
                if 'investor' not in text_lower and '8-k' not in text_lower:
                    compliance_issues.append("Public company: Material financial information requires investor disclosure")
            
            # Warning: Forward-looking statements
            if any(word in text_lower for word in ['expect', 'anticipate', 'forecast', 'project']):
                if 'forward-looking' not in text_lower:
                    compliance_warnings.append("Public company: Consider forward-looking statement disclaimer")
        
        # Healthcare compliance checks
        if context.get('industry') == 'healthcare':
            # Critical: Patient information disclosure
            if any(word in text_lower for word in ['patient', 'medical record', 'health information']):
                if 'hipaa' not in text_lower:
                    compliance_issues.append("Healthcare: Potential HIPAA violation - patient information disclosure")
            
            # Warning: Medical advice without disclaimers
            if any(word in text_lower for word in ['treatment', 'diagnosis', 'medical advice']):
                compliance_warnings.append("Healthcare: Medical content should include professional disclaimer")
        
        # Utilities compliance checks
        if context.get('industry') == 'utilities':
            # Critical: Safety information
            if any(word in text_lower for word in ['gas leak', 'power outage', 'emergency']):
                if 'safety' not in text_lower and 'emergency' not in text_lower:
                    compliance_issues.append("Utilities: Safety information must include emergency guidance")
        
        # General crisis communication best practices
        crisis_level = context.get('crisis_level', 'medium')
        if crisis_level in ['high', 'critical']:
            # Warning: High crisis without timeline
            if not any(word in text_lower for word in ['hour', 'minute', 'time', 'schedule', 'update']):
                compliance_warnings.append("High-severity crisis: Should include specific timeline information")
            
            # Warning: High crisis without contact information
            if not any(word in text_lower for word in ['contact', 'support', 'help', 'phone', 'email']):
                compliance_warnings.append("High-severity crisis: Should provide contact information")
        
        # Calculate compliance score
        total_checks = 1  # Base score
        
        # Weight critical issues heavily
        critical_penalty = len(compliance_issues) * 50
        warning_penalty = len(compliance_warnings) * 15
        
        compliance_score = max(0, 100 - critical_penalty - warning_penalty)
        
        # Determine compliance status
        is_compliant = len(compliance_issues) == 0
        
        return {
            'compliant': is_compliant,
            'score': compliance_score,
            'issues': compliance_issues,
            'warnings': compliance_warnings,
            'recommendations': self._get_compliance_recommendations(compliance_issues + compliance_warnings)
        }
    
    def learn_from_feedback(self, original: str, suggestion: str, user_action: str):
        """Learn from user acceptance/rejection of suggestions"""
        feedback_data = {
            'timestamp': datetime.now().isoformat(),
            'original': original,
            'suggestion': suggestion,
            'action': user_action,  # 'accepted', 'rejected', 'modified'
        }
        
        # In a real implementation, this would update ML models
        # or store data for retraining
        self._store_feedback(feedback_data)
    
    def _load_effective_patterns(self) -> Dict:
        """Load patterns from successful crisis communications"""
        # In real implementation, load from database of effective communications
        return {
            'opening_phrases': [
                "We are experiencing",
                "An issue has been identified",
                "We want to inform you of"
            ],
            'action_phrases': [
                "Our team is implementing",
                "We have activated",
                "Resolution is in progress"
            ],
            'closing_phrases': [
                "We will provide updates",
                "Further information will be shared",
                "We appreciate your patience"
            ]
        }
    
    def _load_compliance_rules(self) -> Dict:
        """Load industry-specific compliance requirements"""
        return {
            'financial': {
                'required_disclaimers': ['SEC regulations', 'material impact'],
                'prohibited_words': ['guarantee', 'promise']
            },
            'healthcare': {
                'required_disclaimers': ['HIPAA compliance', 'patient privacy'],
                'required_contacts': ['Patient advocate']
            },
            'utilities': {
                'required_info': ['estimated resolution time', 'safety measures'],
                'required_contacts': ['Emergency services coordination']
            }
        }
    
    # Additional helper methods implementation
    def _flesch_to_grade_level(self, score: float) -> str:
        if score >= 90: return "5th grade"
        elif score >= 80: return "6th grade"
        elif score >= 70: return "7th grade"
        elif score >= 60: return "8th-9th grade"
        elif score >= 50: return "10th-12th grade"
        elif score >= 30: return "College level"
        else: return "Graduate level"
    
    def _get_tone_recommendation(self, sentiment: Dict) -> str:
        """Get recommendation for improving tone"""
        if sentiment['label'] == 'NEGATIVE':
            return "Consider using more neutral, reassuring language"
        elif sentiment['label'] == 'POSITIVE' and sentiment['score'] > 0.9:
            return "Tone may be too upbeat for a crisis situation"
        else:
            return "Tone is appropriate for crisis communication"
    
    def _improve_clarity(self, text: str) -> str:
        """Improve text clarity using NLP"""
        # Break down complex sentences
        doc = self.nlp(text)
        improved_sentences = []
        
        for sent in doc.sents:
            # If sentence is too long, try to break it down
            if len(sent.text.split()) > 20:
                # Simple sentence splitting on conjunctions
                parts = re.split(r'\b(and|but|however|therefore|moreover)\b', sent.text)
                if len(parts) > 1:
                    improved_sentences.extend([part.strip() for part in parts if part.strip() and len(part.strip()) > 3])
                else:
                    improved_sentences.append(sent.text)
            else:
                improved_sentences.append(sent.text)
        
        return ' '.join(improved_sentences)
    
    def _rule_based_professional_enhancement(self, text: str) -> str:
        """Fallback professional enhancement using rules"""
        # Replace informal words with professional equivalents
        replacements = {
            r'\bfix\b': 'resolve',
            r'\bproblem\b': 'issue',
            r'\bbad\b': 'concerning',
            r'\btrying to\b': 'working to',
            r'\bvery hard\b': 'diligently',
            r'\bas soon as possible\b': 'expeditiously',
            r'\blet everyone know\b': 'provide updates to all stakeholders'
        }
        
        enhanced = text
        for pattern, replacement in replacements.items():
            enhanced = re.sub(pattern, replacement, enhanced, flags=re.IGNORECASE)
        
        return enhanced
    
    def _rule_based_conciseness(self, text: str) -> str:
        """Fallback conciseness improvement using rules"""
        # Remove redundant phrases
        redundant_patterns = [
            r'\b(very|really|quite|rather)\s+',
            r'\bthat is to say\b',
            r'\bin order to\b',
            r'\bdue to the fact that\b'
        ]
        
        concise = text
        for pattern in redundant_patterns:
            concise = re.sub(pattern, '', concise, flags=re.IGNORECASE)
        
        # Clean up extra spaces
        concise = re.sub(r'\s+', ' ', concise).strip()
        return concise
    
    def _get_compliance_recommendations(self, issues: List[str]) -> List[str]:
        """Get specific recommendations for compliance issues"""
        recommendations = []
        for issue in issues:
            if 'SEC' in issue:
                recommendations.append("Include SEC-required forward-looking statement disclaimers")
            elif 'investor' in issue or 'disclosure' in issue:
                recommendations.append("Consider filing 8-K form for material events")
            elif 'HIPAA' in issue:
                recommendations.append("Ensure no patient information is disclosed without authorization")
            elif 'guarantee' in issue or 'prohibited' in issue:
                recommendations.append("Remove guarantee language and use conditional terms like 'we expect' or 'we anticipate'")
            elif 'safety' in issue:
                recommendations.append("Include emergency contact information and safety precautions")
            elif 'disclaimer' in issue:
                recommendations.append("Add appropriate industry disclaimers")
            elif 'timeline' in issue:
                recommendations.append("Provide specific timeframes for resolution and updates")
            elif 'contact' in issue:
                recommendations.append("Include customer support contact information")
            else:
                recommendations.append("Review with legal team before publication")
        
        # Remove duplicates while preserving order
        seen = set()
        unique_recommendations = []
        for rec in recommendations:
            if rec not in seen:
                seen.add(rec)
                unique_recommendations.append(rec)
        
        return unique_recommendations
    
    def _store_feedback(self, feedback_data: Dict):
        """Store feedback for model improvement"""
        # In production, this would write to database
        filename = f"feedback_{datetime.now().strftime('%Y%m%d')}.json"
        try:
            with open(filename, 'a') as f:
                f.write(json.dumps(feedback_data) + '\n')
        except Exception as e:
            print(f"Could not store feedback: {e}")
    
    def _create_executive_version(self, text: str) -> str:
        """Create executive summary version"""
        # Focus on business impact and high-level actions
        doc = self.nlp(text)
        
        # Extract key business points
        key_points = []
        for sent in doc.sents:
            # Look for business impact indicators
            if any(word in sent.text.lower() for word in ['customer', 'revenue', 'system', 'service']):
                key_points.append(sent.text.strip())
        
        if not key_points:
            key_points = [text]
        
        executive_text = "EXECUTIVE SUMMARY: " + " ".join(key_points[:2])  # Limit to 2 key sentences
        
        # Add standard executive language
        if 'team' in text.lower():
            executive_text += " Leadership is actively managing the situation with regular updates to follow."
        
        return executive_text
    
    def _create_customer_version(self, text: str) -> str:
        """Create customer-focused version"""
        # Emphasize what customers need to know and what actions they should take
        doc = self.nlp(text)
        
        customer_focused = "Dear Valued Customers,\n\n"
        
        # Extract customer-relevant information
        for sent in doc.sents:
            if any(word in sent.text.lower() for word in ['access', 'account', 'service', 'issue']):
                customer_focused += sent.text.strip() + " "
        
        # Add reassuring closing
        customer_focused += "\n\nWe sincerely apologize for any inconvenience and appreciate your patience as we work to resolve this matter. "
        customer_focused += "We will notify you immediately once services are fully restored."
        
        return customer_focused
    
    def _create_technical_version(self, text: str) -> str:
        """Create technical team version"""
        # Add technical details and implementation specifics
        technical_intro = "TECHNICAL BULLETIN: "
        
        # Extract and enhance technical elements
        doc = self.nlp(text)
        technical_details = []
        
        for sent in doc.sents:
            if any(word in sent.text.lower() for word in ['system', 'server', 'network', 'database']):
                technical_details.append(sent.text.strip())
        
        if not technical_details:
            technical_details = [text]
        
        technical_text = technical_intro + " ".join(technical_details)
        
        # Add technical action items
        technical_text += "\n\nTECHNICAL ACTIONS:\n"
        technical_text += "- Monitoring systems for performance metrics\n"
        technical_text += "- Implementing redundancy measures\n"
        technical_text += "- Coordinating with infrastructure teams\n"
        technical_text += "- Preparing detailed incident report"
        
        return technical_text
    
    def _create_media_version(self, text: str) -> str:
        """Create media-appropriate version"""
        # Fact-focused, quotable, official tone
        media_text = "OFFICIAL STATEMENT: "
        
        # Extract factual statements
        doc = self.nlp(text)
        facts = []
        
        for sent in doc.sents:
            # Look for factual, non-speculative statements
            if not any(word in sent.text.lower() for word in ['hopefully', 'trying', 'might', 'possibly']):
                facts.append(sent.text.strip())
        
        if not facts:
            facts = [text]
        
        media_text += " ".join(facts[:3])  # Limit to key facts
        
        # Add official contact
        media_text += "\n\nFor media inquiries, please contact our press office at press@company.com"
        
        return media_text

def main():
    """Example usage of Advanced Crisis Communications AI"""
    ai = AdvancedCrisisCommAI()
    
    sample_text = """
    We are currently experiencing some issues with our main system that is causing 
    problems for customers who are trying to access their accounts. Our team is 
    working very hard to fix this as soon as possible and we will let everyone 
    know when everything is back to normal.
    """
    
    context = {
        'industry': 'financial',
        'public_company': True,
        'crisis_level': 'medium',
        'affected_systems': ['customer portal', 'account access']
    }
    
    analysis = ai.analyze_crisis_communication(sample_text, context)
    
    print("=== ADVANCED AI ANALYSIS ===")
    print(f"Crisis Type: {analysis['crisis_type']['type']} ({analysis['crisis_type']['confidence']:.2f})")
    print(f"Sentiment: {analysis['sentiment']['sentiment']} (Appropriate: {analysis['sentiment']['appropriate_for_crisis']})")
    print(f"Reading Level: {analysis['readability']['reading_level']}")
    print(f"Compliance: {'✓' if analysis['compliance_check']['compliant'] else '✗'}")
    
    print("\n=== IMPROVEMENTS ===")
    for improvement in analysis['improvements']:
        print(f"\n{improvement['type'].upper()}:")
        print(f"Original: {improvement['original']}")
        print(f"Improved: {improvement['improved']}")
        print(f"Reasoning: {improvement['reasoning']}")
    
    print("\n=== STAKEHOLDER VERSIONS ===")
    for audience, version in analysis['alternative_versions'].items():
        print(f"\n{audience.upper()} VERSION:")
        print(version)

if __name__ == "__main__":
    main()
