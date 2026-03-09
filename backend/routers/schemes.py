"""Scheme Routes for Sahayak AI"""
from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from engines.eligibility import load_schemes

router = APIRouter()


@router.get("/")
async def list_schemes(
    category: Optional[str] = None,
    search: Optional[str] = None
):
    """List all schemes with optional filtering."""
    schemes = load_schemes()
    
    if category:
        schemes = [s for s in schemes if s.get('category') == category]
    
    if search:
        search_lower = search.lower()
        schemes = [s for s in schemes if 
                   search_lower in s.get('name', '').lower() or
                   search_lower in s.get('description', '').lower() or
                   search_lower in s.get('ministry', '').lower() or
                   search_lower in s.get('name_hi', '').lower()]
    
    return {
        "total": len(schemes),
        "schemes": schemes
    }


@router.get("/categories")
async def list_categories():
    """List all scheme categories."""
    schemes = load_schemes()
    categories = {}
    for s in schemes:
        cat = s.get('category', 'other')
        if cat not in categories:
            categories[cat] = {"name": cat.replace('_', ' ').title(), "count": 0}
        categories[cat]["count"] += 1
    return list(categories.values())


@router.get("/{scheme_id}")
async def get_scheme(scheme_id: str):
    """Get details of a specific scheme."""
    schemes = load_schemes()
    scheme = next((s for s in schemes if s['scheme_id'] == scheme_id), None)
    if not scheme:
        raise HTTPException(status_code=404, detail=f"Scheme '{scheme_id}' not found")
    return scheme
