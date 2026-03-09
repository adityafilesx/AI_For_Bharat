"""CSC Operator Routes for Sahayak AI"""
from fastapi import APIRouter, HTTPException
from typing import List, Optional
from pydantic import BaseModel
from engines.eligibility import check_all_schemes, load_schemes, batch_check
from engines.document_verify import generate_gap_report
from routers.beneficiaries import BENEFICIARIES
from datetime import datetime
import random

router = APIRouter()

# In-memory application tracking
APPLICATIONS = []


class BatchProcessRequest(BaseModel):
    beneficiary_ids: List[str]
    scheme_ids: Optional[List[str]] = None


class ApplicationSubmit(BaseModel):
    beneficiary_id: str
    scheme_id: str
    status: str = "submitted"
    notes: Optional[str] = None


@router.get("/dashboard")
async def get_dashboard_stats():
    """Get CSC operator dashboard statistics."""
    total = len(BENEFICIARIES)
    submitted = len([a for a in APPLICATIONS if a['status'] == 'submitted'])
    approved = len([a for a in APPLICATIONS if a['status'] == 'approved'])
    pending = len([a for a in APPLICATIONS if a['status'] == 'pending'])
    rejected = len([a for a in APPLICATIONS if a['status'] == 'rejected'])
    
    # Add some demo stats
    return {
        "total_beneficiaries": total,
        "applications_submitted": submitted + 47,
        "applications_approved": approved + 32,
        "applications_pending": pending + 8,
        "applications_rejected": rejected + 7,
        "schemes_processed": 15,
        "today_processed": random.randint(3, 8),
        "alerts_sent": random.randint(12, 25),
        "monthly_trend": [
            {"month": "Oct", "submitted": 28, "approved": 20},
            {"month": "Nov", "submitted": 35, "approved": 25},
            {"month": "Dec", "submitted": 42, "approved": 31},
            {"month": "Jan", "submitted": 38, "approved": 28},
            {"month": "Feb", "submitted": 45, "approved": 35},
            {"month": "Mar", "submitted": 47, "approved": 32}
        ],
        "scheme_distribution": [
            {"scheme": "PM-Kisan", "count": 15, "color": "#FF6B35"},
            {"scheme": "MGNREGA", "count": 12, "color": "#2EC4B6"},
            {"scheme": "Ayushman Bharat", "count": 8, "color": "#E71D36"},
            {"scheme": "PM Ujjwala", "count": 6, "color": "#FF9F1C"},
            {"scheme": "PM Awas", "count": 4, "color": "#7B2D8E"},
            {"scheme": "Others", "count": 2, "color": "#3D5A80"}
        ]
    }


@router.post("/batch-process")
async def batch_process(request: BatchProcessRequest):
    """Run batch eligibility check for multiple beneficiaries (camp mode)."""
    profiles = []
    for bid in request.beneficiary_ids:
        profile = BENEFICIARIES.get(bid)
        if profile:
            profiles.append(profile)
    
    if not profiles:
        raise HTTPException(status_code=404, detail="No valid beneficiary profiles found")
    
    results = batch_check(profiles, request.scheme_ids)
    
    total_eligible = sum(r['eligible_count'] for r in results)
    
    return {
        "batch_id": f"BATCH{datetime.now().strftime('%Y%m%d%H%M%S')}",
        "total_profiles": len(profiles),
        "total_eligible_matches": total_eligible,
        "processed_at": datetime.now().isoformat(),
        "results": results,
        "sync_status": "completed"
    }


@router.post("/submit-application")
async def submit_application(app: ApplicationSubmit):
    """Submit a scheme application for a beneficiary."""
    profile = BENEFICIARIES.get(app.beneficiary_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Beneficiary not found")
    
    application = {
        "id": f"APP{len(APPLICATIONS)+1:04d}",
        "beneficiary_id": app.beneficiary_id,
        "beneficiary_name": profile.get('name', ''),
        "scheme_id": app.scheme_id,
        "status": app.status,
        "notes": app.notes,
        "submitted_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }
    APPLICATIONS.append(application)
    
    return application


@router.get("/applications")
async def list_applications():
    """List all submitted applications."""
    return {
        "total": len(APPLICATIONS),
        "applications": APPLICATIONS
    }


@router.post("/generate-checklist")
async def generate_checklist(beneficiary_id: str, scheme_id: str):
    """Generate a printable document checklist for a beneficiary-scheme combination."""
    profile = BENEFICIARIES.get(beneficiary_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Beneficiary not found")
    
    schemes = load_schemes()
    scheme = next((s for s in schemes if s['scheme_id'] == scheme_id), None)
    if not scheme:
        raise HTTPException(status_code=404, detail="Scheme not found")
    
    docs = scheme.get('required_documents', [])
    
    checklist = {
        "title": f"Document Checklist - {scheme['name']}",
        "beneficiary": profile.get('name', ''),
        "scheme": scheme['name'],
        "date": datetime.now().strftime("%d/%m/%Y"),
        "documents": [
            {
                "sl_no": i + 1,
                "document": d.get('label', d.get('doc_type', '')),
                "mandatory": d.get('mandatory', True),
                "fields_required": d.get('field_checks', []),
                "status": "☐ Not submitted"
            }
            for i, d in enumerate(docs)
        ],
        "notes": "Please bring original documents along with photocopies. Ensure all names match across documents.",
        "csc_centre": "CSC Centre, Block Office"
    }
    
    return checklist
