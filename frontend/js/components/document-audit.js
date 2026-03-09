/* Sahayak AI — Document Audit Page (Gov Theme) */
function renderDocumentAudit() {
  return `
    <div class="page-container">
      <div class="breadcrumb">
        <a href="#" onclick="App.navigate('landing');return false">Home</a>
        <span class="breadcrumb-sep">›</span>
        <span>Document Audit</span>
      </div>
      <div class="section-header">
        <h2 class="section-title">📄 Document Verification & Gap Analysis</h2>
        <p class="section-subtitle">Upload documents → OCR extracts fields → Cross-check against scheme requirements → Get gap report</p>
        <div class="section-divider"></div>
      </div>
      <div class="info-bar">
        ℹ️ This demo simulates OCR document extraction and field-level cross-checking against scheme requirements.
      </div>
      <div class="two-col">
        <div>
          <div class="gov-card" style="margin-bottom:1.25rem">
            <h3 style="margin-bottom:1rem;font-weight:700;color:var(--text-dark)">1. Select Target Scheme</h3>
            <select class="form-select" id="docSchemeSelect" onchange="loadSchemeDocReqs()">
              <option value="">-- Select scheme --</option>
            </select>
            <div id="schemeDocInfo" style="margin-top:1rem"></div>
          </div>
          <div class="gov-card" style="margin-bottom:1.25rem">
            <h3 style="margin-bottom:1rem;font-weight:700;color:var(--text-dark)">2. Applicant Name</h3>
            <input class="form-input" id="docApplicantName" value="Ramesh Kumar" placeholder="Enter applicant name">
            <p style="font-size:.72rem;color:var(--text-muted);margin-top:.4rem">Used for cross-checking name across documents</p>
          </div>
          <div class="gov-card">
            <h3 style="margin-bottom:1rem;font-weight:700;color:var(--text-dark)">3. Upload Documents</h3>
            <p style="font-size:.82rem;color:var(--text-muted);margin-bottom:1rem">Click to simulate document upload (OCR extraction is simulated for demo)</p>
            <div class="doc-grid" id="docUploadGrid"></div>
            <button class="btn btn-primary" style="margin-top:1.25rem;width:100%" onclick="runDocVerification()" id="verifyDocsBtn" disabled>
              🔍 Run Document Verification
            </button>
          </div>
        </div>
        <div id="docResult">
          <div class="gov-card" style="text-align:center;padding:2.5rem">
            <div style="font-size:2.5rem;margin-bottom:0.75rem">📋</div>
            <p style="color:var(--text-muted)">Select a scheme and upload documents to see the gap analysis report.</p>
          </div>
        </div>
      </div>
    </div>
  `;
}

let selectedDocs = new Set();
let currentSchemeId = '';

async function initDocumentAudit() {
  try {
    const data = await API.schemes.list();
    const sel = document.getElementById('docSchemeSelect');
    data.schemes.forEach(s => {
      const o = document.createElement('option');
      o.value = s.scheme_id; o.textContent = `${s.name}`;
      sel.appendChild(o);
    });
  } catch (e) { console.error(e); }
}

function loadSchemeDocReqs() {
  const schemeId = document.getElementById('docSchemeSelect').value;
  currentSchemeId = schemeId;
  selectedDocs.clear();
  if (!schemeId) { document.getElementById('docUploadGrid').innerHTML = ''; return; }

  API.schemes.get(schemeId).then(scheme => {
    document.getElementById('schemeDocInfo').innerHTML = `
      <div style="padding:.6rem;border-radius:var(--radius-xs);background:var(--linen)">
        <p style="font-size:.82rem"><strong>${scheme.name}</strong></p>
        <p style="font-size:.78rem;color:var(--success);margin-top:.2rem">💰 ${scheme.benefit}</p>
      </div>
    `;
    const grid = document.getElementById('docUploadGrid');
    grid.innerHTML = scheme.required_documents.map(d => `
      <div class="doc-card" id="doc-${d.doc_type}" onclick="toggleDoc('${d.doc_type}','${d.label}')">
        <div class="doc-card-icon">${getDocIcon(d.doc_type)}</div>
        <div class="doc-card-name">${d.label}</div>
        <div class="doc-card-status">${d.mandatory ? '⚠️ Mandatory' : 'Optional'}</div>
      </div>
    `).join('');
    updateVerifyBtn();
  });
}

function getDocIcon(type) {
  const icons = { aadhaar: '🪪', land_record: '📜', bank_passbook: '🏦', income_certificate: '📄', bpl_card: '🎫', mcp_card: '🤰', birth_certificate: '👶', ration_card: '🍚', pan_card: '💳', sowing_certificate: '🌾', job_card: '💼', photo: '📸', address_proof: '🏠', education_certificate: '🎓', business_plan: '📊', vending_certificate: '🏪', death_certificate: '🕯️', mobile_number: '📱', age_proof: '📋', fir_or_postmortem: '📑' };
  return icons[type] || '📄';
}

