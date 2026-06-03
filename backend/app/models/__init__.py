"""Database Models"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


class User(BaseModel):
    """User model"""
    id: str
    name: str
    phone: str
    language: str
    state: str
    district: Optional[str] = None
    created_at: datetime = datetime.now()


class Case(BaseModel):
    """Case model"""
    id: str
    user_id: str
    case_type: str
    description: str
    state: str
    district: Optional[str] = None
    status: str = "pending"
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()


class Document(BaseModel):
    """Document model"""
    id: str
    case_id: str
    document_type: str
    title: str
    content: str
    language: str
    format: str = "pdf"
    created_at: datetime = datetime.now()
    status: str = "generated"


class Analysis(BaseModel):
    """Legal analysis model"""
    id: str
    case_id: str
    case_type: str
    applicable_laws: List[str]
    rights_summary: str
    next_steps: List[str]
    jurisdiction: dict
    created_at: datetime = datetime.now()
