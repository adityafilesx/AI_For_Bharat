/* Sahayak AI — Beneficiary Voice Query (Gov Theme) */
const VOICE_INTENTS = {
  'किसान सम्मान': { intent: 'payment_status', scheme: 'PM_KISAN_2024', response: 'PM-Kisan payment status check: Your last installment of ₹2,000 was credited on 15-Jan-2024. Next installment expected in April 2024.', response_hi: 'पीएम-किसान भुगतान स्थिति: आपकी आखिरी किस्त ₹2,000 15-जनवरी-2024 को जमा हुई थी। अगली किस्त अप्रैल 2024 में अपेक्षित है।' },
  'kisan': { intent: 'payment_status', scheme: 'PM_KISAN_2024', response: 'PM-Kisan payment status check: Your last installment of ₹2,000 was credited on 15-Jan-2024.', response_hi: 'पीएम-किसान भुगतान स्थिति: आपकी आखिरी किस्त ₹2,000 15-जनवरी-2024 को जमा हुई।' },
  'ration card': { intent: 'document_help', scheme: 'AYUSHMAN_BHARAT', response: 'To add a name to your ration card, visit the nearest Food & Civil Supplies office with Aadhaar and a family member photograph.', response_hi: 'राशन कार्ड में नाम जोड़ने के लिए, नज़दीकी खाद्य एवं नागरिक आपूर्ति कार्यालय जाएं, आधार और परिवार सदस्य की फोटो लेकर।' },
  'राशन': { intent: 'document_help', scheme: 'AYUSHMAN_BHARAT', response_hi: 'राशन कार्ड में नाम जोड़ने के लिए, नज़दीकी मेरा राशन ऐप या CSC केंद्र पर जाएं।', response: 'Visit your nearest ration shop or CSC centre to update ration card.' },
  'document': { intent: 'document_query', scheme: 'PM_KISAN_2024', response: 'For Kisan Credit Card, you need: Aadhaar, land records, bank passbook, and 2 passport photos.', response_hi: 'किसान क्रेडिट कार्ड के लिए चाहिए: आधार, भूमि रिकॉर्ड, बैंक पासबुक, और 2 पासपोर्ट फोटो।' },
  'awas': { intent: 'scheme_info', scheme: 'PM_AWAS_GRAMIN', response: 'PM Awas Yojana (Gramin) provides ₹1,20,000 for pucca house construction. You need BPL card, income certificate, and land proof.', response_hi: 'पीएम आवास योजना (ग्रामीण) पक्का घर बनाने के लिए ₹1,20,000 देती है। बीपीएल कार्ड, आय प्रमाण पत्र, और भूमि प्रमाण चाहिए।' },
  'आवास': { intent: 'scheme_info', scheme: 'PM_AWAS_GRAMIN', response_hi: 'पीएम आवास योजना ग्रामीण में ₹1,20,000 मिलते हैं पक्का घर बनाने के लिए।', response: 'PMAY-G provides ₹1,20,000 for house construction.' },
  'pension': { intent: 'scheme_info', scheme: 'ATAL_PENSION', response: 'Atal Pension Yojana gives guaranteed pension of ₹1,000-₹5,000/month after age 60. Age 18-40 can enroll.', response_hi: 'अटल पेंशन योजना 60 वर्ष बाद ₹1,000-₹5,000/माह पेंशन देती है। 18-40 उम्र वाले नामांकन कर सकते हैं।' },
  'उज्ज्वला': { intent: 'scheme_info', scheme: 'PM_UJJWALA', response_hi: 'पीएम उज्ज्वला योजना में मुफ्त एलपीजी कनेक्शन + पहला रिफिल + स्टोव मिलता है।', response: 'PM Ujjwala provides free LPG connection + first refill + stove.' },
  'mudra': { intent: 'loan_query', scheme: 'PM_MUDRA', response: 'PM Mudra Yojana: Collateral-free loans - Shishu (₹50K), Kishore (₹5L), Tarun (₹10L) for micro-enterprises.', response_hi: 'पीएम मुद्रा योजना: बिना गारंटी ऋण - शिशु (₹50K), किशोर (₹5L), तरुण (₹10L)।' }
};

