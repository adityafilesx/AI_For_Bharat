/* Sahayak AI — CSC Operator Dashboard (Gov Theme) */
function renderCSCDashboard() {
  return `
    <div class="page-container">
      <div class="breadcrumb">
        <a href="#" onclick="App.navigate('landing');return false">Home</a>
        <span class="breadcrumb-sep">›</span>
        <span>CSC Dashboard</span>
      </div>
      <div class="section-header">
        <h2 class="section-title">🖥️ CSC Operator Dashboard</h2>
        <p class="section-subtitle">Manage beneficiaries, run eligibility checks, process batch applications, and track outcomes</p>
        <div class="section-divider"></div>
      </div>
      <div id="cscStats"><div class="loading-spinner"></div></div>
      <div class="tabs" style="margin-top:1.25rem">
        <button class="tab active" onclick="switchCSCTab('beneficiaries',this)">👥 Beneficiaries</button>
        <button class="tab" onclick="switchCSCTab('eligibility',this)">✅ Eligibility Check</button>
        <button class="tab" onclick="switchCSCTab('batch',this)">📦 Batch Mode</button>
        <button class="tab" onclick="switchCSCTab('analytics',this)">📊 Analytics</button>
      </div>
      <div id="cscTabContent"></div>
    </div>
  `;
}

async function initCSCDashboard() {
  try {
    const stats = await API.csc.dashboard();
    document.getElementById('cscStats').innerHTML = `
      <div class="dashboard-grid fade-in">
        <div class="dash-stat saffron"><div class="dash-stat-value">${stats.total_beneficiaries}</div><div class="dash-stat-label">Beneficiaries</div></div>
        <div class="dash-stat green"><div class="dash-stat-value">${stats.applications_submitted}</div><div class="dash-stat-label">Submitted</div></div>
        <div class="dash-stat blue"><div class="dash-stat-value">${stats.applications_approved}</div><div class="dash-stat-label">Approved</div></div>
        <div class="dash-stat yellow"><div class="dash-stat-value">${stats.applications_pending}</div><div class="dash-stat-label">Pending</div></div>
        <div class="dash-stat red"><div class="dash-stat-value">${stats.applications_rejected}</div><div class="dash-stat-label">Rejected</div></div>
        <div class="dash-stat purple"><div class="dash-stat-value">${stats.today_processed}</div><div class="dash-stat-label">Today</div></div>
      </div>
    `;
    window._cscStats = stats;
    switchCSCTab('beneficiaries', document.querySelector('.tab.active'));
  } catch (e) { console.error(e); }
}

function switchCSCTab(tab, btn) {
  document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
  btn.classList.add('active');
  const el = document.getElementById('cscTabContent');

  if (tab === 'beneficiaries') loadBeneficiaryTab(el);
  else if (tab === 'eligibility') loadEligibilityTab(el);
  else if (tab === 'batch') loadBatchTab(el);
  else if (tab === 'analytics') loadAnalyticsTab(el);
}

async function loadBeneficiaryTab(el) {
  try {
    const data = await API.beneficiaries.list();
    el.innerHTML = `
      <div class="gov-card fade-in">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem">
          <h3 style="font-weight:700;color:var(--text-dark)">Saved Beneficiary Profiles</h3>
          <span class="badge badge-blue">${data.total} profiles</span>
        </div>
        <div style="overflow-x:auto">
          <table class="beneficiary-table">
            <thead><tr><th>Name</th><th>Age</th><th>Occupation</th><th>District</th><th>Income</th><th>BPL</th><th>Actions</th></tr></thead>
            <tbody>
              ${data.beneficiaries.map(b => `<tr>
                <td><strong>${b.name}</strong><br><span style="font-size:.72rem;color:var(--text-muted)">${b.name_hi || ''}</span></td>
                <td>${b.age}</td><td>${b.occupation}</td><td>${b.district}, ${b.state}</td>
                <td>₹${(b.annual_income || 0).toLocaleString()}</td>
                <td>${b.bpl ? '<span style="color:var(--success)">Yes</span>' : 'No'}</td>
                <td><button class="btn btn-sm btn-gov" onclick="runSingleEligibility('${b.id}')">Check</button></td>
              </tr>`).join('')}
            </tbody>
          </table>
        </div>
      </div>
    `;
  } catch (e) { el.innerHTML = '<p style="color:var(--error)">Error loading beneficiaries</p>'; }
}

