"""Pydantic models for Sahayak AI"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class Gender(str, Enum):
    male = "male"
    female = "female"
    other = "other"


class ResidenceType(str, Enum):
    rural = "rural"
    urban = "urban"


class BeneficiaryProfile(BaseModel):
    id: Optional[str] = None
    name: str
    name_hi: Optional[str] = None
    age: int
    gender: Gender
    aadhaar_last4: Optional[str] = None
    mobile: Optional[str] = None
    state: str = "Uttar Pradesh"
    district: str = "Lucknow"
    village: Optional[str] = None
    residence_type: ResidenceType = ResidenceType.rural
    annual_income: int = 0
    occupation: str = "farmer"
    bpl: bool = False
    land_ownership: bool = False
    land_area_hectares: float = 0.0
    has_pucca_house: bool = True
    government_employee: bool = False
    income_tax_payer: bool = False
    is_pregnant: bool = False
    first_child: bool = False
    has_girl_child: bool = False
    girl_child_age: Optional[int] = None
    num_girl_children_accounts: int = 0
    has_lpg_connection: bool = True
    has_bank_account: bool = True
    has_business_plan: bool = False
    has_vending_certificate: bool = False
    has_active_crop: bool = False
    existing_bank_defaulter: bool = False
    willing_to_do_manual_work: bool = True
    is_school_dropout: bool = False
    breadwinner_deceased: bool = False
    deceased_age: Optional[int] = None
    created_at: Optional[str] = None
    family_members: int = 4


class EligibilityRequest(BaseModel):
    profile: BeneficiaryProfile
    scheme_id: Optional[str] = None


class BatchEligibilityRequest(BaseModel):
    profiles: List[BeneficiaryProfile]
    scheme_ids: Optional[List[str]] = None


class DocumentUpload(BaseModel):
    doc_type: str
    extracted_fields: dict = {}
    file_name: Optional[str] = None


class DocumentVerifyRequest(BaseModel):
    scheme_id: str
    applicant_name: str
    documents: List[DocumentUpload]


class LifeEvent(BaseModel):
    event_type: str
    beneficiary_id: str
    details: dict = {}
    timestamp: Optional[str] = None


class AlertResponse(BaseModel):
    beneficiary_name: str
    event_type: str
    eligible_schemes: list
    notifications: list
    timestamp: str


class NotificationPreview(BaseModel):
    channel: str
    recipient: str
    content: str
    language: str
    status: str = "dispatched"
    timestamp: str


class EligibilityResult(BaseModel):
    scheme_id: str
    scheme_name: str
    eligible: bool
    benefit: str
    matched_rules: list
    failed_rules: list
    confidence: float


class DocumentGapReport(BaseModel):
    scheme_id: str
    scheme_name: str
    overall_status: str
    documents_checked: int
    documents_valid: int
    documents_invalid: int
    documents_missing: int
    details: list
    remediation_steps: list


class CSCDashboardStats(BaseModel):
    total_beneficiaries: int
    applications_submitted: int
    applications_approved: int
    applications_pending: int
    applications_rejected: int
    schemes_processed: int
    today_processed: int
    alerts_sent: int


class VoiceQueryRequest(BaseModel):
    text: str
    language: str = "hi"


class VoiceQueryResponse(BaseModel):
    original_text: str
    detected_language: str
    intent: str
    intent_confidence: float
    scheme_matches: list
    response_text: str
    response_text_hi: str
    action_items: list
