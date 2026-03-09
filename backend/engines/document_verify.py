"""Document Verification Engine for Sahayak AI
Simulates OCR field extraction and cross-checks documents against scheme requirements."""

from typing import List, Dict, Any
from datetime import datetime, timedelta
import random
from fuzzywuzzy import fuzz


# Simulated OCR extraction results for demo purposes
DEMO_EXTRACTIONS = {
    "aadhaar": {
        "doc_type": "aadhaar",
        "label": "Aadhaar Card",
        "extracted": {
            "name": "Ramesh Kumar",
            "dob": "1985-03-15",
            "address": "Village Barabanki, Block Fatehpur, District Lucknow, UP 226001",
            "aadhaar_number": "XXXX-XXXX-3456",
            "gender": "male"
        },
        "confidence": 0.94
    },
    "land_record": {
        "doc_type": "land_record",
        "label": "Land Ownership Record (Khatauni)",
        "extracted": {
            "owner_name": "R. Kumar",
            "parcel_id": "UP-LKO-234/2019",
            "area_hectares": 1.5,
            "village": "Barabanki",
            "district": "Lucknow",
            "mutation_status": "completed",
            "year": 2019
        },
        "confidence": 0.88
    },
    "bank_passbook": {
        "doc_type": "bank_passbook",
        "label": "Bank Passbook",
        "extracted": {
            "account_holder_name": "Ramesh Kumar",
            "account_number": "XXXXX67890",
            "ifsc_code": "SBIN0001234",
            "bank_name": "State Bank of India",
            "branch": "Lucknow Main Branch"
        },
        "confidence": 0.96
    },
    "income_certificate": {
        "doc_type": "income_certificate",
        "label": "Income Certificate",
        "extracted": {
            "applicant_name": "Ramesh Kumar",
            "annual_income": 120000,
            "issuing_authority": "Tehsildar, Lucknow",
            "issue_date": "2022-06-15",
            "valid_until": "2023-06-14",
            "certificate_number": "IC/LKO/2022/4567"
        },
        "confidence": 0.91
    },
    "bpl_card": {
        "doc_type": "bpl_card",
        "label": "BPL Ration Card",
        "extracted": {
            "family_head_name": "Ramesh Kumar",
            "card_number": "UP/BPL/2020/78901",
            "category": "BPL",
            "family_members": 5,
            "issue_date": "2020-01-10"
        },
        "confidence": 0.93
    },
    "mcp_card": {
        "doc_type": "mcp_card",
        "label": "Mother & Child Protection Card",
        "extracted": {
            "mother_name": "Sunita Devi",
            "husband_name": "Ramesh Kumar",
            "lmp_date": "2024-08-15",
            "registration_date": "2024-09-20",
            "expected_delivery_date": "2025-05-22",
            "anc_visits": 2
        },
        "confidence": 0.89
    },
    "birth_certificate": {
        "doc_type": "birth_certificate",
        "label": "Birth Certificate",
        "extracted": {
            "child_name": "Priya Kumari",
            "dob": "2020-07-12",
            "gender": "female",
            "parent_names": "Ramesh Kumar & Sunita Devi",
            "place_of_birth": "District Hospital, Lucknow",
            "registration_number": "BC/LKO/2020/1234"
        },
        "confidence": 0.95
    },
    "ration_card": {
        "doc_type": "ration_card",
        "label": "Ration Card",
        "extracted": {
            "family_head_name": "Ramesh Kumar",
            "card_number": "UP/RC/2021/56789",
            "category": "BPL",
            "family_members": ["Ramesh Kumar", "Sunita Devi", "Priya Kumari", "Ravi Kumar"],
            "issue_date": "2021-03-01"
        },
        "confidence": 0.92
    },
    "pan_card": {
        "doc_type": "pan_card",
        "label": "PAN Card",
        "extracted": {
            "name": "Ramesh Kumar",
            "pan_number": "ABCPK1234F",
            "dob": "1985-03-15"
        },
        "confidence": 0.97
    }
}


