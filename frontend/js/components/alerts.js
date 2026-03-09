/* Sahayak AI — Proactive Alerts Page (Gov Theme) */
function renderAlerts() {
  return `
    <div class="page-container">
      <div class="breadcrumb">
        <a href="#" onclick="App.navigate('landing');return false">Home</a>
        <span class="breadcrumb-sep">›</span>
        <span>Proactive Alerts</span>
      </div>
      <div class="section-header">
        <h2 class="section-title">🔔 Proactive Alert Engine</h2>
        <p class="section-subtitle">Register a life event → Rule engine finds eligible schemes → Notifications dispatched automatically</p>
        <div class="section-divider"></div>
      </div>
      <div class="info-bar">
        ℹ️ This demo simulates the proactive push model — select a life event and beneficiary to trigger automatic scheme matching and notification dispatch.
      </div>
      <div class="two-col">
        <div>
          <div class="gov-card" style="margin-bottom:1.25rem">
            <h3 style="margin-bottom:1rem;font-weight:700;color:var(--text-dark)">1. Select Life Event</h3>
            <div class="form-group">
              <label class="form-label">Event Type</label>
              <select class="form-select" id="alertEventType">
                <option value="">-- Select a life event --</option>
              </select>
            </div>
            <div id="eventDesc" style="font-size:.82rem;color:var(--text-muted);margin-bottom:1rem"></div>
            <div class="form-group">
              <label class="form-label">Beneficiary</label>
              <select class="form-select" id="alertBeneficiary">
                <option value="">-- Select beneficiary --</option>
              </select>
            </div>
            <button class="btn btn-primary" id="triggerAlertBtn" onclick="triggerAlert()">
              ⚡ Trigger Proactive Alert
            </button>
          </div>
          <div class="gov-card">
            <h3 style="margin-bottom:1rem;font-weight:700;color:var(--text-dark)">Alert History</h3>
            <div id="alertHistory"><p style="color:var(--text-muted);font-size:.82rem">No alerts triggered yet. Try the demo above!</p></div>
          </div>
        </div>
        <div id="alertResult">
          <div class="gov-card" style="text-align:center;padding:2.5rem">
            <div style="font-size:2.5rem;margin-bottom:0.75rem">🔔</div>
            <p style="color:var(--text-muted)">Select a life event and beneficiary, then trigger the alert to see the proactive push model in action.</p>
          </div>
        </div>
      </div>
    </div>
  `;
}

async function initAlerts() {
  try {
    const [eventsData, benData] = await Promise.all([API.alerts.events(), API.beneficiaries.list()]);
    const eventSel = document.getElementById('alertEventType');
    const benSel = document.getElementById('alertBeneficiary');
    eventsData.events.forEach(e => {
      const o = document.createElement('option');
      o.value = e.event_type; o.textContent = `${e.icon} ${e.label} (${e.label_hi})`;
      eventSel.appendChild(o);
    });
    eventSel.addEventListener('change', () => {
      const ev = eventsData.events.find(e => e.event_type === eventSel.value);
      document.getElementById('eventDesc').textContent = ev ? ev.description : '';
    });
    benData.beneficiaries.forEach(b => {
      const o = document.createElement('option');
      o.value = b.id; o.textContent = `${b.name} (${b.name_hi}) — ${b.occupation}, ${b.district}`;
      benSel.appendChild(o);
    });
  } catch (e) { console.error('Failed to init alerts:', e); }
}

