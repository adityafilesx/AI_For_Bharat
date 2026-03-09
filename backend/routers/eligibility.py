"""Eligibility Routes for Sahayak AI"""
from fastapi import APIRouter, HTTPException
from typing import Optional, List
from models.schemas import BeneficiaryProfile, EligibilityRequest, BatchEligibilityRequest
from engines.eligibility import check_all_schemes, batch_check, load_schemes, check_eligibility

router = APIRouter()


@router.post("/check")
async def check_eligibility_endpoint(request: EligibilityRequest):
    """Check eligibility for a single profile against all or specific schemes."""
    profile = request.profile.dict()
    
    if request.scheme_id:
        schemes = load_schemes()
        scheme = next((s for s in schemes if s['scheme_id'] == request.scheme_id), None)
        if not scheme:
            raise HTTPException(status_code=404, detail=f"Scheme '{request.scheme_id}' not found")
        result = check_eligibility(profile, scheme)
        return {"results": [result]}
    
    results = check_all_schemes(profile)
    eligible_count = sum(1 for r in results if r['eligible'])
    
    return {
        "profile_name": profile.get('name', 'Unknown'),
        "total_schemes": len(results),
        "eligible_count": eligible_count,
        "ineligible_count": len(results) - eligible_count,
        "results": results
    }


@router.post("/batch")
async def batch_eligibility_endpoint(request: BatchEligibilityRequest):
    """Batch eligibility check for multiple profiles."""
    profiles = [p.dict() for p in request.profiles]
    results = batch_check(profiles, request.scheme_ids)
    
    total_eligible = sum(r['eligible_count'] for r in results)
    
    return {
        "total_profiles": len(profiles),
        "total_eligible_matches": total_eligible,
        "results": results
    }


@router.post("/quick-check")
async def quick_check(profile: BeneficiaryProfile):
    """Quick eligibility check — returns only eligible schemes."""
    profile_dict = profile.dict()
    results = check_all_schemes(profile_dict)
    eligible = [r for r in results if r['eligible']]
    
    return {
        "profile_name": profile_dict.get('name', 'Unknown'),
        "eligible_count": len(eligible),
        "eligible_schemes": eligible
    }