def fuzzy_name_match(name1: str, name2: str) -> Dict:
    """Compare two names using fuzzy matching to catch variations like 'Ramesh Kumar' vs 'R. Kumar'."""
    if not name1 or not name2:
        return {"match": False, "score": 0, "details": "One or both names are empty"}
    
    # Exact match
    if name1.strip().lower() == name2.strip().lower():
        return {"match": True, "score": 100, "details": "Exact match"}
    
    # Fuzzy ratio
    ratio = fuzz.ratio(name1.lower(), name2.lower())
    partial_ratio = fuzz.partial_ratio(name1.lower(), name2.lower())
    token_sort = fuzz.token_sort_ratio(name1.lower(), name2.lower())
    
    best_score = max(ratio, partial_ratio, token_sort)
    
    if best_score >= 85:
        return {"match": True, "score": best_score, "details": f"High confidence fuzzy match ({best_score}%)"}
    elif best_score >= 65:
        return {
            "match": False,
            "score": best_score,
            "details": f"Possible name mismatch: '{name1}' vs '{name2}' (similarity: {best_score}%). Verify manually."
        }
    else:
        return {
            "match": False,
            "score": best_score,
            "details": f"Name mismatch: '{name1}' does not match '{name2}' (similarity: {best_score}%)"
        }


def check_date_validity(date_str: str, valid_months: int = 12) -> Dict:
    """Check if a document date is still valid."""
    try:
        issue_date = datetime.strptime(date_str, "%Y-%m-%d")
        expiry = issue_date + timedelta(days=valid_months * 30)
        now = datetime.now()
        
        if now > expiry:
            days_expired = (now - expiry).days
            return {
                "valid": False,
                "details": f"Document expired {days_expired} days ago (issued: {date_str})",
                "expired_days": days_expired
            }
        else:
            days_remaining = (expiry - now).days
            return {
                "valid": True,
                "details": f"Document valid for {days_remaining} more days",
                "days_remaining": days_remaining
            }
    except ValueError:
        return {"valid": False, "details": f"Invalid date format: {date_str}"}


def extract_fields(doc_type: str, custom_fields: Dict = None) -> Dict:
    """Simulate OCR field extraction for a document type.
    In production, this would use Tesseract + IndicOCR pipeline.
    """
    base = DEMO_EXTRACTIONS.get(doc_type, {})
    if not base:
        return {
            "doc_type": doc_type,
            "label": doc_type.replace("_", " ").title(),
            "extracted": custom_fields or {},
            "confidence": 0.0,
            "error": "Document type not recognized"
        }
    
    result = {**base}
    if custom_fields:
        result["extracted"] = {**result["extracted"], **custom_fields}
    
    return result


def verify_document(doc_extraction: Dict, required_doc: Dict, applicant_name: str) -> Dict:
    """Verify a single document against scheme requirements.
    
    Returns detailed verification result with field-level status.
    """
    doc_type = doc_extraction.get("doc_type", "")
    extracted = doc_extraction.get("extracted", {})
    field_checks = required_doc.get("field_checks", [])
    cross_check = required_doc.get("cross_check", None)
    
    field_results = []
    all_passed = True
    
    # Check each required field
    for field in field_checks:
        value = extracted.get(field)
        if value is None:
            field_results.append({
                "field": field,
                "status": "missing",
                "icon": "✗",
                "details": f"Required field '{field}' not found in document",
                "value": None
            })
            all_passed = False
        else:
            field_results.append({
                "field": field,
                "status": "present",
                "icon": "✓",
                "details": f"Field '{field}' found",
                "value": str(value)
            })
    
    # Cross-check name matching
    if cross_check:
        cross_field = cross_check.get("field", "")
        doc_name = extracted.get(cross_field, "")
        
        if doc_name:
            name_result = fuzzy_name_match(str(doc_name), applicant_name)
            if name_result["match"]:
                field_results.append({
                    "field": f"{cross_field} (cross-check)",
                    "status": "matched",
                    "icon": "✓",
                    "details": name_result["details"],
                    "value": str(doc_name)
                })
            else:
                field_results.append({
                    "field": f"{cross_field} (cross-check)",
                    "status": "mismatch",
                    "icon": "✗",
                    "details": name_result["details"],
                    "value": str(doc_name)
                })
                all_passed = False
        else:
            field_results.append({
                "field": f"{cross_field} (cross-check)",
                "status": "missing",
                "icon": "✗",
                "details": f"Cross-check field '{cross_field}' not found for name verification",
                "value": None
            })
            all_passed = False
    
    # Check date validity for income certificate
    if doc_type == "income_certificate":
        issue_date = extracted.get("issue_date")
        if issue_date:
            date_result = check_date_validity(issue_date, valid_months=12)
            status = "valid" if date_result["valid"] else "expired"
            icon = "✓" if date_result["valid"] else "✗"
            field_results.append({
                "field": "date_validity",
                "status": status,
                "icon": icon,
                "details": date_result["details"],
                "value": issue_date
            })
            if not date_result["valid"]:
                all_passed = False
    
    return {
        "doc_type": doc_type,
        "label": doc_extraction.get("label", doc_type),
        "ocr_confidence": doc_extraction.get("confidence", 0),
        "status": "valid" if all_passed else "invalid",
        "icon": "✓" if all_passed else "✗",
        "field_results": field_results,
        "mandatory": required_doc.get("mandatory", True)
    }


