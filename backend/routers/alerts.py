"""Proactive Alert Routes for Sahayak AI"""
from fastapi import APIRouter, HTTPException
from typing import Optional
from models.schemas import LifeEvent
from engines.life_events import process_life_event, get_event_taxonomy, LIFE_EVENT_TAXONOMY
from engines.notification import dispatch_all_channels
from engines.eligibility import load_schemes
from routers.beneficiaries import BENEFICIARIES
from datetime import datetime

router = APIRouter()

# In-memory alert history for demo
ALERT_HISTORY = []


@router.get("/events")
async def list_life_events():
    """List all life event types in the taxonomy."""
    return {"events": get_event_taxonomy()}


@router.post("/trigger")
async def trigger_alert(event: LifeEvent):
    """Trigger a proactive alert for a life event.
    
    This is the core PUSH model:
    1. Life event detected
    2. Rule engine matches eligible schemes
    3. Notifications dispatched automatically
    """
    # Get beneficiary profile
    profile = BENEFICIARIES.get(event.beneficiary_id)
    if not profile:
        raise HTTPException(status_code=404, detail=f"Beneficiary '{event.beneficiary_id}' not found")
    
    # Get event info
    event_info = LIFE_EVENT_TAXONOMY.get(event.event_type)
    if not event_info:
        raise HTTPException(status_code=400, detail=f"Unknown event type: {event.event_type}")
    
    # Process life event through rule engine
    schemes = load_schemes()
    result = process_life_event(event.event_type, profile, schemes)
    
    # Generate notifications for each eligible scheme
    all_notifications = []
    for scheme in result.get('eligible_schemes', []):
        notifications = dispatch_all_channels(
            beneficiary_name=profile.get('name', 'Unknown'),
            scheme_name=scheme.get('scheme_name', ''),
            benefit=scheme.get('benefit', ''),
            documents=scheme.get('required_documents', []),
            event_label=event_info.get('label_hi', event_info.get('label', '')),
            application_url=scheme.get('application_url', ''),
            language="hi"
        )
        all_notifications.extend(notifications)
    
    # Store in history
    alert_record = {
        "id": f"ALR{len(ALERT_HISTORY)+1:04d}",
        "event_type": event.event_type,
        "event_label": event_info.get('label', ''),
        "event_icon": event_info.get('icon', ''),
        "beneficiary_id": event.beneficiary_id,
        "beneficiary_name": profile.get('name', ''),
        "eligible_schemes_count": len(result.get('eligible_schemes', [])),
        "notifications_sent": len(all_notifications),
        "timestamp": datetime.now().isoformat()
    }
    ALERT_HISTORY.append(alert_record)
    
    return {
        "alert_id": alert_record["id"],
        "event": {
            "type": event.event_type,
            "label": event_info.get('label', ''),
            "label_hi": event_info.get('label_hi', ''),
            "icon": event_info.get('icon', ''),
            "description": event_info.get('description', '')
        },
        "beneficiary": {
            "id": event.beneficiary_id,
            "name": profile.get('name', ''),
            "name_hi": profile.get('name_hi', '')
        },
        "eligible_schemes": result.get('eligible_schemes', []),
        "ineligible_schemes": result.get('ineligible_schemes', []),
        "notifications": all_notifications,
        "profile_updates": result.get('profile_updates_applied', {}),
        "timestamp": datetime.now().isoformat()
    }


@router.get("/history")
async def get_alert_history():
    """Get history of triggered alerts."""
    return {
        "total": len(ALERT_HISTORY),
        "alerts": list(reversed(ALERT_HISTORY))
    }