async function triggerAlert() {
  const eventType = document.getElementById('alertEventType').value;
  const benId = document.getElementById('alertBeneficiary').value;
  if (!eventType || !benId) { App.toast('Please select both event and beneficiary', 'error'); return; }

  const btn = document.getElementById('triggerAlertBtn');
  btn.disabled = true; btn.innerHTML = '⏳ Processing...';

  try {
    const result = await API.alerts.trigger({ event_type: eventType, beneficiary_id: benId });
    const el = document.getElementById('alertResult');

    const schemesHtml = result.eligible_schemes.length ? result.eligible_schemes.map(s => `
      <div class="eligibility-result eligible">
        <div class="eligibility-header">
          <span class="eligibility-scheme">${s.scheme_name}</span>
          <span class="eligibility-badge badge-eligible">✓ Eligible</span>
        </div>
        <div style="font-size:.82rem;color:var(--success);margin-top:.25rem">💰 ${s.benefit}</div>
      </div>
    `).join('') : '<p style="color:var(--text-muted)">No eligible schemes for this event + profile combination.</p>';

    const notifsHtml = result.notifications.map(n => `
      <div class="notif-preview">
        <div class="notif-header">
          <span style="font-size:1.1rem">${n.icon}</span>
          <span class="notif-channel">${n.channel}</span>
          <span class="notif-badge">${n.status}</span>
        </div>
        <div class="notif-body">${n.content}</div>
      </div>
    `).join('');

    el.innerHTML = `
      <div class="gov-card fade-in" style="margin-bottom:1rem">
        <div style="display:flex;align-items:center;gap:12px;margin-bottom:1rem">
          <span style="font-size:1.8rem">${result.event.icon}</span>
          <div>
            <h3 style="font-weight:700;color:var(--text-dark)">${result.event.label}</h3>
            <p style="font-size:.82rem;color:var(--text-muted)">${result.event.label_hi} — ${result.beneficiary.name}</p>
          </div>
        </div>
        <div class="timeline">
          <div class="timeline-item"><div class="timeline-dot active"></div><div class="timeline-content"><div class="timeline-time">Step 1</div><div class="timeline-title">Life Event Detected</div><div class="timeline-desc">${result.event.description}</div></div></div>
          <div class="timeline-item"><div class="timeline-dot active"></div><div class="timeline-content"><div class="timeline-time">Step 2</div><div class="timeline-title">Rule Engine Matched ${result.eligible_schemes.length} Scheme(s)</div><div class="timeline-desc">Profile × Event → Eligibility rules evaluated</div></div></div>
          <div class="timeline-item"><div class="timeline-dot active"></div><div class="timeline-content"><div class="timeline-time">Step 3</div><div class="timeline-title">${result.notifications.length} Notifications Dispatched</div><div class="timeline-desc">SMS + IVR + WhatsApp sent in Hindi</div></div></div>
        </div>
      </div>
      <div class="gov-card fade-in fade-in-delay-1" style="margin-bottom:1rem">
        <h3 style="font-weight:700;color:var(--text-dark);margin-bottom:1rem">Eligible Schemes</h3>
        ${schemesHtml}
      </div>
      <div class="gov-card fade-in fade-in-delay-2">
        <h3 style="font-weight:700;color:var(--text-dark);margin-bottom:1rem">Notification Previews</h3>
        ${notifsHtml}
      </div>
    `;

    App.toast(`Alert triggered! ${result.eligible_schemes.length} schemes matched`, 'success');
    loadAlertHistory();
  } catch (e) { App.toast('Error triggering alert: ' + e.message, 'error'); }
  finally { btn.disabled = false; btn.innerHTML = '⚡ Trigger Proactive Alert'; }
}

async function loadAlertHistory() {
  try {
    const data = await API.alerts.history();
    const el = document.getElementById('alertHistory');
    if (!data.alerts.length) return;
    el.innerHTML = data.alerts.map(a => `
      <div style="display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid #eee">
        <span>${a.event_icon}</span>
        <div style="flex:1"><div style="font-size:.82rem;font-weight:600;color:var(--text-dark)">${a.event_label}</div><div style="font-size:.72rem;color:var(--text-muted)">${a.beneficiary_name} — ${a.eligible_schemes_count} schemes</div></div>
        <span class="notif-badge">${a.notifications_sent} sent</span>
      </div>
    `).join('');
  } catch (e) { }
}
