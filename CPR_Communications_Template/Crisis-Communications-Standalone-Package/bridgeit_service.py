#!/usr/bin/env python3
"""
BridgeIT LLM Service

Cisco BridgeIT Chat Completion API client with OAuth2 authentication,
automatic token refresh, and OpenAI-compatible interface.
"""

import os
import time
import json
import base64
import requests
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BridgeITAuthError(Exception):
    """Authentication related errors"""
    pass

class BridgeITAPIError(Exception):
    """API request related errors"""
    pass

class BridgeITTokenManager:
    """Handles OAuth2 token generation and refresh for BridgeIT API"""
    
    def __init__(self, client_id: str, client_secret: str):
        self.client_id = client_id
        self.client_secret = client_secret
        self.token_url = "https://id.cisco.com/oauth2/default/v1/token"
        self.access_token = None
        self.token_expires_at = None
        self.token_buffer_minutes = 5  # Refresh token 5 minutes before expiry
        
    def _encode_credentials(self) -> str:
        """Base64 encode client credentials"""
        credentials = f"{self.client_id}:{self.client_secret}"
        return base64.b64encode(credentials.encode('utf-8')).decode('utf-8')
    
    def _request_token(self) -> Dict[str, Any]:
        """Request new access token from OAuth2 endpoint"""
        try:
            headers = {
                "Accept": "*/*",
                "Content-Type": "application/x-www-form-urlencoded",
                "Authorization": f"Basic {self._encode_credentials()}"
            }
            
            payload = "grant_type=client_credentials"
            
            logger.info("Requesting new access token...")
            response = requests.post(
                self.token_url,
                headers=headers,
                data=payload,
                timeout=30
            )
            
            if response.status_code != 200:
                raise BridgeITAuthError(
                    f"Token request failed: {response.status_code} - {response.text}"
                )
            
            token_data = response.json()
            
            if 'access_token' not in token_data:
                raise BridgeITAuthError(
                    f"No access token in response: {token_data}"
                )
            
            logger.info("Successfully obtained new access token")
            return token_data
            
        except requests.RequestException as e:
            raise BridgeITAuthError(f"Token request failed: {str(e)}")
        except json.JSONDecodeError as e:
            raise BridgeITAuthError(f"Invalid JSON response: {str(e)}")
    
    def get_valid_token(self) -> str:
        """Get a valid access token, refreshing if necessary"""
        now = datetime.now()
        
        # Check if we need a new token
        if (self.access_token is None or 
            self.token_expires_at is None or 
            now >= self.token_expires_at - timedelta(minutes=self.token_buffer_minutes)):
            
            token_data = self._request_token()
            self.access_token = token_data['access_token']
            
            # Token expires in 1 hour (3600 seconds) according to docs
            expires_in = token_data.get('expires_in', 3600)
            self.token_expires_at = now + timedelta(seconds=expires_in)
            
            logger.info(f"Token will expire at: {self.token_expires_at}")
        
        return self.access_token

