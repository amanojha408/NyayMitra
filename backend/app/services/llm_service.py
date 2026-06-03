"""LLM Service for Legal Analysis"""

import logging
from typing import Optional, List, Dict, Any
from app.config import settings

logger = logging.getLogger(__name__)


class LLMService:
    """Service for integrating with LLMs for legal analysis"""
    
    def __init__(self):
        """Initialize LLM service"""
        self.provider = settings.LLM_PROVIDER
        self.model = settings.LLM_MODEL
        self.temperature = settings.LLM_TEMPERATURE
        self.max_tokens = settings.LLM_MAX_TOKENS
        self.client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize the appropriate LLM client"""
        try:
            if self.provider == "openai":
                from openai import OpenAI
                if not settings.OPENAI_API_KEY:
                    logger.warning("OPENAI_API_KEY not set. LLM features will not be available.")
                    self.client = None
                    return
                self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
                logger.info(f"Initialized OpenAI client with model {self.model}")
            elif self.provider == "claude":
                from anthropic import Anthropic
                if not settings.CLAUDE_API_KEY:
                    logger.warning("CLAUDE_API_KEY not set. LLM features will not be available.")
                    self.client = None
                    return
                self.client = Anthropic(api_key=settings.CLAUDE_API_KEY)
                logger.info(f"Initialized Anthropic client with model {self.model}")
        except Exception as e:
            logger.error(f"Failed to initialize LLM client: {e}")
            self.client = None
    
    async def analyze_dispute(
        self,
        description: str,
        language: str,
        state: str,
        category: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Analyze a legal dispute using LLM
        
        Args:
            description: Dispute description
            language: Language code
            state: Indian state
            category: Optional dispute category
        
        Returns:
            Analysis results including applicable laws and rights
        """
        try:
            if not self.client:
                logger.warning("LLM client not initialized. Returning mock analysis.")
                return self._get_mock_analysis(description, language, state, category)
            
            prompt = self._build_analysis_prompt(
                description,
                language,
                state,
                category
            )
            
            response = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            ) if self.provider == "claude" else self.client.chat.completions.create(
                model=self.model,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            # Parse response
            analysis = self._parse_analysis_response(response)
            return analysis
        except Exception as e:
            logger.error(f"LLM analysis error: {e}")
            return self._get_mock_analysis(description, language, state, category)
    
    def _build_analysis_prompt(
        self,
        description: str,
        language: str,
        state: str,
        category: Optional[str]
    ) -> str:
        """Build analysis prompt for LLM"""
        category_hint = f"Category: {category}\n" if category else ""
        
        prompt = f"""You are an expert Indian legal advisor specializing in helping common people understand their legal rights.

User's Problem (in {language}):
{description}

{category_hint}
Jurisdiction: {state}, India

Please analyze this legal dispute and provide:

1. **Case Type**: What type of case is this?
2. **Applicable Laws**: Which specific Indian laws, acts, and sections apply? (IPC, CPC, local state laws, labor laws, etc.)
3. **User's Rights**: What are the person's legal rights? Explain in simple, non-legal language.
4. **What They Can Do**:
   - Immediate steps (informal resolution)
   - Formal legal steps (complaint, petition)
   - Which court to approach
5. **Documents Needed**: What documents do they need to collect?
6. **Next Steps**: Action items in order of priority

Format your response in clear JSON with these exact keys: case_type, applicable_laws (array), rights_summary, immediate_steps (array), formal_steps (array), court_recommendation, documents_needed (array), priority_actions (array)

Be empathetic, clear, and practical. Avoid legal jargon."""
        
        return prompt
    
    def _parse_analysis_response(self, response: Any) -> Dict[str, Any]:
        """Parse LLM response into structured format"""
        try:
            import json
            
            # Extract text content from response
            if self.provider == "claude":
                content = response.content[0].text
            else:
                content = response.choices[0].message.content
            
            # Try to extract JSON from response
            json_start = content.find('{')
            json_end = content.rfind('}') + 1
            if json_start != -1 and json_end > json_start:
                json_str = content[json_start:json_end]
                analysis = json.loads(json_str)
            else:
                # Fallback if no JSON found
                analysis = {
                    "case_type": "Unknown",
                    "applicable_laws": [],
                    "rights_summary": content,
                    "immediate_steps": [],
                    "formal_steps": [],
                    "court_recommendation": "",
                    "documents_needed": [],
                    "priority_actions": []
                }
            
            return analysis
        except Exception as e:
            logger.error(f"Error parsing LLM response: {e}")
            raise
    
    async def simplify_legal_text(
        self,
        legal_text: str,
        language: str = "hi"
    ) -> str:
        """Simplify legal text into everyday language"""
        try:
            prompt = f"""Simplify this legal text into simple, everyday {language} language that a farmer or worker can understand:

{legal_text}

Make it:
- Short and simple
- No legal jargon
- Use examples if helpful
- Friendly and encouraging tone"""
            
            if self.provider == "claude":
                response = self.client.messages.create(
                    model=self.model,
                    max_tokens=self.max_tokens,
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.content[0].text
            else:
                response = self.client.chat.completions.create(
                    model=self.model,
                    max_tokens=self.max_tokens,
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Error simplifying legal text: {e}")
            raise
        prompt = f"""You are an expert Indian legal analyst. Analyze the following dispute:

Dispute Description: {description}
Language: {language}
State: {state}
Category: {category or 'Not specified'}

Please provide:
1. Case type (eviction, salary, property, etc.)
2. Applicable Indian laws and sections
3. Simple explanation of rights in {language}
4. Next steps for the person
5. Court jurisdiction recommendation

Format as JSON."""
        return prompt
    
    def _parse_analysis_response(self, response) -> Dict[str, Any]:
        """Parse LLM response into structured format"""
        try:
            # Extract text from response
            if self.provider == "claude":
                text = response.content[0].text
            else:
                text = response.choices[0].message.content
            
            # Parse JSON (simplified - in production, add robust parsing)
            import json
            return json.loads(text)
        except Exception as e:
            logger.error(f"Failed to parse LLM response: {e}")
            return {
                "error": "Failed to parse analysis",
                "raw_response": str(response)
            }
    
    def _get_mock_analysis(self, description: str, language: str, state: str, category: str) -> Dict[str, Any]:
        """Return mock analysis when LLM is not available"""
        return {
            "case_type": category or "General Dispute",
            "applicable_laws": [
                {
                    "section": "377-380",
                    "act": "Indian Penal Code (IPC)",
                    "description": "Theft, misappropriation of property",
                    "relevance_score": 0.85
                },
                {
                    "section": "21-22",
                    "act": "Rent Control Act",
                    "description": "Eviction procedure and tenant rights",
                    "relevance_score": 0.82
                }
            ],
            "rights_summary": "You have the right to fair trial, legal representation, and compensation. The court must follow due process.",
            "immediate_steps": [
                "Document the dispute with dates and witnesses",
                "Send a formal notice to the other party",
                "Keep copies of all communications"
            ],
            "formal_steps": [
                "File a case in the appropriate court",
                "Provide supporting evidence and documents",
                "Appear for scheduled hearings"
            ],
            "court_recommendation": f"District Court of {state}",
            "documents_needed": [
                "Identification proof (Aadhar/PAN)",
                "Proof of ownership or tenancy",
                "Correspondence with other party",
                "Supporting evidence"
            ],
            "priority_actions": [
                "Seek free legal aid from Legal Services Authority",
                "Document everything in writing",
                "Do not sign any documents without advice"
            ],
            "mock_data": True,
            "message": "This is demo analysis. Add OPENAI_API_KEY or CLAUDE_API_KEY in .env for real analysis."
        }
