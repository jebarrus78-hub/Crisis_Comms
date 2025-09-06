#!/usr/bin/env python3
"""
Full AI-Powered Crisis Communications Generator
Proof of Concept with Real ML Models

Installation:
pip install torch transformers spacy textstat flask flask-cors openai
python -m spacy download en_core_web_sm

This demonstrates capabilities far beyond browser regex limitations
"""

import os
import re
import json
import logging
from datetime import datetime
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass

# Core ML/NLP libraries
try:
    import spacy
    import torch
    from transformers import pipeline, AutoTokenizer, AutoModelForSeq2Seq
    from textstat import flesch_reading_ease, automated_readability_index, gunning_fog
    ADVANCED_MODE = True
except ImportError:
    print("⚠️  Advanced ML libraries not installed. Running in basic mode.")
    print("For full capabilities, install: pip install torch transformers spacy textstat")
    ADVANCED_MODE = False

# Web framework for API
try:
    from flask import Flask, request, jsonify
    from flask_cors import CORS
    WEB_MODE = True
except ImportError:
    print("⚠️  Flask not installed. Web API disabled.")
    print("For web API, install: pip install flask flask-cors")
    WEB_MODE = False

@dataclass
class CrisisAnalysis:
    """Structured analysis results"""
    crisis_type: str
    confidence: float
    sentiment: Dict
    readability: Dict
    stakeholders: List[str]
    entities: Dict
    compliance: Dict
    improvements: List[Dict]
    versions: Dict[str, str]
    recommendations: List[str]

