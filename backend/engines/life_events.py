"""Life Events Engine for Sahayak AI
Maps life events to eligible schemes via trigger matching."""

from typing import List, Dict, Any
from datetime import datetime


# Life event taxonomy
LIFE_EVENT_TAXONOMY = {
    "pregnancy_registration": {
        "label": "Pregnancy Registration",
        "label_hi": "गर्भावस्था पंजीकरण",
        "description": "Pregnancy registered via ASHA worker or health facility",
        "icon": "🤰",
        "category": "health",
        "auto_profile_updates": {
            "is_pregnant": True,
            "first_child": True
        }
    },
    "birth": {
        "label": "Child Birth",
        "label_hi": "शिशु जन्म",
        "description": "Birth registered at hospital or panchayat",
        "icon": "👶",
        "category": "health",
        "auto_profile_updates": {}
    },
    "death": {
        "label": "Death of Family Member",
        "label_hi": "परिवार के सदस्य की मृत्यु",
        "description": "Death of primary breadwinner registered",
        "icon": "🕯️",
        "category": "social_security",
        "auto_profile_updates": {
            "breadwinner_deceased": True
        }
    },
    "land_registration": {
        "label": "Land Registration / Purchase",
        "label_hi": "भूमि पंजीकरण / खरीद",
        "description": "New land registered in applicant's name",
        "icon": "🏞️",
        "category": "agriculture",
        "auto_profile_updates": {
            "land_ownership": True
        }
    },
    "crop_sowing_registration": {
        "label": "Crop Sowing Registration",
        "label_hi": "फसल बुआई पंजीकरण",
        "description": "Crop sowing registered for current season",
        "icon": "🌾",
        "category": "agriculture",
        "auto_profile_updates": {
            "has_active_crop": True
        }
    },
    "crop_loss": {
        "label": "Crop Loss / Natural Disaster",
        "label_hi": "फसल नुकसान / प्राकृतिक आपदा",
        "description": "Crop damage reported due to natural disaster",
        "icon": "🌪️",
        "category": "agriculture",
        "auto_profile_updates": {}
    },
    "marriage": {
        "label": "Marriage Registration",
        "label_hi": "विवाह पंजीकरण",
        "description": "Marriage registered at panchayat or registrar office",
        "icon": "💑",
        "category": "social",
        "auto_profile_updates": {}
    },
    "disability_diagnosis": {
        "label": "Disability Diagnosis",
        "label_hi": "विकलांगता निदान",
        "description": "Disability certified by government medical board",
        "icon": "♿",
        "category": "health",
        "auto_profile_updates": {}
    },
    "job_loss": {
        "label": "Job Loss / Unemployment",
        "label_hi": "नौकरी का नुकसान / बेरोजगारी",
        "description": "Loss of employment reported",
        "icon": "📋",
        "category": "employment",
        "auto_profile_updates": {}
    },
    "hospitalization": {
        "label": "Hospitalization",
        "label_hi": "अस्पताल में भर्ती",
        "description": "Admitted to hospital for treatment",
        "icon": "🏥",
        "category": "health",
        "auto_profile_updates": {}
    },
    "housing_damage": {
        "label": "Housing Damage",
        "label_hi": "आवास क्षति",
        "description": "House damaged or destroyed",
        "icon": "🏚️",
        "category": "housing",
        "auto_profile_updates": {
            "has_pucca_house": False
        }
    },
    "school_dropout": {
        "label": "School Dropout",
        "label_hi": "स्कूल छोड़ना",
        "description": "Child dropped out of school",
        "icon": "📚",
        "category": "education",
        "auto_profile_updates": {
            "is_school_dropout": True
        }
    },
    "business_registration": {
        "label": "Business Registration",
        "label_hi": "व्यापार पंजीकरण",
        "description": "New micro-enterprise or street vending registered",
        "icon": "🏪",
        "category": "employment",
        "auto_profile_updates": {
            "has_business_plan": True
        }
    },
    "age_milestone_60": {
        "label": "Turned 60 Years Old",
        "label_hi": "60 वर्ष पूर्ण",
        "description": "Beneficiary reached 60 years of age",
        "icon": "🎂",
        "category": "pension",
        "auto_profile_updates": {}
    },
    "natural_disaster": {
        "label": "Natural Disaster Declaration",
        "label_hi": "प्राकृतिक आपदा घोषणा",
        "description": "Area declared natural disaster zone by government",
        "icon": "⚠️",
        "category": "disaster",
        "auto_profile_updates": {}
    },
    "new_household_registration": {
        "label": "New Household Registration",
        "label_hi": "नया घर पंजीकरण",
        "description": "New household formed after marriage or separation",
        "icon": "🏠",
        "category": "housing",
        "auto_profile_updates": {}
    },
    "drought_declaration": {
        "label": "Drought Declaration",
        "label_hi": "सूखा घोषणा",
        "description": "District declared drought-affected",
        "icon": "☀️",
        "category": "agriculture",
        "auto_profile_updates": {}
    },
    "job_registration": {
        "label": "Job/Employment Registration",
        "label_hi": "रोजगार पंजीकरण",
        "description": "Registered at employment exchange",
        "icon": "💼",
        "category": "employment",
        "auto_profile_updates": {}
    }
}


def get_event_taxonomy() -> List[Dict]:
    """Return the full life event taxonomy."""
    events = []
    for event_type, info in LIFE_EVENT_TAXONOMY.items():
        events.append({
            "event_type": event_type,
            **info
        })
    return events


def find_triggered_schemes(event_type: str, schemes: list) -> List[Dict]:
    """Find all schemes triggered by a specific life event."""
    triggered = []
    for scheme in schemes:
        triggers = scheme.get('life_event_triggers', [])
        if event_type in triggers:
            triggered.append({
                "scheme_id": scheme['scheme_id'],
                "name": scheme['name'],
                "name_hi": scheme.get('name_hi', ''),
                "benefit": scheme.get('benefit', ''),
                "category": scheme.get('category', ''),
                "ministry": scheme.get('ministry', ''),
                "required_documents": scheme.get('required_documents', [])
            })
    return triggered


def process_life_event(event_type: str, profile: Dict, schemes: list) -> Dict:
    """Process a life event: find triggered schemes and check eligibility.
    
    This is the core PROACTIVE engine — it runs automatically when a life event
    is detected, without the beneficiary needing to search.
    """
    event_info = LIFE_EVENT_TAXONOMY.get(event_type)
    if not event_info:
        return {"error": f"Unknown life event type: {event_type}"}
    
    # Apply auto profile updates
    updated_profile = {**profile}
    for field, value in event_info.get('auto_profile_updates', {}).items():
        updated_profile[field] = value
    
    # Find triggered schemes
    triggered = find_triggered_schemes(event_type, schemes)
    
    # Check eligibility for each triggered scheme
    from .eligibility import check_eligibility
    eligible_schemes = []
    ineligible_schemes = []
    
    for scheme_data in triggered:
        full_scheme = next((s for s in schemes if s['scheme_id'] == scheme_data['scheme_id']), None)
        if full_scheme:
            result = check_eligibility(updated_profile, full_scheme)
            if result['eligible']:
                eligible_schemes.append(result)
            else:
                ineligible_schemes.append(result)
    
    return {
        "event_type": event_type,
        "event_info": event_info,
        "profile_name": profile.get('name', 'Unknown'),
        "profile_updates_applied": event_info.get('auto_profile_updates', {}),
        "total_triggered": len(triggered),
        "eligible_schemes": eligible_schemes,
        "ineligible_schemes": ineligible_schemes,
        "timestamp": datetime.now().isoformat()
    }
