"""Document Generation Routes"""

from fastapi import APIRouter, HTTPException, status, File, UploadFile
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
import logging
import uuid
import os
from app.services.document_service import DocumentService

router = APIRouter(prefix="/documents")
logger = logging.getLogger(__name__)

# Initialize document service
doc_service = DocumentService()


class DocumentRequest(BaseModel):
    """Document generation request"""
    case_id: str
    document_type: str  # legal_notice, complaint, appeal, etc.
    language: str = "hi"
    user_details: Dict[str, Any]
    case_details: Dict[str, Any]


class DocumentResponse(BaseModel):
    """Document generation response"""
    document_id: str
    case_id: str
    document_type: str
    status: str
    content_preview: str
    format: str = "pdf"
    filing_instructions: str


@router.post("/generate", response_model=DocumentResponse)
async def generate_document(request: DocumentRequest):
    """
    Generate legal documents for a case
    
    Args:
        request: Document generation request
    
    Returns:
        Generated document with filing instructions
    """
    try:
        document_id = str(uuid.uuid4())[:8]
        
        # Generate document
        doc_result = await doc_service.generate_document(
            document_type=request.document_type,
            language=request.language,
            user_details=request.user_details,
            case_details=request.case_details
        )
        
        # Get filing instructions
        filing_instructions = _get_filing_instructions(
            request.document_type,
            request.case_details.get("state", "Unknown")
        )
        
        return DocumentResponse(
            document_id=document_id,
            case_id=request.case_id,
            document_type=request.document_type,
            status="generated",
            content_preview=doc_result["content"][:500] + "...",
            format="pdf",
            filing_instructions=filing_instructions
        )
    except Exception as e:
        logger.error(f"Document generation error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Document generation failed"
        )


@router.get("/templates/{document_type}")
async def get_document_template(document_type: str, language: str = "hi"):
    """Get template for a document type"""
    try:
        templates = {
            "notice_eviction": {
                "title": "Legal Notice for Eviction",
                "fields": [
                    "tenant_name", "address", "landlord_name",
                    "reason_for_eviction", "notice_period"
                ]
            },
            "notice_salary": {
                "title": "Demand Letter for Unpaid Salary",
                "fields": [
                    "employee_name", "employer_name", "amount_owed",
                    "salary_period", "deadline_for_payment"
                ]
            },
            "complaint": {
                "title": "FIR/Complaint Form",
                "fields": [
                    "complainant_name", "respondent_name",
                    "incident_date", "detailed_account",
                    "witnesses", "supporting_evidence"
                ]
            }
        }
        
        template = templates.get(document_type, {})
        return {
            "document_type": document_type,
            "language": language,
            "template": template
        }
    except Exception as e:
        logger.error(f"Template fetch error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Template fetch failed"
        )


@router.post("/export-pdf")
async def export_to_pdf(
    case_id: str,
    content: str,
    document_type: str = "notice"
):
    """Export document to PDF"""
    try:
        document_id = str(uuid.uuid4())[:8]
        pdf_path = await doc_service.export_to_pdf(
            content=content,
            filename=f"{case_id}_{document_type}_{document_id}"
        )
        
        return {
            "status": "generated",
            "pdf_path": pdf_path,
            "document_id": document_id
        }
    except Exception as e:
        logger.error(f"PDF export error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="PDF export failed"
        )


@router.get("/filing-instructions/{document_type}/{state}")
async def get_filing_instructions(document_type: str, state: str):
    """Get filing instructions for a document"""
    instructions = _get_filing_instructions(document_type, state)
    return {
        "document_type": document_type,
        "state": state,
        "instructions": instructions
    }


