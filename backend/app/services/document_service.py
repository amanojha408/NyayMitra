"""Document Generation Service"""

import logging
from typing import Dict, Any, Optional
from jinja2 import Template, Environment, FileSystemLoader
import os

logger = logging.getLogger(__name__)


class DocumentService:
    """Service for generating legal documents"""
    
    def __init__(self):
        """Initialize document service"""
        self.template_dir = os.path.join(
            os.path.dirname(__file__),
            "../../legal_corpus/templates"
        )
        self.env = Environment(loader=FileSystemLoader(self.template_dir))
    
    async def generate_document(
        self,
        document_type: str,
        language: str,
        user_details: Dict[str, Any],
        case_details: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Generate a legal document
        
        Args:
            document_type: Type of document
            language: Language for document
            user_details: User/party information
            case_details: Case details
        
        Returns:
            Generated document content and metadata
        """
        try:
            template_file = self._get_template_file(document_type, language)
            template = self.env.get_template(template_file)
            
            # Render template with data
            context = {
                **user_details,
                **case_details,
                "language": language
            }
            
            document_content = template.render(**context)
            
            return {
                "status": "generated",
                "document_type": document_type,
                "language": language,
                "content": document_content,
                "template": template_file
            }
        except Exception as e:
            logger.error(f"Document generation error: {e}")
            raise
    
    def _get_template_file(self, document_type: str, language: str) -> str:
        """Get appropriate template file"""
        template_map = {
            "notice_eviction": "notice_eviction.md",
            "notice_salary": "notice_salary.md",
            "notice_property": "notice_property.md",
            "complaint": "complaint_template.md"
        }
        return template_map.get(document_type, "complaint_template.md")
    
    async def export_to_pdf(
        self,
        content: str,
        filename: str
    ) -> str:
        """Export document to PDF"""
        try:
            from reportlab.lib.pagesizes import letter
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
            from reportlab.lib.styles import getSampleStyleSheet
            
            # Create PDF
            pdf_path = f"/tmp/{filename}.pdf"
            doc = SimpleDocTemplate(pdf_path, pagesize=letter)
            styles = getSampleStyleSheet()
            
            elements = []
            for line in content.split('\n'):
                if line.strip():
                    elements.append(Paragraph(line, styles['Normal']))
                elements.append(Spacer(1, 12))
            
            doc.build(elements)
            return pdf_path
        except Exception as e:
            logger.error(f"PDF export error: {e}")
            raise