class BridgeITLLMService:
    """BridgeIT LLM service with chat completion functionality"""
    
    SUPPORTED_MODELS = {
        'gpt-4.1':'2025-01-01-preview',
        'gpt-4o': '2025-01-01-preview',
        'gpt-4o-mini': '2025-01-01-preview'
    }
    
    def __init__(self, client_id: Optional[str] = None, client_secret: Optional[str] = None, appkey: Optional[str] = None):
        # Get credentials from environment if not provided
        self.client_id = client_id or os.getenv('BRIDGEIT_CLIENT_ID')
        self.client_secret = client_secret or os.getenv('BRIDGEIT_CLIENT_SECRET')
        self.appkey = appkey or os.getenv('BRIDGEIT_APP_KEY')
        
        # Check for placeholder values that should be treated as missing
        placeholder_values = [
            'your_client_id_here',
            'your_client_secret_here', 
            'your_app_key_here',
            'placeholder',
            'change_me',
            'replace_me'
        ]
        
        # If any credential is missing or is a placeholder, treat as unconfigured
        if (not all([self.client_id, self.client_secret, self.appkey]) or
            any(cred in placeholder_values for cred in [self.client_id, self.client_secret, self.appkey] if cred)):
            logger.warning(
                "Missing or placeholder BridgeIT credentials. Set BRIDGEIT_CLIENT_ID, "
                "BRIDGEIT_CLIENT_SECRET, and BRIDGEIT_APP_KEY environment variables."
            )
            self.token_manager = None
        else:
            # At this point we know all credentials are valid strings
            self.token_manager = BridgeITTokenManager(str(self.client_id), str(self.client_secret))
        
        self.base_url = "https://chat-ai.cisco.com/openai/deployments"
        self.default_model = "gpt-4.1"
        self.request_timeout = 60
        
    def _build_endpoint_url(self, model: str) -> str:
        """Build the complete endpoint URL for a model"""
        api_version = self.SUPPORTED_MODELS.get(model, '2024-12-01-preview')
        
        if model not in self.SUPPORTED_MODELS:
            logger.warning(f"Model {model} not in supported list, using default API version")
        
        # Include API version in the URL
        return f"{self.base_url}/{model}/chat/completions?api-version={api_version}"
    
    def _prepare_messages(self, prompt: str, system_message: Optional[str] = None) -> List[Dict[str, str]]:
        """Prepare messages array for API request"""
        messages = []
        
        # Validate prompt
        if not prompt or not prompt.strip():
            logger.error(f"Empty prompt in _prepare_messages: '{prompt}'")
            raise ValueError("Prompt cannot be empty or None")
        
        logger.debug(f"Preparing messages - prompt type: {type(prompt)}, system_message type: {type(system_message)}")
        logger.debug(f"Prompt content: '{prompt[:100]}...' (length: {len(prompt)})")
        
        # Add system message if provided
        if system_message and system_message.strip():
            messages.append({
                "role": "system",
                "content": system_message.strip()
            })
            logger.debug(f"Added system message (length: {len(system_message.strip())})")
        
        # Add user message
        messages.append({
            "role": "user", 
            "content": prompt.strip()
        })
        logger.debug(f"Added user message: '{prompt.strip()}'")
        
        logger.debug(f"Prepared {len(messages)} messages")
        return messages

    def _prepare_messages_with_history(self, prompt: str, system_message: Optional[str] = None, conversation_history: Optional[List[Dict[str, str]]] = None) -> List[Dict[str, str]]:
        """Prepare messages array with conversation history for API request"""
        messages = []
        
        # Validate prompt
        if not prompt or not prompt.strip():
            logger.error(f"Empty prompt in _prepare_messages_with_history: '{prompt}'")
            raise ValueError("Prompt cannot be empty or None")
        
        # Add system message if provided
        if system_message and system_message.strip():
            messages.append({
                "role": "system",
                "content": system_message.strip()
            })
            logger.debug(f"Added system message (length: {len(system_message.strip())})")
        
        # Add conversation history if provided (limit to last 10 messages to avoid token limits)
        if conversation_history:
            # Take last 10 messages to keep context manageable
            recent_history = conversation_history[-10:] if len(conversation_history) > 10 else conversation_history
            for msg in recent_history:
                if msg.get('role') in ['user', 'assistant'] and msg.get('content'):
                    messages.append({
                        "role": msg['role'],
                        "content": msg['content'].strip()
                    })
            logger.debug(f"Added {len(recent_history)} messages from conversation history")
        
        # Add current user message
        messages.append({
            "role": "user", 
            "content": prompt.strip()
        })
        logger.debug(f"Added current user message: '{prompt.strip()}'")
        
        logger.debug(f"Prepared {len(messages)} total messages")
        return messages
        
        # Validate messages before returning
        if not messages:
            logger.error("No messages prepared!")
            raise ValueError("No messages were prepared")
            
        for i, msg in enumerate(messages):
            if not isinstance(msg.get('content'), str):
                logger.error(f"Message {i} content is not a string: {type(msg.get('content'))}")
                raise ValueError(f"Message {i} content must be a string")
        
        return messages
    
    def _prepare_user_object(self, session_id: Optional[str] = None) -> str:
        """Prepare user JSON object with appkey"""
        # Clean the appkey to remove any escape characters or whitespace
        clean_appkey = self.appkey.strip().replace('\x1b', '').replace('\u001b', '') if self.appkey else ''
        
        user_data = {
            "appkey": clean_appkey
        }
        
        # Temporarily disable session_id due to API compatibility issues
        # if session_id:
        #     user_data["session_id"] = session_id
            
        return json.dumps(user_data)
    
    def is_configured(self) -> bool:
        """Check if the service is properly configured"""
        return self.token_manager is not None
    
    def chat_completion(self, 
                       messages: List[Dict[str, str]], 
                       model: Optional[str] = None,
                       max_tokens: Optional[int] = None,
                       temperature: float = 0.7,
                       session_id: Optional[str] = None,
                       stop: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Send chat completion request to BridgeIT API
        
        Args:
            messages: List of message objects with role and content
            model: Model name (default: gpt-4.1)
            max_tokens: Maximum tokens in response
            temperature: Response randomness (0-1)
            session_id: Optional session identifier
            stop: Stop sequences
            
        Returns:
            API response dictionary
        """
        if not self.is_configured():
            raise BridgeITAuthError("BridgeIT service not configured")
            
        model = model or self.default_model
        stop = stop or ["<|im_end|>"]
        
        try:
            # Get valid access token
            if self.token_manager is None:
                raise BridgeITAuthError("BridgeIT service not configured")
            access_token = self.token_manager.get_valid_token()
            
            # Prepare request
            url = self._build_endpoint_url(model)
            
            headers = {
                "Content-Type": "application/json",
                "Accept": "application/json",
                "api-key": access_token
            }
            
            payload = {
                "messages": messages,
                "user": self._prepare_user_object(session_id),
                "stop": stop
            }
            
            # Add optional parameters
            if max_tokens:
                payload["max_tokens"] = max_tokens
            if temperature is not None:
                payload["temperature"] = temperature
            
            logger.info(f"Sending request to {model} model...")
            logger.debug(f"Request payload: {json.dumps(payload, indent=2)}")
            
            # Make API request
            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=self.request_timeout
            )
            
            if response.status_code != 200:
                raise BridgeITAPIError(
                    f"API request failed: {response.status_code} - {response.text}"
                )
            
            result = response.json()
            logger.info("Successfully received response from BridgeIT API")
            
            return result
            
        except requests.RequestException as e:
            raise BridgeITAPIError(f"Request failed: {str(e)}")
        except json.JSONDecodeError as e:
            raise BridgeITAPIError(f"Invalid JSON response: {str(e)}")
    
    def generate_response(self, 
                         prompt: str,
                         system_message: Optional[str] = None,
                         conversation_history: Optional[List[Dict[str, str]]] = None,
                         model: Optional[str] = None,
                         max_tokens: Optional[int] = None,
                         temperature: float = 0.7,
                         session_id: Optional[str] = None) -> str:
        """
        Generate a text response from a prompt (simplified interface)
        
        Args:
            prompt: User prompt text
            system_message: Optional system message
            conversation_history: Optional list of previous conversation messages
            model: Model name
            max_tokens: Maximum response tokens
            temperature: Response randomness
            session_id: Optional session ID
            
        Returns:
            Generated response text
        """
        try:
            if not self.is_configured():
                # Return demo mode response when not configured
                return self._generate_demo_response(prompt, system_message)
            
            # Validate prompt
            if not prompt or not prompt.strip():
                logger.error("Empty or None prompt provided to generate_response")
                return "Error: No message content provided"
            
            logger.debug(f"generate_response called with prompt='{prompt}', system_message length={len(system_message) if system_message else 0}")
                
            messages = self._prepare_messages_with_history(prompt, system_message, conversation_history)
            
            result = self.chat_completion(
                messages=messages,
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                session_id=session_id
            )
            
            # Extract content from response
            if 'choices' in result and len(result['choices']) > 0:
                content = result['choices'][0]['message']['content']
                return content.strip()
            else:
                raise BridgeITAPIError("No response content in API result")
                
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            return f"Error: {str(e)}"
    
    def _generate_demo_response(self, prompt: str, system_message: Optional[str] = None) -> str:
        """Generate a demo response when BridgeIT is not configured"""
        demo_responses = [
            "I'm running in demo mode since BridgeIT credentials are not configured. Please set up your credentials to use the actual BridgeIT API.",
            "Demo mode: This is a sample response. To use the real BridgeIT LLM, please configure your API credentials.",
            "BridgeIT Demo: I can see your message, but I'm not connected to the actual BridgeIT service. Please run 'python setup_credentials.py' to configure the API.",
            "Demo response: The BridgeIT service is not configured. Your message was received, but this is just a placeholder response.",
        ]
        
        # Simple response based on prompt content
        if "hello" in prompt.lower() or "hi" in prompt.lower():
            return "Hello! I'm running in demo mode. Please configure your BridgeIT credentials to use the actual AI service."
        elif "test" in prompt.lower():
            return "Demo mode test successful! To connect to the real BridgeIT service, please set your API credentials."
        elif "help" in prompt.lower():
            return "Demo mode help: Run 'python setup_credentials.py' to configure your BridgeIT API credentials, then restart the application."
        else:
            # Use a rotating demo response
            import random
            return random.choice(demo_responses)

    def test_connection(self) -> Dict[str, Any]:
        """Test the BridgeIT API connection"""
        try:
            if not self.is_configured():
                return {
                    'success': False,
                    'error': 'BridgeIT service not configured',
                    'demo_mode': True
                }
                
            start_time = time.time()
            
            response = self.generate_response(
                prompt="Hello! Please respond with 'BridgeIT connection successful'.",
                max_tokens=50,
                temperature=0.1
            )
            
            end_time = time.time()
            
            # Check if this was a real response or demo mode
            if "demo mode" in response.lower() or "not configured" in response.lower():
                return {
                    'success': False,
                    'error': 'BridgeIT service not configured',
                    'demo_mode': True,
                    'response': response
                }
            
            return {
                'success': True,
                'response_time': round(end_time - start_time, 2),
                'response': response,
                'model': self.default_model
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'demo_mode': not self.is_configured()
            }

class BridgeITChatModel:
    """OpenAI-compatible interface for BridgeIT LLM"""
    
    def __init__(self, model: str = "gpt-4.1", **kwargs):
        self.llm_service = BridgeITLLMService()
        self.model = model
        self.default_params = kwargs
    
    def generate_response(self, prompt: str, **kwargs) -> str:
        """Generate response using BridgeIT LLM"""
        # Merge default params with call-specific params
        params = {**self.default_params, **kwargs}
        params['model'] = self.model
        
        return self.llm_service.generate_response(prompt, **params)
    
    def invoke(self, prompt: str, **kwargs) -> str:
        """LangChain-style invoke method"""
        return self.generate_response(prompt, **kwargs)

# Factory function for easy usage
def create_bridgeit_llm(model: str = "gpt-4.1", **kwargs) -> BridgeITChatModel:
    """Create a BridgeIT LLM instance"""
    return BridgeITChatModel(model=model, **kwargs)
