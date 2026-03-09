"""Beneficiary Routes for Sahayak AI"""
from fastapi import APIRouter, HTTPException
from typing import List
from models.schemas import BeneficiaryProfile
from datetime import datetime
import uuid

router = APIRouter()

# In-memory store for demo (in production: PostgreSQL)
BENEFICIARIES = {}

# Seed demo profiles
DEMO_PROFILES = [
    {
        "id": "BEN001",
        "name": "Ramesh Kumar",
        "name_hi": "रमेश कुमार",
        "age": 38,
        "gender": "male",
        "aadhaar_last4": "3456",
        "mobile": "9876543210",
        "state": "Uttar Pradesh",
        "district": "Lucknow",
        "village": "Barabanki",
        "residence_type": "rural",
        "annual_income": 120000,
        "occupation": "farmer",
        "bpl": True,
        "land_ownership": True,
        "land_area_hectares": 1.5,
        "has_pucca_house": False,
        "government_employee": False,
        "income_tax_payer": False,
        "is_pregnant": False,
        "first_child": False,
        "has_girl_child": True,
        "girl_child_age": 4,
        "num_girl_children_accounts": 0,
        "has_lpg_connection": False,
        "has_bank_account": True,
        "has_business_plan": False,
        "has_vending_certificate": False,
        "has_active_crop": True,
        "existing_bank_defaulter": False,
        "willing_to_do_manual_work": True,
        "is_school_dropout": False,
        "breadwinner_deceased": False,
        "deceased_age": None,
        "family_members": 5,
        "created_at": "2024-01-15T10:30:00"
    },
    {
        "id": "BEN002",
        "name": "Sunita Devi",
        "name_hi": "सुनीता देवी",
        "age": 28,
        "gender": "female",
        "aadhaar_last4": "7890",
        "mobile": "9876543211",
        "state": "Uttar Pradesh",
        "district": "Lucknow",
        "village": "Barabanki",
        "residence_type": "rural",
        "annual_income": 90000,
        "occupation": "homemaker",
        "bpl": True,
        "land_ownership": False,
        "land_area_hectares": 0,
        "has_pucca_house": False,
        "government_employee": False,
        "income_tax_payer": False,
        "is_pregnant": True,
        "first_child": True,
        "has_girl_child": False,
        "girl_child_age": None,
        "num_girl_children_accounts": 0,
        "has_lpg_connection": False,
        "has_bank_account": True,
        "has_business_plan": False,
        "has_vending_certificate": False,
        "has_active_crop": False,
        "existing_bank_defaulter": False,
        "willing_to_do_manual_work": True,
        "is_school_dropout": False,
        "breadwinner_deceased": False,
        "deceased_age": None,
        "family_members": 3,
        "created_at": "2024-02-20T14:15:00"
    },
    {
        "id": "BEN003",
        "name": "Mohan Lal Yadav",
        "name_hi": "मोहन लाल यादव",
        "age": 62,
        "gender": "male",
        "aadhaar_last4": "2345",
        "mobile": "9876543212",
        "state": "Madhya Pradesh",
        "district": "Bhopal",
        "village": "Sehore",
        "residence_type": "rural",
        "annual_income": 60000,
        "occupation": "retired",
        "bpl": True,
        "land_ownership": True,
        "land_area_hectares": 0.5,
        "has_pucca_house": True,
        "government_employee": False,
        "income_tax_payer": False,
        "is_pregnant": False,
        "first_child": False,
        "has_girl_child": False,
        "girl_child_age": None,
        "num_girl_children_accounts": 0,
        "has_lpg_connection": True,
        "has_bank_account": True,
        "has_business_plan": False,
        "has_vending_certificate": False,
        "has_active_crop": False,
        "existing_bank_defaulter": False,
        "willing_to_do_manual_work": False,
        "is_school_dropout": False,
        "breadwinner_deceased": False,
        "deceased_age": None,
        "family_members": 2,
        "created_at": "2024-01-05T09:00:00"
    },
    {
        "id": "BEN004",
        "name": "Priya Sharma",
        "name_hi": "प्रिया शर्मा",
        "age": 22,
        "gender": "female",
        "aadhaar_last4": "6789",
        "mobile": "9876543213",
        "state": "Rajasthan",
        "district": "Jaipur",
        "village": "Amber",
        "residence_type": "rural",
        "annual_income": 80000,
        "occupation": "self_employed",
        "bpl": True,
        "land_ownership": False,
        "land_area_hectares": 0,
        "has_pucca_house": True,
        "government_employee": False,
        "income_tax_payer": False,
        "is_pregnant": False,
        "first_child": False,
        "has_girl_child": False,
        "girl_child_age": None,
        "num_girl_children_accounts": 0,
        "has_lpg_connection": False,
        "has_bank_account": True,
        "has_business_plan": True,
        "has_vending_certificate": False,
        "has_active_crop": False,
        "existing_bank_defaulter": False,
        "willing_to_do_manual_work": True,
        "is_school_dropout": True,
        "breadwinner_deceased": False,
        "deceased_age": None,
        "family_members": 6,
        "created_at": "2024-03-10T11:45:00"
    },
    {
        "id": "BEN005",
        "name": "Lakshmi Bai",
        "name_hi": "लक्ष्मी बाई",
        "age": 45,
        "gender": "female",
        "aadhaar_last4": "1234",
        "mobile": "9876543214",
        "state": "Maharashtra",
        "district": "Nagpur",
        "village": "Wardha",
        "residence_type": "rural",
        "annual_income": 150000,
        "occupation": "farmer",
        "bpl": False,
        "land_ownership": True,
        "land_area_hectares": 2.0,
        "has_pucca_house": True,
        "government_employee": False,
        "income_tax_payer": False,
        "is_pregnant": False,
        "first_child": False,
        "has_girl_child": True,
        "girl_child_age": 8,
        "num_girl_children_accounts": 0,
        "has_lpg_connection": True,
        "has_bank_account": True,
        "has_business_plan": False,
        "has_vending_certificate": False,
        "has_active_crop": True,
        "existing_bank_defaulter": False,
        "willing_to_do_manual_work": True,
        "is_school_dropout": False,
        "breadwinner_deceased": False,
        "deceased_age": None,
        "family_members": 4,
        "created_at": "2024-02-01T16:30:00"
    },
    {
        "id": "BEN006",
        "name": "Ravi Shankar Patel",
        "name_hi": "रवि शंकर पटेल",
        "age": 35,
        "gender": "male",
        "aadhaar_last4": "5678",
        "mobile": "9876543215",
        "state": "Bihar",
        "district": "Patna",
        "village": "Danapur",
        "residence_type": "rural",
        "annual_income": 100000,
        "occupation": "street_vendor",
        "bpl": True,
        "land_ownership": False,
        "land_area_hectares": 0,
        "has_pucca_house": False,
        "government_employee": False,
        "income_tax_payer": False,
        "is_pregnant": False,
        "first_child": False,
        "has_girl_child": True,
        "girl_child_age": 6,
        "num_girl_children_accounts": 0,
        "has_lpg_connection": False,
        "has_bank_account": True,
        "has_business_plan": True,
        "has_vending_certificate": True,
        "has_active_crop": False,
        "existing_bank_defaulter": False,
        "willing_to_do_manual_work": True,
        "is_school_dropout": False,
        "breadwinner_deceased": False,
        "deceased_age": None,
        "family_members": 5,
        "created_at": "2024-03-01T08:20:00"
    }
]

