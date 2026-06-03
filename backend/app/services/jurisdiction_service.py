"""Jurisdiction Service"""

import logging
from typing import Dict, Any, Optional, List
import json
import os

logger = logging.getLogger(__name__)


class JurisdictionService:
    """Service for handling Indian jurisdiction data"""
    
    def __init__(self):
        """Initialize jurisdiction service"""
        self.data_dir = os.path.join(
            os.path.dirname(__file__),
            "../../legal_corpus/jurisdiction"
        )
        self._load_jurisdiction_data()
    
    def _load_jurisdiction_data(self):
        """Load jurisdiction data from JSON files"""
        try:
            with open(os.path.join(self.data_dir, "courts.json")) as f:
                self.courts = json.load(f)
            with open(os.path.join(self.data_dir, "acts.json")) as f:
                self.acts = json.load(f)
            with open(os.path.join(self.data_dir, "sections.json")) as f:
                self.sections = json.load(f)
            logger.info("Jurisdiction data loaded successfully")
        except Exception as e:
            logger.warning(f"Could not load jurisdiction data: {e}")
            self.courts = {}
            self.acts = {}
            self.sections = {}
    
    async def get_applicable_jurisdiction(
        self,
        state: str,
        district: Optional[str],
        case_type: str
    ) -> Dict[str, Any]:
        """
        Get applicable court jurisdiction for a case
        
        Args:
            state: Indian state
            district: District name
            case_type: Type of case
        
        Returns:
            Jurisdiction information
        """
        try:
            return {
                "state": state,
                "district": district,
                "case_type": case_type,
                "court_hierarchy": [
                    {
                        "type": "District Court",
                        "jurisdiction": "Primary jurisdiction",
                        "appeal_to": "High Court"
                    },
                    {
                        "type": "High Court",
                        "jurisdiction": "Appellate jurisdiction",
                        "appeal_to": "Supreme Court"
                    }
                ]
            }
        except Exception as e:
            logger.error(f"Jurisdiction lookup error: {e}")
            raise
    
    async def get_applicable_acts(
        self,
        state: str,
        case_type: str
    ) -> List[Dict[str, Any]]:
        """
        Get applicable acts for a case type in a state
        
        Args:
            state: Indian state
            case_type: Type of case
        
        Returns:
            List of applicable acts and sections
        """
        try:
            applicable = []
            
            # General acts that apply pan-India
            if case_type == "eviction":
                applicable.extend([
                    {"act": "Rent Control Act", "sections": ["21", "22"]},
                    {"act": "CPC", "sections": ["113"]},
                ])
            elif case_type == "salary":
                applicable.extend([
                    {"act": "Payment of Wages Act", "sections": []},
                    {"act": "Minimum Wages Act", "sections": []},
                ])
            elif case_type == "property":
                applicable.extend([
                    {"act": "IPC", "sections": ["379", "380"]},
                    {"act": "Land Acquisition Act", "sections": []},
                ])
            
            return applicable
        except Exception as e:
            logger.error(f"Acts lookup error: {e}")
            raise
