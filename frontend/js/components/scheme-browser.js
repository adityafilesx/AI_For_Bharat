/* Sahayak AI — Scheme Browser (Gov Theme) */
function renderSchemeBrowser() {
  return `
    <div class="page-container">
      <div class="breadcrumb">
        <a href="#" onclick="App.navigate('landing');return false">Home</a>
        <span class="breadcrumb-sep">›</span>
        <span>Scheme Explorer</span>
      </div>
      <div class="section-header">
        <h2 class="section-title">📋 Scheme Explorer</h2>
        <p class="section-subtitle">Browse 15+ government schemes with structured eligibility rules and document requirements</p>
        <div class="section-divider"></div>
      </div>
      <div class="page-with-sidebar">
        <div class="sidebar">
          <div class="sidebar-title">Filter by Category</div>
          <div class="sidebar-item active" onclick="filterSchemeCategory('',this)">All Categories</div>
          <div class="sidebar-item" onclick="filterSchemeCategory('agriculture',this)">🌾 Agriculture</div>
          <div class="sidebar-item" onclick="filterSchemeCategory('health',this)">🏥 Health</div>
          <div class="sidebar-item" onclick="filterSchemeCategory('housing',this)">🏠 Housing</div>
          <div class="sidebar-item" onclick="filterSchemeCategory('employment',this)">💼 Employment</div>
          <div class="sidebar-item" onclick="filterSchemeCategory('women_child',this)">👩 Women & Child</div>
          <div class="sidebar-item" onclick="filterSchemeCategory('pension',this)">👴 Pension</div>
          <div class="sidebar-item" onclick="filterSchemeCategory('energy',this)">⚡ Energy</div>
          <div class="sidebar-item" onclick="filterSchemeCategory('skill_development',this)">🎓 Skill Development</div>
          <div class="sidebar-item" onclick="filterSchemeCategory('social_security',this)">🛡️ Social Security</div>
        </div>
        <div>
          <div class="search-bar">
            <input class="form-input" id="schemeSearch" placeholder="Search schemes..." oninput="searchSchemes()">
            <button class="btn btn-primary" onclick="searchSchemes()">Search</button>
          </div>
          <div id="schemeCount" style="font-size:.82rem;color:var(--text-muted);margin-bottom:1rem"></div>
          <div id="schemeList"><div class="loading-spinner"></div></div>
        </div>
      </div>
    </div>
  `;
}

let _currentSchemeCategory = '';

function filterSchemeCategory(cat, el) {
  _currentSchemeCategory = cat;
  document.querySelectorAll('.sidebar-item').forEach(s => s.classList.remove('active'));
  el.classList.add('active');
  searchSchemes();
}

async function initSchemeBrowser() {
  await searchSchemes();
}

async function searchSchemes() {
  const q = document.getElementById('schemeSearch')?.value || '';
  const cat = _currentSchemeCategory || '';
  try {
    let url = q ? `?search=${encodeURIComponent(q)}` : '';
    if (cat) url += `${url ? '&' : '?'}category=${cat}`;
    const data = await API.get(`/schemes/${url}`);
    const el = document.getElementById('schemeList');
    const countEl = document.getElementById('schemeCount');
    if (countEl) countEl.textContent = `Total ${data.total} schemes available`;
    if (!data.schemes.length) { el.innerHTML = '<p style="color:var(--text-muted)">No schemes found.</p>'; return; }
    el.innerHTML = `<div class="scheme-grid">${data.schemes.map(s => `
      <div class="scheme-card">
        <div class="scheme-name">${s.name}</div>
        <div class="scheme-name-hi">${s.name_hi || ''}</div>
        <div class="scheme-benefit">💰 ${s.benefit}</div>
        <div class="scheme-ministry">${s.ministry}</div>
        <div class="scheme-tags">
          <span class="scheme-tag">${s.category}</span>
          <span class="scheme-tag">${s.eligibility_rules?.length || 0} rules</span>
          <span class="scheme-tag">${s.required_documents?.length || 0} docs needed</span>
          ${s.csc_processable ? '<span class="scheme-tag" style="color:var(--success);border-color:var(--success)">CSC Processable</span>' : ''}
        </div>
        <details style="margin-top:.75rem">
          <summary style="cursor:pointer;font-size:.78rem;color:var(--link);font-weight:600">View Eligibility Rules</summary>
          <ul style="list-style:none;margin-top:.4rem">
            ${(s.eligibility_rules || []).map(r => `<li style="font-size:.78rem;color:var(--text-muted);padding:2px 0">• ${r.label}</li>`).join('')}
          </ul>
        </details>
        <details style="margin-top:.4rem">
          <summary style="cursor:pointer;font-size:.78rem;color:var(--link);font-weight:600">Required Documents</summary>
          <ul style="list-style:none;margin-top:.4rem">
            ${(s.required_documents || []).map(d => `<li style="font-size:.78rem;color:var(--text-muted);padding:2px 0">• ${d.label} ${d.mandatory ? '(mandatory)' : '(optional)'}</li>`).join('')}
          </ul>
        </details>
      </div>
    `).join('')}</div>`;
  } catch (e) { console.error(e); }
}
