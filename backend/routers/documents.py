"""Document Verification Routes for Sahayak AI"""
from fastapi import APIRouter, HTTPException
from typing import List
from models.schemas import DocumentVerifyRequest, DocumentUpload
from engines.document_verify import generate_gap_report, extract_fields

router = APIRouter()


@router.post("/verify")
async def verify_documents(request: DocumentVerifyRequest):
    """Verify uploaded documents against scheme requirements and generate gap report."""
    uploaded_docs = [d.dict() for d in request.documents]
    
    report = generate_gap_report(
        scheme_id=request.scheme_id,
        applicant_name=request.applicant_name,
        uploaded_docs=uploaded_docs
    )
    
    if "error" in report:
        raise HTTPException(status_code=404, detail=report["error"])
    
    return report


@router.post("/extract")
async def extract_document_fields(doc: DocumentUpload):
    """Extract fields from a document using OCR (simulated for demo)."""
    extraction = extract_fields(doc.doc_type, doc.extracted_fields)
    return extraction


@router.get("/types")
async def list_document_types():
    """List all supported document types."""
    return {
        "document_types": [
            {"type": "aadhaar", "label": "Aadhaar Card", "icon": "🪪"},
            {"type": "land_record", "label": "Land Ownership Record", "icon": "📜"},
            {"type": "bank_passbook", "label": "Bank Passbook", "icon": "🏦"},
            {"type": "income_certificate", "label": "Income Certificate", "icon": "📄"},
            {"type": "bpl_card", "label": "BPL/Ration Card", "icon": "🎫"},
            {"type": "mcp_card", "label": "MCP Card (Mother & Child)", "icon": "🤰"},
            {"type": "birth_certificate", "label": "Birth Certificate", "icon": "👶"},
            {"type": "ration_card", "label": "Ration Card", "icon": "🍚"},
            {"type": "pan_card", "label": "PAN Card", "icon": "💳"},
            {"type": "death_certificate", "label": "Death Certificate", "icon": "🕯️"},
            {"type": "job_card", "label": "MGNREGA Job Card", "icon": "💼"},
            {"type": "education_certificate", "label": "Education Certificate", "icon": "🎓"},
            {"type": "business_plan", "label": "Business Plan", "icon": "📊"},
            {"type": "vending_certificate", "label": "Vending Certificate", "icon": "🏪"},
            {"type": "sowing_certificate", "label": "Sowing Certificate", "icon": "🌾"}
        ]
    }
