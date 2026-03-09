"""Notification Engine for Sahayak AI
Generates notification previews for SMS, IVR calls, and WhatsApp messages."""

from typing import List, Dict
from datetime import datetime


def generate_sms(beneficiary_name: str, scheme_name: str, benefit: str, 
                  documents: List[Dict], language: str = "hi") -> Dict:
    """Generate SMS notification content."""
    
    doc_list = ", ".join([d.get('label', d.get('doc_type', '')) for d in documents[:3]])
    
    if language == "hi":
        content = (
            f"नमस्ते {beneficiary_name} जी। "
            f"आप {scheme_name} के लिए पात्र हैं। "
            f"लाभ: {benefit}। "
            f"आवश्यक दस्तावेज़: {doc_list}। "
            f"नज़दीकी CSC केंद्र पर जाएं। "
            f"जानकारी के लिए 1 दबाएं।"
        )
    else:
        content = (
            f"Namaste {beneficiary_name} ji. "
            f"You are eligible for {scheme_name}. "
            f"Benefit: {benefit}. "
            f"Required documents: {doc_list}. "
            f"Visit nearest CSC centre. "
            f"Reply 1 for details on WhatsApp."
        )
    
    return {
        "channel": "SMS",
        "icon": "📱",
        "recipient": beneficiary_name,
        "content": content,
        "language": language,
        "char_count": len(content),
        "status": "dispatched",
        "timestamp": datetime.now().isoformat()
    }


def generate_ivr_script(beneficiary_name: str, scheme_name: str, benefit: str,
                          documents: List[Dict], event_label: str = "",
                          language: str = "hi") -> Dict:
    """Generate IVR voice call script."""
    
    doc_items = "\n".join([f"    {i+1}. {d.get('label', d.get('doc_type', ''))}" 
                           for i, d in enumerate(documents)])
    
    if language == "hi":
        script = f"""🔊 IVR Voice Call Script
━━━━━━━━━━━━━━━━━━━━━━━

[Ring... Ring...]

"नमस्ते {beneficiary_name} जी। 
यह सहायक AI की ओर से एक महत्वपूर्ण सूचना है।

{"आपकी " + event_label + " दर्ज हुई है।" if event_label else ""}

आप {scheme_name} के लिए पात्र हैं।
इस योजना के तहत आपको {benefit} मिलेगा।

आवेदन के लिए यह दस्तावेज़ लेकर नज़दीकी CSC केंद्र जाएं:
{doc_items}

अधिक जानकारी के लिए 1 दबाएं।
WhatsApp पर दस्तावेज़ सूची पाने के लिए 2 दबाएं।
CSC केंद्र का पता जानने के लिए 3 दबाएं।

धन्यवाद। जय हिंद।"

[Call ends]"""
    else:
        script = f"""🔊 IVR Voice Call Script
━━━━━━━━━━━━━━━━━━━━━━━

[Ring... Ring...]

"Namaste {beneficiary_name} ji.
This is an important notification from Sahayak AI.

{"Your " + event_label + " has been registered." if event_label else ""}

You are eligible for {scheme_name}.
Under this scheme, you will receive {benefit}.

Please visit the nearest CSC centre with these documents:
{doc_items}

Press 1 for more information.
Press 2 to receive document checklist on WhatsApp.
Press 3 to find nearest CSC centre.

Thank you. Jai Hind."

[Call ends]"""
    
    return {
        "channel": "IVR",
        "icon": "📞",
        "recipient": beneficiary_name,
        "content": script,
        "language": language,
        "estimated_duration": "45 seconds",
        "status": "dispatched",
        "timestamp": datetime.now().isoformat()
    }


def generate_whatsapp(beneficiary_name: str, scheme_name: str, benefit: str,
                       documents: List[Dict], application_url: str = "",
                       language: str = "hi") -> Dict:
    """Generate WhatsApp message content."""
    
    doc_checklist = "\n".join([
        f"{'✅' if i < 0 else '📋'} {d.get('label', d.get('doc_type', ''))}" 
        + (f"\n   Fields needed: {', '.join(d.get('field_checks', []))}" if d.get('field_checks') else "")
        for i, d in enumerate(documents)
    ])
    
    if language == "hi":
        content = f"""🏛️ *सहायक AI — योजना अलर्ट*
━━━━━━━━━━━━━━━━━━━━━━━

नमस्ते *{beneficiary_name}* जी! 🙏

आप *{scheme_name}* के लिए पात्र हैं।

💰 *लाभ:* {benefit}

📋 *आवश्यक दस्तावेज़:*
{doc_checklist}

📍 *कहां जाएं:* नज़दीकी CSC केंद्र
🔗 *ऑनलाइन आवेदन:* {application_url}

⏰ जल्द से जल्द आवेदन करें।

_यह संदेश सहायक AI द्वारा स्वचालित रूप से भेजा गया है।_"""
    else:
        content = f"""🏛️ *Sahayak AI — Scheme Alert*
━━━━━━━━━━━━━━━━━━━━━━━

Namaste *{beneficiary_name}* ji! 🙏

You are eligible for *{scheme_name}*.

💰 *Benefit:* {benefit}

📋 *Required Documents:*
{doc_checklist}

📍 *Where to apply:* Nearest CSC Centre
🔗 *Online application:* {application_url}

⏰ Apply as soon as possible.

_This message was sent automatically by Sahayak AI._"""
    
    return {
        "channel": "WhatsApp",
        "icon": "💬",
        "recipient": beneficiary_name,
        "content": content,
        "language": language,
        "status": "dispatched",
        "timestamp": datetime.now().isoformat()
    }


def dispatch_all_channels(beneficiary_name: str, scheme_name: str, benefit: str,
                           documents: List[Dict], event_label: str = "",
                           application_url: str = "", language: str = "hi") -> List[Dict]:
    """Generate notifications for all channels (SMS, IVR, WhatsApp)."""
    return [
        generate_sms(beneficiary_name, scheme_name, benefit, documents, language),
        generate_ivr_script(beneficiary_name, scheme_name, benefit, documents, event_label, language),
        generate_whatsapp(beneficiary_name, scheme_name, benefit, documents, application_url, language)
    ]