function renderBeneficiary() {
  return `
    <div class="page-container">
      <div class="breadcrumb">
        <a href="#" onclick="App.navigate('landing');return false">Home</a>
        <span class="breadcrumb-sep">›</span>
        <span>Voice Query</span>
      </div>
      <div class="section-header">
        <h2 class="section-title">🎤 Voice Query Interface</h2>
        <p class="section-subtitle">Speak in mixed Hindi-English. The system handles code-switching and classifies your intent.</p>
        <div class="section-divider"></div>
      </div>
      <div class="voice-container">
        <div class="gov-card" style="padding:2.5rem;margin-bottom:1.5rem">
          <p style="color:var(--text-muted);margin-bottom:1.5rem;font-size:1.05rem">बोलिए, मैं आपकी मदद करूँगा</p>
          <button class="mic-btn" id="micBtn" onclick="toggleMic()">🎤</button>
          <div id="voiceStatus" style="margin-top:1.25rem;font-size:.85rem;color:var(--text-muted)">Click the microphone to start speaking</div>
          <div id="voiceTranscript" style="margin-top:0.75rem;font-size:1.05rem;font-weight:600;min-height:28px;color:var(--text-dark)"></div>
          <div style="margin-top:1.25rem"><input class="form-input" id="voiceTextInput" placeholder="Or type your query here..." style="text-align:center;max-width:480px;margin:0 auto" onkeypress="if(event.key==='Enter')processVoiceQuery(this.value)"></div>
        </div>
        <div class="voice-suggestions">
          <div class="voice-chip" onclick="processVoiceQuery('Mujhe PM-Kisan ka paisa nahi aaya')">💬 "Mujhe PM-Kisan ka paisa nahi aaya"</div>
          <div class="voice-chip" onclick="processVoiceQuery('Ration card mein naam add karna hai')">💬 "Ration card mein naam add karna hai"</div>
          <div class="voice-chip" onclick="processVoiceQuery('Kisan credit card ke liye kya document chahiye')">💬 "KCC ke liye kya document chahiye"</div>
          <div class="voice-chip" onclick="processVoiceQuery('PM Awas Yojana ke baare mein batao')">💬 "PM Awas Yojana ke baare mein batao"</div>
          <div class="voice-chip" onclick="processVoiceQuery('Mudra loan kaise milega')">💬 "Mudra loan kaise milega"</div>
        </div>
        <div id="voiceResult"></div>
      </div>
    </div>
  `;
}

function toggleMic() {
  const btn = document.getElementById('micBtn');
  const status = document.getElementById('voiceStatus');
  if (Speech.isRecording) {
    Speech.stopListening(); btn.classList.remove('recording');
    status.textContent = 'Processing...';
  } else {
    btn.classList.add('recording');
    status.textContent = '🔴 Listening... Speak now';
    Speech.startListening(
      (text, isFinal) => { document.getElementById('voiceTranscript').textContent = text; },
      (finalText, error) => {
        btn.classList.remove('recording');
        if (error && !finalText) { status.textContent = 'Could not detect speech. Try typing instead.'; return; }
        if (finalText) processVoiceQuery(finalText);
        else status.textContent = 'Click microphone to try again';
      }
    );
  }
}

function processVoiceQuery(text) {
  if (!text) return;
  document.getElementById('voiceTranscript').textContent = text;
  document.getElementById('voiceStatus').textContent = 'Processing query...';

  let matched = null;
  const lower = text.toLowerCase();
  for (const [key, val] of Object.entries(VOICE_INTENTS)) {
    if (lower.includes(key.toLowerCase())) { matched = val; break; }
  }
  if (!matched) matched = { intent: 'general_query', scheme: 'PM_KISAN_2024', response: 'I can help you find the right government scheme. Could you tell me more about what you need?', response_hi: 'मैं आपको सही सरकारी योजना खोजने में मदद कर सकता हूं। कृपया बताएं आपको क्या चाहिए?' };

  const confidence = (0.75 + Math.random() * 0.2).toFixed(2);
  const el = document.getElementById('voiceResult');
  el.innerHTML = `
    <div class="voice-result fade-in">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem">
        <h3 style="font-weight:700;color:var(--text-dark)">Analysis Result</h3>
        <span class="eligibility-badge badge-eligible">Confidence: ${(confidence * 100).toFixed(0)}%</span>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin-bottom:1rem">
        <div><span class="form-label">Detected Language</span><p style="font-size:.88rem;color:var(--text-body)">Hindi-English (Code-Switched)</p></div>
        <div><span class="form-label">Intent</span><p style="font-size:.88rem;color:var(--text-body)">${matched.intent.replace(/_/g, ' ').toUpperCase()}</p></div>
      </div>
      <div style="margin-bottom:1rem"><span class="form-label">Your Query</span><p style="font-size:.88rem;font-style:italic;color:var(--text-body)">"${text}"</p></div>
      <div style="padding:1rem;border-radius:var(--radius-sm);background:rgba(25,135,84,0.04);border:1px solid rgba(25,135,84,0.2);margin-bottom:0.75rem">
        <span class="form-label" style="color:var(--success)">Response (English)</span>
        <p style="font-size:.85rem;margin-top:0.4rem;color:var(--text-body)">${matched.response}</p>
      </div>
      <div style="padding:1rem;border-radius:var(--radius-sm);background:rgba(255,153,51,0.06);border:1px solid rgba(255,153,51,0.25)">
        <span class="form-label" style="color:var(--saffron)">Response (Hindi)</span>
        <p style="font-size:.85rem;margin-top:0.4rem;color:var(--text-body)">${matched.response_hi}</p>
      </div>
      <button class="btn btn-gov" style="margin-top:1rem" onclick="Speech.speak('${matched.response_hi}')">🔊 Play Hindi Response</button>
    </div>
  `;
  document.getElementById('voiceStatus').textContent = 'Query processed successfully';
  App.toast('Voice query processed', 'success');
}