def generate_gap_report(scheme_id: str, applicant_name: str, 
                         uploaded_docs: List[Dict], schemes: List[Dict] = None) -> Dict:
    """Generate a comprehensive document gap report for a scheme application.
    
    Args:
        scheme_id: ID of the target scheme
        applicant_name: Applicant's name for cross-checking
        uploaded_docs: List of uploaded document types with optional custom fields
        schemes: Optional list of schemes (loaded from DB if not provided)
    
    Returns:
        Detailed gap report with per-document status and remediation steps
    """
    if schemes is None:
        from .eligibility import load_schemes
        schemes = load_schemes()
    
    scheme = next((s for s in schemes if s['scheme_id'] == scheme_id), None)
    if not scheme:
        return {"error": f"Scheme '{scheme_id}' not found"}
    
    required_docs = scheme.get('required_documents', [])
    uploaded_types = {d.get('doc_type', ''): d for d in uploaded_docs}
    
    doc_results = []
    remediation_steps = []
    valid_count = 0
    invalid_count = 0
    missing_count = 0
    
    for req_doc in required_docs:
        doc_type = req_doc.get('doc_type', '')
        
        if doc_type in uploaded_types:
            # Extract fields (simulated OCR)
            custom_fields = uploaded_types[doc_type].get('extracted_fields', {})
            extraction = extract_fields(doc_type, custom_fields)
            
            # Verify against requirements
            result = verify_document(extraction, req_doc, applicant_name)
            doc_results.append(result)
            
            if result['status'] == 'valid':
                valid_count += 1
            else:
                invalid_count += 1
                # Generate remediation
                for fr in result['field_results']:
                    if fr['status'] in ('missing', 'mismatch', 'expired'):
                        if fr['status'] == 'mismatch':
                            remediation_steps.append({
                                "document": req_doc.get('label', doc_type),
                                "issue": fr['details'],
                                "action": f"Get name corrected/updated in your {req_doc.get('label', doc_type)}. Visit the issuing authority.",
                                "priority": "high"
                            })
                        elif fr['status'] == 'expired':
                            remediation_steps.append({
                                "document": req_doc.get('label', doc_type),
                                "issue": fr['details'],
                                "action": f"Get a new {req_doc.get('label', doc_type)} from the Tehsil/Block office. Current one is expired.",
                                "priority": "high"
                            })
                        elif fr['status'] == 'missing':
                            remediation_steps.append({
                                "document": req_doc.get('label', doc_type),
                                "issue": fr['details'],
                                "action": f"Ensure your {req_doc.get('label', doc_type)} has the required field: {fr['field']}",
                                "priority": "medium"
                            })
        else:
            missing_count += 1
            mandatory = req_doc.get('mandatory', True)
            doc_results.append({
                "doc_type": doc_type,
                "label": req_doc.get('label', doc_type),
                "status": "missing",
                "icon": "✗",
                "mandatory": mandatory,
                "field_results": [],
                "ocr_confidence": 0
            })
            if mandatory:
                remediation_steps.append({
                    "document": req_doc.get('label', doc_type),
                    "issue": f"Document not uploaded — this is a mandatory document",
                    "action": f"Obtain your {req_doc.get('label', doc_type)} and upload it for verification.",
                    "priority": "critical"
                })
    
    total = len(required_docs)
    overall = "ready" if invalid_count == 0 and missing_count == 0 else "action_needed"
    
    return {
        "scheme_id": scheme_id,
        "scheme_name": scheme['name'],
        "scheme_name_hi": scheme.get('name_hi', ''),
        "benefit": scheme.get('benefit', ''),
        "overall_status": overall,
        "documents_checked": total,
        "documents_valid": valid_count,
        "documents_invalid": invalid_count,
        "documents_missing": missing_count,
        "details": doc_results,
        "remediation_steps": remediation_steps,
        "application_url": scheme.get('application_url', ''),
        "summary": f"{valid_count} of {total} documents valid. {invalid_count} have issues. {missing_count} missing."
    }
