"""Legal Analysis Routes"""

from fastapi import APIRouter, HTTPException, status, Body, Depends
from pydantic import BaseModel
from typing import Optional, List
import logging
import uuid
from app.services.llm_service import LLMService
from app.services.jurisdiction_service import JurisdictionService

router = APIRouter(prefix="/analysis")
logger = logging.getLogger(__name__)

# Initialize services
llm_service = LLMService()
jurisdiction_service = JurisdictionService()


class DisputeInput(BaseModel):
    """Input model for legal analysis"""
    description: str
    language: str = "hi"
    state: str
    district: Optional[str] = None
    category: Optional[str] = None  # eviction, salary, property, etc.


class LawReference(BaseModel):
    """Legal reference"""
    section: str
    act: str
    description: str
    relevance_score: float


class AnalysisResponse(BaseModel):
    """Analysis response"""
    case_id: str
    case_type: str
    jurisdiction: dict
    applicable_laws: List[LawReference]
    rights_summary: str
    next_steps: List[str]
    severity: str


@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_dispute(dispute: DisputeInput):
    """
    Analyze a legal dispute and identify applicable laws
    
    Args:
        dispute: Dispute details
    
    Returns:
        Legal analysis with applicable laws and rights
    """
    try:
        # Generate unique case ID
        case_id = str(uuid.uuid4())[:8]
        
        # Get jurisdiction information
        jurisdiction = await jurisdiction_service.get_applicable_jurisdiction(
            state=dispute.state,
            district=dispute.district,
            case_type=dispute.category or "general"
        )
        
        # Get applicable acts
        applicable_acts = await jurisdiction_service.get_applicable_acts(
            state=dispute.state,
            case_type=dispute.category or "general"
        )
        
        # Use LLM for detailed analysis
        analysis = await llm_service.analyze_dispute(
            description=dispute.description,
            language=dispute.language,
            state=dispute.state,
            category=dispute.category
        )
        
        # Convert acts to LawReference format
        laws = [
            LawReference(
                section=act.get("sections", ["General"])[0],
                act=act.get("act", ""),
                description=f"Applicable section under {act.get('act', '')}",
                relevance_score=0.85
            )
            for act in applicable_acts[:5]
        ]
        
        return AnalysisResponse(
            case_id=case_id,
            case_type=analysis.get("case_type", "general"),
            jurisdiction=jurisdiction,
            applicable_laws=laws,
            rights_summary=analysis.get("rights_summary", ""),
            next_steps=analysis.get("priority_actions", []),
            severity="high" if "eviction" in dispute.category.lower() else "medium"
        )
    except Exception as e:
        logger.error(f"Analysis error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Analysis failed"
        )


@router.get("/dispute-types")
async def get_dispute_types():
    """Get supported dispute types"""
    return {
        "dispute_types": [
            {
                "code": "eviction",
                "name": "Tenant Eviction",
                "description": "Illegal eviction or rent disputes",
                "icon": "🏘️"
            },
            {
                "code": "salary",
                "name": "Unpaid Salary",
                "description": "Labor disputes and wage recovery",
                "icon": "💰"
            },
            {
                "code": "property",
                "name": "Property Dispute",
                "description": "Land grabbing or boundary disputes",
                "icon": "🏠"
            },
            {
                "code": "consumer",
                "name": "Consumer Issues",
                "description": "Defective goods or services",
                "icon": "🛒"
            },
            {
                "code": "harassment",
                "name": "Criminal Harassment",
                "description": "Threats, abuse, or harassment",
                "icon": "⚠️"
            },
            {
                "code": "dowry",
                "name": "Dowry Issues",
                "description": "Dowry-related disputes",
                "icon": "💍"
            },
            {
                "code": "domestic",
                "name": "Domestic Violence",
                "description": "Family violence and protection",
                "icon": "🆘"
            },
            {
                "code": "education",
                "name": "Education Rights",
                "description": "School and college issues",
                "icon": "📚"
            }
        ]
    }


@router.get("/courts/{state}")
async def get_courts_by_state(state: str):
    """Get court hierarchy for a state"""
    return {
        "state": state,
        "courts": [
            {
                "type": "Gram Panchayat / Mukhiya",
                "jurisdiction": "First point of contact for disputes",
                "contact": "Local village office",
                "fee": 0,
                "time": "1-2 weeks"
            },
            {
                "type": "Lok Adalat",
                "jurisdiction": "Minor disputes up to ₹10 lakhs (free mediation)",
                "contact": "District Court",
                "fee": 0,
                "time": "1-3 months"
            },
            {
                "type": "District Court (Civil Side)",
                "jurisdiction": "Civil matters",
                "contact": f"{state} District Court",
                "fee": "₹500-2000",
                "time": "2-3 years"
            },
            {
                "type": "District Court (Criminal Side)",
                "jurisdiction": "Criminal matters",
                "contact": f"{state} District Court",
                "fee": "₹500-1000",
                "time": "2-5 years"
            },
            {
                "type": "High Court",
                "jurisdiction": "Appeals and constitutional matters",
                "contact": f"{state} High Court",
                "fee": "₹2000-10000",
                "time": "3-7 years"
            }
        ]
    }


@router.post("/transcript-analysis")
async def analyze_from_transcript(
    transcription: str = Body(..., embed=True),
    language: str = Body("hi", embed=True),
    state: str = Body(..., embed=True),
    district: Optional[str] = Body(None, embed=True)
):
    """
    Analyze a legal dispute from transcribed text
    
    Args:
        transcription: Transcribed speech/text
        language: Language of transcription
        state: State/jurisdiction
        district: District/jurisdiction
    
    Returns:
        Legal analysis
    """
    try:
        dispute = DisputeInput(
            description=transcription,
            language=language,
            state=state,
            district=district
        )
        return await analyze_dispute(dispute)
    except Exception as e:
        logger.error(f"Transcript analysis error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Transcript analysis failed"
        )


@router.get("/laws/{state}/{case_type}")
async def get_applicable_laws(state: str, case_type: str):
    """Get applicable laws for a case type in a state"""
    try:
        acts = await jurisdiction_service.get_applicable_acts(state, case_type)
        return {
            "state": state,
            "case_type": case_type,
            "applicable_acts": acts
        }
    except Exception as e:
        logger.error(f"Laws lookup error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Laws lookup failed"
        )