async function runSingleEligibility(id) {
  try {
    const profile = await API.beneficiaries.get(id);
    const result = await API.eligibility.check({ profile, scheme_id: null });
    const tab = document.getElementById('cscTabContent');
    tab.innerHTML = `
      <div class="gov-card fade-in">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem">
          <h3 style="font-weight:700;color:var(--text-dark)">Eligibility: ${result.profile_name}</h3>
          <span class="eligibility-badge badge-eligible">${result.eligible_count} of ${result.total_schemes} eligible</span>
        </div>
        <div class="progress-bar" style="margin-bottom:1.25rem"><div class="progress-fill" style="width:${(result.eligible_count / result.total_schemes * 100)}%"></div></div>
        ${result.results.map(r => `
          <div class="eligibility-result ${r.eligible ? 'eligible' : 'ineligible'}">
            <div class="eligibility-header">
              <span class="eligibility-scheme">${r.scheme_name}</span>
              <span class="eligibility-badge ${r.eligible ? 'badge-eligible' : 'badge-ineligible'}">${r.eligible ? '✓ Eligible' : '✗ Not Eligible'} (${r.confidence}%)</span>
            </div>
            ${r.eligible ? `<p style="font-size:.78rem;color:var(--success)">💰 ${r.benefit}</p>` : ''}
            <ul class="eligibility-rules">
              ${r.matched_rules.map(ru => `<li class="eligibility-rule rule-pass">✓ ${ru.label}</li>`).join('')}
              ${r.failed_rules.map(ru => `<li class="eligibility-rule rule-fail">✗ ${ru.label} — your value: ${ru.actual}</li>`).join('')}
            </ul>
          </div>
        `).join('')}
        <button class="btn btn-secondary" style="margin-top:1rem" onclick="switchCSCTab('beneficiaries',document.querySelector('.tab'))">← Back to Beneficiaries</button>
      </div>
    `;
    App.toast(`${result.eligible_count} schemes matched`, 'success');
  } catch (e) { App.toast('Error: ' + e.message, 'error'); }
}

async function loadEligibilityTab(el) {
  try {
    const data = await API.beneficiaries.list();
    el.innerHTML = `
      <div class="gov-card fade-in">
        <h3 style="font-weight:700;color:var(--text-dark);margin-bottom:1rem">Quick Eligibility Check</h3>
        <div class="form-group">
          <label class="form-label">Select Beneficiary</label>
          <select class="form-select" id="eligBenSelect">
            ${data.beneficiaries.map(b => `<option value="${b.id}">${b.name} — ${b.occupation}, ${b.district}</option>`).join('')}
          </select>
        </div>
        <button class="btn btn-primary" onclick="runSingleEligibility(document.getElementById('eligBenSelect').value)">✅ Run Eligibility Check</button>
      </div>
    `;
  } catch (e) { el.innerHTML = '<p style="color:var(--error)">Error loading</p>'; }
}

async function loadBatchTab(el) {
  try {
    const data = await API.beneficiaries.list();
    el.innerHTML = `
      <div class="gov-card fade-in">
        <h3 style="font-weight:700;color:var(--text-dark);margin-bottom:.4rem">📦 Batch Camp Processing</h3>
        <p style="font-size:.82rem;color:var(--text-muted);margin-bottom:1.25rem">Select beneficiaries for batch eligibility check (works offline)</p>
        <div id="batchList">
          ${data.beneficiaries.map(b => `
            <label style="display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid #eee;cursor:pointer">
              <input type="checkbox" class="batch-check" value="${b.id}" checked>
              <div><strong>${b.name}</strong> <span style="color:var(--text-muted);font-size:.78rem">— ${b.occupation}, ${b.district}</span></div>
            </label>
          `).join('')}
        </div>
        <button class="btn btn-primary" style="margin-top:1.25rem;width:100%" onclick="runBatchProcess()">⚡ Run Batch Eligibility Check</button>
        <div id="batchResult" style="margin-top:1.25rem"></div>
      </div>
    `;
  } catch (e) { el.innerHTML = '<p style="color:var(--error)">Error</p>'; }
}