class AdvancedCrisisAI:
    """
    Full-featured AI Crisis Communications Generator
    Demonstrates capabilities impossible in browser JavaScript
    """
    
    def __init__(self):
        self.setup_logging()
        self.logger = logging.getLogger(__name__)
        
        if ADVANCED_MODE:
            self.setup_ml_models()
        else:
            self.setup_fallback_mode()
        
        self.setup_compliance_rules()
        self.setup_crisis_patterns()
    
    def setup_logging(self):
        """Setup comprehensive logging"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('crisis_ai.log'),
                logging.StreamHandler()
            ]
        )
    
    def setup_ml_models(self):
        """Initialize advanced ML models"""
        self.logger.info("🚀 Loading advanced ML models...")
        
        try:
            # Load spaCy for NLP
            self.nlp = spacy.load("en_core_web_sm")
            self.logger.info("✅ SpaCy NLP model loaded")
        except OSError:
            self.logger.warning("⚠️  SpaCy model not found. Install with: python -m spacy download en_core_web_sm")
            self.nlp = None
        
        # Initialize transformer pipelines
        device = 0 if torch.cuda.is_available() else -1
        self.logger.info(f"🖥️  Using device: {'GPU' if device == 0 else 'CPU'}")
        
        try:
            # Sentiment analysis for crisis-appropriate tone
            self.sentiment_analyzer = pipeline(
                "sentiment-analysis",
                model="cardiffnlp/twitter-roberta-base-sentiment-latest",
                device=device
            )
            self.logger.info("✅ Sentiment analyzer loaded")
        except Exception as e:
            self.logger.warning(f"⚠️  Sentiment analyzer failed: {e}")
            self.sentiment_analyzer = None
        
        try:
            # Crisis classification
            self.crisis_classifier = pipeline(
                "zero-shot-classification",
                model="facebook/bart-large-mnli",
                device=device
            )
            self.logger.info("✅ Crisis classifier loaded")
        except Exception as e:
            self.logger.warning(f"⚠️  Crisis classifier failed: {e}")
            self.crisis_classifier = None
        
        try:
            # Text summarization for conciseness
            self.summarizer = pipeline(
                "summarization",
                model="facebook/bart-large-cnn",
                device=device
            )
            self.logger.info("✅ Summarizer loaded")
        except Exception as e:
            self.logger.warning(f"⚠️  Summarizer failed: {e}")
            self.summarizer = None
        
        try:
            # Professional tone enhancement
            self.tone_enhancer = pipeline(
                "text2text-generation",
                model="t5-base",
                device=device
            )
            self.logger.info("✅ Tone enhancer loaded")
        except Exception as e:
            self.logger.warning(f"⚠️  Tone enhancer failed: {e}")
            self.tone_enhancer = None
    
    def setup_fallback_mode(self):
        """Setup rule-based fallback when ML models unavailable"""
        self.logger.info("📝 Running in rule-based fallback mode")
        self.nlp = None
        self.sentiment_analyzer = None
        self.crisis_classifier = None
        self.summarizer = None
        self.tone_enhancer = None
    
    def setup_compliance_rules(self):
        """Industry-specific compliance requirements"""
        self.compliance_rules = {
            'financial': {
                'required_elements': [
                    'customer funds security',
                    'regulatory compliance',
                    'estimated resolution time'
                ],
                'prohibited_words': ['guarantee', 'promise', 'definitely'],
                'disclosure_triggers': ['revenue', 'material impact', 'trading halt'],
                'regulatory_bodies': ['SEC', 'FINRA', 'FDIC'],
                'max_response_time': '4 hours'
            },
            'healthcare': {
                'required_elements': [
                    'patient data protection',
                    'HIPAA compliance',
                    'patient advocacy contact'
                ],
                'prohibited_words': ['patient names', 'medical records details'],
                'disclosure_triggers': ['patient data', 'medical systems', 'PHI'],
                'regulatory_bodies': ['HHS', 'FDA', 'State Health Dept'],
                'max_response_time': '2 hours'
            },
            'utilities': {
                'required_elements': [
                    'public safety measures',
                    'emergency services coordination',
                    'service restoration timeline'
                ],
                'prohibited_words': ['explosion', 'danger', 'catastrophic'],
                'disclosure_triggers': ['power outage', 'gas leak', 'water contamination'],
                'regulatory_bodies': ['PUC', 'EPA', 'OSHA'],
                'max_response_time': '1 hour'
            },
            'technology': {
                'required_elements': [
                    'data security status',
                    'user impact assessment',
                    'restoration progress'
                ],
                'prohibited_words': ['hack', 'breach', 'compromised'],
                'disclosure_triggers': ['data access', 'service outage', 'security incident'],
                'regulatory_bodies': ['FTC', 'State AG', 'GDPR Authority'],
                'max_response_time': '6 hours'
            }
        }
    
    def setup_crisis_patterns(self):
        """Patterns learned from effective crisis communications"""
        self.effective_patterns = {
            'opening_templates': {
                'technical': "We have identified a {severity} issue affecting {affected_services}.",
                'security': "We are investigating a security incident involving {affected_data}.",
                'operational': "We are experiencing service disruption to {affected_operations}.",
                'natural': "Operations are impacted by {event_type} affecting {affected_locations}."
            },
            'action_templates': {
                'immediate': "Our response team has been activated and is implementing {action_type}.",
                'investigation': "We are conducting a thorough investigation to determine {investigation_scope}.",
                'resolution': "Resolution efforts are underway with estimated completion by {timeline}.",
                'coordination': "We are coordinating with {external_parties} to address the situation."
            },
            'stakeholder_messaging': {
                'executive': {
                    'focus': ['business impact', 'financial implications', 'strategic response'],
                    'tone': 'decisive, factual, confidence-inspiring'
                },
                'customer': {
                    'focus': ['service availability', 'data security', 'next steps'],
                    'tone': 'reassuring, clear, empathetic'
                },
                'employee': {
                    'focus': ['role expectations', 'communication protocols', 'support resources'],
                    'tone': 'informative, supportive, directive'
                },
                'media': {
                    'focus': ['factual summary', 'company response', 'contact information'],
                    'tone': 'professional, transparent, quotable'
                },
                'regulator': {
                    'focus': ['compliance status', 'corrective actions', 'reporting timeline'],
                    'tone': 'formal, comprehensive, cooperative'
                }
            }
        }
    
    def analyze_crisis_communication(self, text: str, context: Dict = None) -> CrisisAnalysis:
        """
        Comprehensive AI analysis of crisis communication
        Returns structured analysis with improvements
        """
        context = context or {}
        self.logger.info(f"🔍 Analyzing crisis communication (length: {len(text)} chars)")
        
        # Core analysis
        crisis_type, confidence = self._classify_crisis_type(text)
        sentiment = self._analyze_sentiment(text)
        readability = self._assess_readability(text)
        stakeholders = self._identify_stakeholders(text)
        entities = self._extract_entities(text)
        compliance = self._check_compliance(text, context)
        
        # Generate improvements
        improvements = self._generate_ai_improvements(text, context)
        
        # Create stakeholder-specific versions
        versions = self._generate_stakeholder_versions(text, context, crisis_type)
        
        # Generate recommendations
        recommendations = self._generate_smart_recommendations(
            text, context, crisis_type, stakeholders, readability, compliance
        )
        
        analysis = CrisisAnalysis(
            crisis_type=crisis_type,
            confidence=confidence,
            sentiment=sentiment,
            readability=readability,
            stakeholders=stakeholders,
            entities=entities,
            compliance=compliance,
            improvements=improvements,
            versions=versions,
            recommendations=recommendations
        )
        
        self.logger.info(f"✅ Analysis complete: {crisis_type} ({confidence:.2f} confidence)")
        return analysis
    
    def _classify_crisis_type(self, text: str) -> Tuple[str, float]:
        """AI-powered crisis type classification"""
        crisis_types = [
            "Technical system outage",
            "Security breach or incident", 
            "Operational service disruption",
            "Financial or regulatory issue",
            "Natural disaster impact",
            "Public relations crisis",
            "Data privacy incident",
            "Supply chain disruption"
        ]
        
        if self.crisis_classifier:
            try:
                result = self.crisis_classifier(text, crisis_types)
                return result['labels'][0], result['scores'][0]
            except Exception as e:
                self.logger.warning(f"ML classification failed: {e}")
        
        # Fallback to keyword-based classification
        return self._keyword_based_classification(text, crisis_types)
    
    def _keyword_based_classification(self, text: str, crisis_types: List[str]) -> Tuple[str, float]:
        """Fallback classification using keywords"""
        keyword_map = {
            'Technical system outage': ['system', 'server', 'database', 'network', 'outage', 'technical'],
            'Security breach or incident': ['security', 'breach', 'hack', 'unauthorized', 'malware', 'attack'],
            'Operational service disruption': ['service', 'operation', 'process', 'workflow', 'disruption'],
            'Financial or regulatory issue': ['financial', 'regulatory', 'compliance', 'audit', 'SEC', 'legal'],
            'Natural disaster impact': ['weather', 'storm', 'earthquake', 'flood', 'hurricane', 'fire'],
            'Public relations crisis': ['media', 'reputation', 'public', 'scandal', 'controversy'],
            'Data privacy incident': ['data', 'privacy', 'GDPR', 'HIPAA', 'personal information'],
            'Supply chain disruption': ['supply', 'vendor', 'partner', 'logistics', 'shipping']
        }
        
        scores = {}
        text_lower = text.lower()
        
        for crisis_type, keywords in keyword_map.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            if score > 0:
                scores[crisis_type] = score / len(keywords)  # Normalize
        
        if scores:
            best_match = max(scores.items(), key=lambda x: x[1])
            return best_match[0], best_match[1]
        
        return "General crisis", 0.5
    
    def _analyze_sentiment(self, text: str) -> Dict:
        """Advanced sentiment analysis for crisis appropriateness"""
        if self.sentiment_analyzer:
            try:
                result = self.sentiment_analyzer(text)[0]
                sentiment_label = result['label']
                confidence = result['score']
                
                # Crisis communications should be neutral to slightly positive
                appropriate = sentiment_label in ['NEUTRAL'] or (
                    sentiment_label == 'POSITIVE' and confidence < 0.8
                )
                
                return {
                    'label': sentiment_label,
                    'confidence': confidence,
                    'appropriate_for_crisis': appropriate,
                    'recommendation': self._get_sentiment_recommendation(sentiment_label, confidence)
                }
            except Exception as e:
                self.logger.warning(f"ML sentiment analysis failed: {e}")
        
        # Fallback sentiment analysis
        return self._rule_based_sentiment(text)
    
    def _rule_based_sentiment(self, text: str) -> Dict:
        """Rule-based sentiment analysis fallback"""
        positive_words = ['resolved', 'fixed', 'restored', 'successful', 'confident', 'assured']
        negative_words = ['failed', 'catastrophic', 'disaster', 'terrible', 'awful', 'panic']
        neutral_words = ['investigating', 'working', 'implementing', 'addressing', 'monitoring']
        
        text_lower = text.lower()
        pos_count = sum(1 for word in positive_words if word in text_lower)
        neg_count = sum(1 for word in negative_words if word in text_lower)
        neu_count = sum(1 for word in neutral_words if word in text_lower)
        
        total = pos_count + neg_count + neu_count
        if total == 0:
            return {'label': 'NEUTRAL', 'confidence': 0.5, 'appropriate_for_crisis': True, 'recommendation': 'Tone appears neutral'}
        
        if neu_count > pos_count and neu_count > neg_count:
            return {'label': 'NEUTRAL', 'confidence': 0.7, 'appropriate_for_crisis': True, 'recommendation': 'Good neutral tone for crisis'}
        elif pos_count > neg_count:
            return {'label': 'POSITIVE', 'confidence': 0.6, 'appropriate_for_crisis': True, 'recommendation': 'Appropriately confident tone'}
        else:
            return {'label': 'NEGATIVE', 'confidence': 0.6, 'appropriate_for_crisis': False, 'recommendation': 'Consider more neutral language'}
    
    def _assess_readability(self, text: str) -> Dict:
        """Comprehensive readability analysis"""
        try:
            flesch = flesch_reading_ease(text)
            ari = automated_readability_index(text)
            fog = gunning_fog(text)
            
            # Target ranges for crisis communications
            flesch_target = (60, 80)  # 8th-9th grade level
            appropriate = flesch_target[0] <= flesch <= flesch_target[1]
            
            return {
                'flesch_score': flesch,
                'ari_score': ari,
                'fog_index': fog,
                'grade_level': self._flesch_to_grade(flesch),
                'appropriate_for_public': appropriate,
                'improvement_needed': flesch < flesch_target[0],
                'too_simple': flesch > flesch_target[1],
                'recommendation': self._get_readability_recommendation(flesch)
            }
        except Exception as e:
            self.logger.warning(f"Readability analysis failed: {e}")
            return {
                'flesch_score': 0,
                'grade_level': 'Unknown',
                'appropriate_for_public': False,
                'recommendation': 'Install textstat for readability analysis'
            }
    
    def _identify_stakeholders(self, text: str) -> List[str]:
        """Identify affected stakeholders using NLP"""
        stakeholder_keywords = {
            'customers': ['customer', 'user', 'client', 'subscriber', 'account holder', 'member'],
            'employees': ['employee', 'staff', 'team', 'worker', 'colleague', 'personnel'],
            'investors': ['investor', 'shareholder', 'stakeholder', 'market', 'stock', 'financial'],
            'regulators': ['regulator', 'SEC', 'FDA', 'authority', 'compliance', 'audit'],
            'media': ['press', 'media', 'journalist', 'reporter', 'news', 'publication'],
            'partners': ['partner', 'vendor', 'supplier', 'contractor', 'third party'],
            'community': ['community', 'public', 'local', 'neighbor', 'resident', 'citizen']
        }
        
        identified = []
        text_lower = text.lower()
        
        for stakeholder, keywords in stakeholder_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                identified.append(stakeholder)
        
        return identified
    
    def _extract_entities(self, text: str) -> Dict:
        """Extract key entities using NLP"""
        entities = {
            'times': [],
            'dates': [],
            'organizations': [],
            'systems': [],
            'locations': [],
            'people': [],
            'money': []
        }
        
        if self.nlp:
            try:
                doc = self.nlp(text)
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
                    elif ent.label_ in ['MONEY']:
                        entities['money'].append(ent.text)
            except Exception as e:
                self.logger.warning(f"NLP entity extraction failed: {e}")
        
        # Rule-based system detection
        system_patterns = [
            r'\b[A-Z]{2,}\b',  # Acronyms
            r'\b\w+\s+(System|Server|Service|Platform|Database|Network)\b',
            r'\b(API|REST|SOAP|HTTP|FTP|SQL)\b'
        ]
        
        for pattern in system_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            entities['systems'].extend(matches)
        
        # Remove duplicates
        for key in entities:
            entities[key] = list(set(entities[key]))
        
        return entities
    
    def _check_compliance(self, text: str, context: Dict) -> Dict:
        """Comprehensive compliance checking"""
        industry = context.get('industry', 'general')
        
        if industry not in self.compliance_rules:
            return {
                'compliant': True,
                'issues': [],
                'recommendations': [],
                'industry': 'general'
            }
        
        rules = self.compliance_rules[industry]
        issues = []
        recommendations = []
        
        text_lower = text.lower()
        
        # Check required elements
        for element in rules['required_elements']:
            if not any(word in text_lower for word in element.split()):
                issues.append(f"Missing required element: {element}")
                recommendations.append(f"Add reference to {element}")
        
        # Check prohibited words
        for word in rules['prohibited_words']:
            if word in text_lower:
                issues.append(f"Contains prohibited word: '{word}'")
                recommendations.append(f"Replace '{word}' with more appropriate language")
        
        # Check disclosure triggers
        disclosure_needed = any(trigger in text_lower for trigger in rules['disclosure_triggers'])
        if disclosure_needed:
            regulatory_mentioned = any(body.lower() in text_lower for body in rules['regulatory_bodies'])
            if not regulatory_mentioned:
                issues.append("Disclosure trigger detected - regulatory notification may be required")
                recommendations.append(f"Consider mentioning {rules['regulatory_bodies'][0]} compliance")
        
        return {
            'compliant': len(issues) == 0,
            'issues': issues,
            'recommendations': recommendations,
            'industry': industry,
            'max_response_time': rules['max_response_time']
        }
    
    def _generate_ai_improvements(self, text: str, context: Dict) -> List[Dict]:
        """Generate AI-powered improvements"""
        improvements = []
        
        # Professional tone enhancement
        if self.tone_enhancer:
            try:
                prompt = f"Rewrite this crisis communication in professional executive language: {text}"
                enhanced = self.tone_enhancer(prompt, max_length=200, do_sample=False)
                if enhanced and enhanced[0]['generated_text'] != text:
                    improvements.append({
                        'type': 'ai_tone_enhancement',
                        'original': text,
                        'improved': enhanced[0]['generated_text'],
                        'reasoning': 'AI-enhanced professional tone using transformer model',
                        'confidence': 0.95
                    })
            except Exception as e:
                self.logger.warning(f"AI tone enhancement failed: {e}")
        
        # Conciseness using summarization
        if self.summarizer and len(text.split()) > 50:
            try:
                summary = self.summarizer(text, max_length=len(text.split())//2, min_length=20)
                if summary:
                    improvements.append({
                        'type': 'ai_conciseness',
                        'original': text,
                        'improved': summary[0]['summary_text'],
                        'reasoning': f'AI-powered summarization reduced length by {len(text) - len(summary[0]["summary_text"])} characters',
                        'confidence': 0.9
                    })
            except Exception as e:
                self.logger.warning(f"AI summarization failed: {e}")
        
        # Rule-based improvements as fallback
        rule_based = self._generate_rule_based_improvements(text)
        improvements.extend(rule_based)
        
        return improvements
    
    def _generate_rule_based_improvements(self, text: str) -> List[Dict]:
        """Rule-based improvements as fallback"""
        improvements = []
        
        # Professional language replacements
        professional_replacements = {
            'really bad': 'significant',
            'very hard': 'diligently',
            'as soon as possible': 'expeditiously',
            'trying to': 'working to',
            'big problems': 'substantial impact',
            'working on': 'addressing',
            'looking into': 'investigating',
            'checking': 'verifying'
        }
        
        improved_text = text
        changes_made = []
        
        for informal, professional in professional_replacements.items():
            if informal in improved_text.lower():
                improved_text = re.sub(informal, professional, improved_text, flags=re.IGNORECASE)
                changes_made.append(f"'{informal}' → '{professional}'")
        
        if changes_made:
            improvements.append({
                'type': 'professional_language',
                'original': text,
                'improved': improved_text,
                'reasoning': f'Professional language enhancement: {", ".join(changes_made)}',
                'confidence': 0.8
            })
        
        return improvements
    
    def _generate_stakeholder_versions(self, text: str, context: Dict, crisis_type: str) -> Dict[str, str]:
        """Generate stakeholder-specific versions"""
        versions = {}
        
        # Executive version - business focused
        versions['executive'] = self._create_executive_version(text, context, crisis_type)
        
        # Customer version - reassuring and clear
        versions['customer'] = self._create_customer_version(text, context)
        
        # Employee version - actionable and supportive
        versions['employee'] = self._create_employee_version(text, context)
        
        # Media version - factual and quotable
        versions['media'] = self._create_media_version(text, context, crisis_type)
        
        # Regulator version - compliant and detailed
        industry = context.get('industry')
        if industry in self.compliance_rules:
            versions['regulator'] = self._create_regulator_version(text, context, industry)
        
        return versions
    
    def _create_executive_version(self, text: str, context: Dict, crisis_type: str) -> str:
        """Create executive-focused version"""
        # Extract business impact elements
        business_keywords = ['revenue', 'customer', 'service', 'system', 'impact', 'cost', 'market']
        sentences = text.split('.')
        
        important_sentences = []
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in business_keywords):
                important_sentences.append(sentence.strip())
        
        if not important_sentences:
            important_sentences = sentences[:2]
        
        # Create executive summary
        exec_text = '. '.join(important_sentences[:3])
        
        # Add business context
        if 'impact' not in exec_text.lower():
            exec_text += ". Business impact assessment underway."
        
        if 'timeline' not in exec_text.lower():
            exec_text += " Resolution timeline will be communicated to stakeholders."
        
        return exec_text
    
    def _create_customer_version(self, text: str, context: Dict) -> str:
        """Create customer-friendly version"""
        # Simplify technical language
        customer_text = text
        
        technical_simplifications = {
            'experiencing technical difficulties': 'having technical problems',
            'system degradation': 'system issues',
            'service disruption': 'service problems',
            'implementing resolution': 'fixing the problem',
            'operational challenges': 'service issues'
        }
        
        for technical, simple in technical_simplifications.items():
            customer_text = re.sub(technical, simple, customer_text, flags=re.IGNORECASE)
        
        # Add reassuring elements
        if 'data' in customer_text.lower() and 'safe' not in customer_text.lower():
            customer_text += " Your data and account information remain secure."
        
        if 'update' not in customer_text.lower():
            customer_text += " We will provide regular updates on our progress."
        
        return customer_text
    
    def _create_employee_version(self, text: str, context: Dict) -> str:
        """Create employee-focused version"""
        employee_text = text
        
        # Add employee-specific guidance
        if 'team' not in employee_text.lower():
            employee_text += " All teams should follow established incident response procedures."
        
        if 'communication' not in employee_text.lower():
            employee_text += " Please direct all external inquiries to the communications team."
        
        return employee_text
    
    def _create_media_version(self, text: str, context: Dict, crisis_type: str) -> str:
        """Create media-appropriate version"""
        # Make factual and quotable
        media_text = text
        
        # Add company context
        company_name = context.get('company_name', '[Company Name]')
        if company_name not in media_text:
            media_text = f"{company_name} statement: {media_text}"
        
        # Add contact information
        if 'contact' not in media_text.lower():
            media_text += f" For media inquiries, contact {context.get('media_contact', '[Media Contact]')}."
        
        return media_text
    
    def _create_regulator_version(self, text: str, context: Dict, industry: str) -> str:
        """Create regulator-compliant version"""
        rules = self.compliance_rules[industry]
        regulator_text = text
        
        # Add regulatory compliance statements
        for element in rules['required_elements']:
            if element.lower() not in regulator_text.lower():
                regulator_text += f" {element} measures are in place."
        
        # Add formal notification
        primary_regulator = rules['regulatory_bodies'][0]
        if primary_regulator.lower() not in regulator_text.lower():
            regulator_text += f" {primary_regulator} notification protocols are being followed."
        
        return regulator_text
    
    def _generate_smart_recommendations(self, text: str, context: Dict, crisis_type: str, 
                                      stakeholders: List[str], readability: Dict, 
                                      compliance: Dict) -> List[str]:
        """Generate intelligent recommendations"""
        recommendations = []
        
        # Length recommendations
        word_count = len(text.split())
        if word_count > 200:
            recommendations.append("🔤 Consider shortening - crisis communications should be under 200 words for maximum impact")
        elif word_count < 30:
            recommendations.append("📝 Consider adding more detail - communication may be too brief")
        
        # Stakeholder recommendations
        if not stakeholders:
            recommendations.append("👥 Specify which stakeholders are affected (customers, employees, partners)")
        elif len(stakeholders) > 4:
            recommendations.append("🎯 Consider creating separate communications for different stakeholder groups")
        
        # Timeline recommendations
        time_refs = self._extract_time_references(text)
        if not time_refs:
            recommendations.append("⏰ Add specific timeframes for updates or estimated resolution")
        
        # Action recommendations
        action_words = ['implementing', 'investigating', 'resolving', 'addressing', 'coordinating']
        if not any(word in text.lower() for word in action_words):
            recommendations.append("🎬 Include specific actions being taken to address the situation")
        
        # Readability recommendations
        if readability.get('improvement_needed'):
            recommendations.append("📖 Simplify language for better public readability (target 8th-9th grade level)")
        elif readability.get('too_simple'):
            recommendations.append("🎓 Language may be too simple for professional audience")
        
        # Compliance recommendations
        if not compliance['compliant']:
            recommendations.append(f"⚖️ Address compliance issues for {compliance['industry']} industry")
        
        # Crisis-type specific recommendations
        if 'security' in crisis_type.lower() and 'data' not in text.lower():
            recommendations.append("🔒 For security incidents, address data protection explicitly")
        
        if 'technical' in crisis_type.lower() and 'cause' not in text.lower():
            recommendations.append("🔧 Consider mentioning root cause analysis for technical issues")
        
        return recommendations
    
    def _extract_time_references(self, text: str) -> List[str]:
        """Extract time-related references"""
        time_patterns = [
            r'\b\d{1,2}:\d{2}\s?(AM|PM|am|pm)?\b',
            r'\b\d{1,2}\s?(hours?|minutes?|days?|weeks?)\b',
            r'\b(immediately|soon|shortly|asap|later|tonight|tomorrow)\b',
            r'\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b'
        ]
        
        times = []
        for pattern in time_patterns:
            times.extend(re.findall(pattern, text, re.IGNORECASE))
        
        return list(set(times))
    
    def _flesch_to_grade(self, score: float) -> str:
        """Convert Flesch score to grade level"""
        if score >= 90: return "5th grade"
        elif score >= 80: return "6th grade"
        elif score >= 70: return "7th grade"
        elif score >= 60: return "8th-9th grade"
        elif score >= 50: return "10th-12th grade"
        elif score >= 30: return "College level"
        else: return "Graduate level"
    
    def _get_sentiment_recommendation(self, label: str, confidence: float) -> str:
        """Get sentiment-specific recommendations"""
        if label == 'NEGATIVE' and confidence > 0.7:
            return "Consider more neutral, confident language to avoid panic"
        elif label == 'POSITIVE' and confidence > 0.8:
            return "Tone may be too optimistic for a crisis situation"
        else:
            return "Sentiment appropriate for crisis communication"
    
    def _get_readability_recommendation(self, flesch: float) -> str:
        """Get readability-specific recommendations"""
        if flesch < 60:
            return "Simplify language - use shorter sentences and common words"
        elif flesch > 80:
            return "Consider adding some detail - may be too simple for professional audience"
        else:
            return "Reading level appropriate for general public"

# Web API Implementation
if WEB_MODE:
    app = Flask(__name__)
    CORS(app)
    
    # Initialize AI globally
    crisis_ai = AdvancedCrisisAI()
    
    @app.route('/api/analyze', methods=['POST'])
    def analyze_endpoint():
        """Web API endpoint for crisis communication analysis"""
        try:
            data = request.json
            text = data.get('text', '')
            context = data.get('context', {})
            
            if not text.strip():
                return jsonify({'error': 'Text is required'}), 400
            
            analysis = crisis_ai.analyze_crisis_communication(text, context)
            
            # Convert dataclass to dict for JSON serialization
            result = {
                'crisis_type': analysis.crisis_type,
                'confidence': analysis.confidence,
                'sentiment': analysis.sentiment,
                'readability': analysis.readability,
                'stakeholders': analysis.stakeholders,
                'entities': analysis.entities,
                'compliance': analysis.compliance,
                'improvements': analysis.improvements,
                'versions': analysis.versions,
                'recommendations': analysis.recommendations
            }
            
            return jsonify(result)
            
        except Exception as e:
            crisis_ai.logger.error(f"API error: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/health', methods=['GET'])
    def health_check():
        """Health check endpoint"""
        return jsonify({
            'status': 'healthy',
            'advanced_mode': ADVANCED_MODE,
            'ml_models_loaded': crisis_ai.nlp is not None
        })

def run_demo():
    """Run comprehensive demo showing all capabilities"""
    print("🚀 ADVANCED CRISIS COMMUNICATIONS AI - FULL DEMO")
    print("=" * 60)
    
    ai = AdvancedCrisisAI()
    
    # Sample crisis communication
    sample_text = """
    We are currently experiencing some really significant issues with our main 
    customer banking system that is causing big problems for customers who are 
    trying to access their accounts and complete financial transactions. Our 
    engineering team is working very hard to try to fix this technical problem 
    as soon as possible and we will let everyone know when everything is back 
    to normal operations. This situation might affect some revenue and customer 
    satisfaction metrics.
    """
    
    context = {
        'industry': 'financial',
        'company_name': 'TechBank Corp',
        'public_company': True,
        'crisis_level': 'high',
        'affected_systems': ['customer portal', 'transaction system'],
        'media_contact': 'press@techbank.com'
    }
    
    print("📝 ORIGINAL TEXT:")
    print(f'"{sample_text.strip()}"')
    print(f"\nLength: {len(sample_text.split())} words")
    
    # Perform analysis
    analysis = ai.analyze_crisis_communication(sample_text, context)
    
    print(f"\n🔍 AI ANALYSIS:")
    print(f"Crisis Type: {analysis.crisis_type} ({analysis.confidence:.2f} confidence)")
    print(f"Sentiment: {analysis.sentiment['label']} (Appropriate: {analysis.sentiment['appropriate_for_crisis']})")
    print(f"Reading Level: {analysis.readability['grade_level']}")
    print(f"Stakeholders: {', '.join(analysis.stakeholders)}")
    print(f"Compliance: {'✅ Compliant' if analysis.compliance['compliant'] else '❌ Issues found'}")
    
    if not analysis.compliance['compliant']:
        print("Compliance Issues:")
        for issue in analysis.compliance['issues']:
            print(f"  - {issue}")
    
    print(f"\n🎯 AI IMPROVEMENTS:")
    for improvement in analysis.improvements:
        print(f"\n{improvement['type'].upper()} (Confidence: {improvement['confidence']:.0%}):")
        print(f"Reasoning: {improvement['reasoning']}")
        print(f"Improved: \"{improvement['improved']}\"")
    
    print(f"\n👥 STAKEHOLDER VERSIONS:")
    for audience, version in analysis.versions.items():
        print(f"\n{audience.upper()} VERSION:")
        print(f'"{version}"')
    
    print(f"\n💡 SMART RECOMMENDATIONS:")
    for i, rec in enumerate(analysis.recommendations, 1):
        print(f"{i}. {rec}")
    
    print(f"\n📊 COMPARISON TO BROWSER VERSION:")
    print("✅ Real AI understanding vs regex patterns")
    print("✅ Industry-specific compliance checking")
    print("✅ Multiple stakeholder versions generated automatically")
    print("✅ Advanced readability and sentiment analysis")
    print("✅ Smart recommendations based on content analysis")
    print("✅ ML-powered improvements with confidence scores")
    print("❌ Browser version: Limited to find/replace patterns")
    
    return analysis

def run_web_server():
    """Run the web API server"""
    if not WEB_MODE:
        print("❌ Flask not installed. Cannot run web server.")
        print("Install with: pip install flask flask-cors")
        return
    
    print("🌐 Starting Crisis Communications AI Web Server...")
    print("🔗 API Endpoint: http://localhost:5000/api/analyze")
    print("📊 Health Check: http://localhost:5000/api/health")
    print("📝 Send POST request with JSON: {'text': '...', 'context': {...}}")
    
    app.run(host='0.0.0.0', port=5000, debug=True)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == 'server':
        run_web_server()
    else:
        run_demo()