function toggleDoc(docType, label) {
  const el = document.getElementById('doc-' + docType);
  if (selectedDocs.has(docType)) {
    selectedDocs.delete(docType);
    el.classList.remove('uploaded');
    el.querySelector('.doc-card-status').textContent = 'Click to upload';
  } else {
    selectedDocs.add(docType);
    el.classList.add('uploaded');
    el.querySelector('.doc-card-status').textContent = '✓ Uploaded';
  }
  updateVerifyBtn();
}

function updateVerifyBtn() {
  document.getElementById('verifyDocsBtn').disabled = selectedDocs.size === 0 || !currentSchemeId;
}

async function runDocVerification() {
  const btn = document.getElementById('verifyDocsBtn');
  btn.disabled = true; btn.innerHTML = '⏳ Running OCR & Verification...';

  try {
    const docs = Array.from(selectedDocs).map(dt => ({ doc_type: dt, extracted_fields: {} }));
    const result = await API.documents.verify({
      scheme_id: currentSchemeId,
      applicant_name: document.getElementById('docApplicantName').value,
      documents: docs
    });

    const el = document.getElementById('docResult');
    const statusColor = result.overall_status === 'ready' ? 'var(--success)' : '#b8860b';
    const statusIcon = result.overall_status === 'ready' ? '✅' : '⚠️';

    el.innerHTML = `
      <div class="gov-card fade-in" style="margin-bottom:1rem">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1.25rem">
          <h3 style="font-weight:700;color:var(--text-dark)">Gap Report: ${result.scheme_name}</h3>
          <span style="color:${statusColor};font-weight:700;font-size:.88rem">${statusIcon} ${result.overall_status === 'ready' ? 'READY TO APPLY' : 'ACTION NEEDED'}</span>
        </div>
        <p style="font-size:.85rem;color:var(--text-muted);margin-bottom:1.25rem">${result.summary}</p>
        <div class="dashboard-grid" style="grid-template-columns:repeat(4,1fr)">
          <div class="dash-stat"><div class="dash-stat-value" style="color:var(--text-dark)">${result.documents_checked}</div><div class="dash-stat-label">Checked</div></div>
          <div class="dash-stat green"><div class="dash-stat-value">${result.documents_valid}</div><div class="dash-stat-label">Valid</div></div>
          <div class="dash-stat red"><div class="dash-stat-value">${result.documents_invalid}</div><div class="dash-stat-label">Issues</div></div>
          <div class="dash-stat yellow"><div class="dash-stat-value">${result.documents_missing}</div><div class="dash-stat-label">Missing</div></div>
        </div>
      </div>
      <div class="gov-card fade-in fade-in-delay-1" style="margin-bottom:1rem">
        <h3 style="font-weight:700;color:var(--text-dark);margin-bottom:1rem">Document Details</h3>
        ${result.details.map(d => `
          <div class="gap-item">
            <div class="gap-icon">${d.status === 'valid' ? '✅' : d.status === 'missing' ? '❌' : '⚠️'}</div>
            <div class="gap-details">
              <div class="gap-doc-name">${d.label}</div>
              ${d.field_results && d.field_results.length ? `<ul class="gap-field-list">${d.field_results.map(f => `
                <li class="gap-field"><span>${f.icon}</span> <strong>${f.field}:</strong> ${f.details}${f.value ? ` (Value: ${f.value})` : ''}</li>
              `).join('')}</ul>` : d.status === 'missing' ? '<p style="font-size:.78rem;color:var(--error)">Document not uploaded</p>' : ''}
            </div>
          </div>
        `).join('')}
      </div>
      ${result.remediation_steps.length ? `
        <div class="gov-card fade-in fade-in-delay-2">
          <h3 style="font-weight:700;color:var(--text-dark);margin-bottom:1rem">📋 Remediation Steps</h3>
          ${result.remediation_steps.map(r => `
            <div class="gap-remediation" style="margin-bottom:.6rem;border-left-color:${r.priority === 'critical' ? 'var(--error)' : r.priority === 'high' ? 'var(--warning)' : 'var(--info)'}">
              <strong>${r.document}:</strong> ${r.issue}<br>
              <span style="color:var(--text-body)">→ ${r.action}</span>
            </div>
          `).join('')}
        </div>
      ` : ''}
    `;
    App.toast('Document verification complete', 'success');
  } catch (e) { App.toast('Verification error: ' + e.message, 'error'); }
  finally { btn.disabled = false; btn.innerHTML = '🔍 Run Document Verification'; updateVerifyBtn(); }
}