def _get_filing_instructions(document_type: str, state: str) -> str:
    """Get filing instructions for a document type"""
    instructions_map = {
        "legal_notice": f"""
Filing Instructions for Legal Notice in {state}:
1. Prepare 2 copies of the notice
2. Include proof of service (send by registered post + email)
3. Keep dated acknowledgment receipt
4. Wait 30 days for response
5. If no response, file FIR/petition with court
6. Attach proof of notice and response (if any)
Court: District Court of {state}
Fee: ₹500-1000 (varies by state)
Timeline: 1-2 months for first hearing
        """,
        "complaint": f"""
Filing Instructions for FIR/Complaint in {state}:
1. Go to nearest Police Station
2. File FIR (First Information Report) - FREE
3. Get FIR copy (don't leave without it)
4. File online complaint: cybercrime.gov.in
5. For civil matters, file at District Court
6. Bring all supporting documents
7. Pay court filing fee
Court: District Court, {state}
Police: Local Police Station
Timeline: FIR same day, hearing within 2-3 days
        """,
        "demand_letter": f"""
Filing Instructions for Demand Letter in {state}:
1. Send via registered post (keep receipt)
2. Send via email if address known
3. Wait 15-30 days for response
4. If no payment, file recovery suit
5. Approach District Court
6. Mention original letter in petition
Court: District Court, {state}
Fee: Based on amount claimed
Timeline: 1-2 years for resolution
        """
    }
    
    return instructions_map.get(document_type, "Please contact nearest court for filing instructions.")


@router.post("/validate-document")
async def validate_document(
    document_type: str,
    user_details: Dict[str, Any],
    case_details: Dict[str, Any]
):
    """Validate document data before generation"""
    try:
        required_fields = {
            "legal_notice": ["sender_name", "recipient_name", "subject", "body"],
            "complaint": ["complainant_name", "respondent_name", "incident_date", "description"],
            "demand_letter": ["creditor_name", "debtor_name", "amount", "reason"]
        }
        
        required = required_fields.get(document_type, [])
        all_details = {**user_details, **case_details}
        
        missing_fields = [f for f in required if f not in all_details or not all_details[f]]
        
        return {
            "valid": len(missing_fields) == 0,
            "missing_fields": missing_fields,
            "message": "Document data is valid" if not missing_fields else f"Missing fields: {', '.join(missing_fields)}"
        }
    except Exception as e:
        logger.error(f"Document validation error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Validation failed"
        )


@router.get("/supported-documents")
async def get_supported_documents():
    """Get list of supported document types"""
    return {
        "supported_documents": [
            {
                "code": "legal_notice",
                "name": "Legal Notice",
                "description": "Formal notice before court filing",
                "use_cases": ["Eviction", "Salary recovery", "Property disputes"]
            },
            {
                "code": "complaint",
                "name": "FIR / Police Complaint",
                "description": "Criminal complaint to police",
                "use_cases": ["Harassment", "Theft", "Criminal threats"]
            },
            {
                "code": "demand_letter",
                "name": "Demand Letter",
                "description": "Demand for payment or action",
                "use_cases": ["Wage recovery", "Loan recovery", "Rent disputes"]
            },
            {
                "code": "petition",
                "name": "Court Petition",
                "description": "Civil suit filing documents",
                "use_cases": ["Property disputes", "Contract breaches", "Debt recovery"]
            },
            {
                "code": "bail_application",
                "name": "Bail Application",
                "description": "Application for bail in criminal cases",
                "use_cases": ["Criminal cases"]
            }
        ]
    }


@router.get("/templates")
async def get_templates():
    """Get available document templates"""
    return {
        "templates": [
            {
                "code": "notice_eviction",
                "name": "Eviction Notice",
                "format": "Legal Notice Format"
            },
            {
                "code": "notice_salary",
                "name": "Salary Recovery Notice",
                "format": "Demand Notice"
            },
            {
                "code": "complaint",
                "name": "Court Complaint",
                "format": "Civil/Criminal Complaint"
            },
            {
                "code": "appeal",
                "name": "Appeal Petition",
                "format": "Appellate Petition"
            }
        ]
    }


@router.get("/{document_id}")
async def get_document(document_id: str):
    """Get a previously generated document"""
    return {
        "document_id": document_id,
        "message": "Document retrieval endpoint ready"
    }


@router.delete("/{document_id}")
async def delete_document(document_id: str):
    """Delete a document"""
    return {
        "document_id": document_id,
        "status": "deleted"
    }