async function runBatchProcess() {
  const ids = Array.from(document.querySelectorAll('.batch-check:checked')).map(c => c.value);
  if (!ids.length) { App.toast('Select at least one beneficiary', 'error'); return; }
  try {
    const result = await API.csc.batch({ beneficiary_ids: ids });
    const br = document.getElementById('batchResult');
    br.innerHTML = `
      <div class="fade-in" style="padding:1rem;border-radius:var(--radius-sm);background:var(--white);border:1px solid #e0e0e0">
        <div style="display:flex;justify-content:space-between;margin-bottom:0.75rem">
          <strong>Batch ${result.batch_id}</strong>
          <span class="badge badge-green">Completed</span>
        </div>
        <p style="font-size:.82rem;margin-bottom:0.75rem;color:var(--text-body)">${result.total_profiles} profiles checked, ${result.total_eligible_matches} total eligible matches</p>
        ${result.results.map(r => `
          <div style="padding:.6rem;border-bottom:1px solid #eee">
            <div style="display:flex;justify-content:space-between">
              <strong style="color:var(--text-dark)">${r.profile_name}</strong>
              <span style="color:var(--success);font-size:.82rem">${r.eligible_count} schemes eligible</span>
            </div>
          </div>
        `).join('')}
      </div>
    `;
    App.toast(`Batch complete: ${result.total_eligible_matches} matches`, 'success');
  } catch (e) { App.toast('Batch error: ' + e.message, 'error'); }
}

function loadAnalyticsTab(el) {
  const stats = window._cscStats || {};
  const trend = stats.monthly_trend || [];
  const maxVal = Math.max(...trend.map(t => Math.max(t.submitted, t.approved)), 1);

  el.innerHTML = `
    <div class="two-col fade-in">
      <div class="gov-card">
        <h3 style="font-weight:700;color:var(--text-dark);margin-bottom:1.25rem">Monthly Applications</h3>
        <div class="bar-chart">
          ${trend.map(t => `
            <div class="bar-group">
              <div class="bar primary" style="height:${(t.submitted / maxVal) * 130}px" title="Submitted: ${t.submitted}"></div>
              <div class="bar secondary" style="height:${(t.approved / maxVal) * 130}px" title="Approved: ${t.approved}"></div>
              <div class="bar-label">${t.month}</div>
            </div>
          `).join('')}
        </div>
        <div style="display:flex;gap:1rem;justify-content:center;margin-top:0.75rem">
          <span style="font-size:.72rem;color:var(--deep-blue)">■ Submitted</span>
          <span style="font-size:.72rem;color:var(--saffron)">■ Approved</span>
        </div>
      </div>
      <div class="gov-card">
        <h3 style="font-weight:700;color:var(--text-dark);margin-bottom:1.25rem">Scheme Distribution</h3>
        ${(stats.scheme_distribution || []).map(s => `
          <div style="display:flex;align-items:center;gap:10px;margin-bottom:.6rem">
            <div style="width:10px;height:10px;border-radius:2px;background:${s.color};flex-shrink:0"></div>
            <div style="flex:1;font-size:.82rem;color:var(--text-body)">${s.scheme}</div>
            <div style="font-weight:700;font-size:.85rem;color:var(--text-dark)">${s.count}</div>
            <div class="progress-bar" style="width:70px"><div class="progress-fill" style="width:${(s.count / 15 * 100)}%;background:${s.color}"></div></div>
          </div>
        `).join('')}
      </div>
    </div>
  `;
}