# Seed
for p in DEMO_PROFILES:
    BENEFICIARIES[p["id"]] = p


@router.get("/")
async def list_beneficiaries():
    """List all beneficiary profiles."""
    profiles = list(BENEFICIARIES.values())
    return {
        "total": len(profiles),
        "beneficiaries": profiles
    }


@router.get("/{beneficiary_id}")
async def get_beneficiary(beneficiary_id: str):
    """Get a specific beneficiary profile."""
    profile = BENEFICIARIES.get(beneficiary_id)
    if not profile:
        raise HTTPException(status_code=404, detail=f"Beneficiary '{beneficiary_id}' not found")
    return profile


@router.post("/")
async def create_beneficiary(profile: BeneficiaryProfile):
    """Create a new beneficiary profile."""
    profile_dict = profile.dict()
    profile_dict["id"] = profile_dict.get("id") or f"BEN{str(uuid.uuid4())[:6].upper()}"
    profile_dict["created_at"] = datetime.now().isoformat()
    BENEFICIARIES[profile_dict["id"]] = profile_dict
    return profile_dict


@router.put("/{beneficiary_id}")
async def update_beneficiary(beneficiary_id: str, profile: BeneficiaryProfile):
    """Update an existing beneficiary profile."""
    if beneficiary_id not in BENEFICIARIES:
        raise HTTPException(status_code=404, detail=f"Beneficiary '{beneficiary_id}' not found")
    profile_dict = profile.dict()
    profile_dict["id"] = beneficiary_id
    BENEFICIARIES[beneficiary_id] = profile_dict
    return profile_dict


@router.delete("/{beneficiary_id}")
async def delete_beneficiary(beneficiary_id: str):
    """Delete a beneficiary profile."""
    if beneficiary_id not in BENEFICIARIES:
        raise HTTPException(status_code=404, detail=f"Beneficiary '{beneficiary_id}' not found")
    del BENEFICIARIES[beneficiary_id]
    return {"status": "deleted", "id": beneficiary_id}
