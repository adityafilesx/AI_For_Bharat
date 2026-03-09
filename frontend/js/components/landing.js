/* Sahayak AI — Landing Page (Gov Theme) */
function renderLanding() {
  return `
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-badge fade-in">🇮🇳 AI FOR BHARAT — HACKATHON 2024</div>
        <h1 class="hero-title fade-in fade-in-delay-1">
          Every Eligible Indian,<br>
          <span class="highlight">Every Rightful Scheme.</span>
        </h1>
        <p class="hero-subtitle fade-in fade-in-delay-2">
          Sahayak AI is not a chatbot. It's a <strong>proactive eligibility infrastructure</strong> 
          that pushes scheme alerts before citizens need to ask — and ensures they arrive at the 
          counter with exactly the right documents.
        </p>
        <div class="fade-in fade-in-delay-3" style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
          <button class="btn btn-primary btn-lg" onclick="App.navigate('alerts')">
            🚀 See Proactive Alerts Demo
          </button>
          <button class="btn btn-secondary btn-lg" style="background:rgba(255,255,255,0.15);color:#fff;border-color:rgba(255,255,255,0.3)" onclick="App.navigate('csc')">
            🖥️ CSC Dashboard
          </button>
        </div>
      </div>
    </div>

    <div class="page-container">
      <!-- Problem Statement -->
      <div class="section-header fade-in">
        <h2 class="section-title">Three Gaps We Solve</h2>
        <p class="section-subtitle">Over 1,000 schemes exist. Fewer than 30% of eligible citizens access them.</p>
        <div class="section-divider"></div>
      </div>
      <div class="stats-grid fade-in">
        <div class="stat-card"><div class="stat-icon">🔍</div><div class="stat-number">1,000+</div><div class="stat-label">Government Schemes</div></div>
        <div class="stat-card"><div class="stat-icon">🚫</div><div class="stat-number">70%</div><div class="stat-label">Eligible but Unreached</div></div>
        <div class="stat-card"><div class="stat-icon">📄</div><div class="stat-number">#1</div><div class="stat-label">Document Errors = Top Rejection Cause</div></div>
        <div class="stat-card"><div class="stat-icon">🌐</div><div class="stat-number">5L+</div><div class="stat-label">CSC Centres (Last Mile)</div></div>
      </div>

      <!-- Demo Flows -->
      <div class="section-header fade-in" style="margin-top:2.5rem">
        <h2 class="section-title">Demo Flows</h2>
        <p class="section-subtitle">Four demonstrations that prove each differentiator.</p>
        <div class="section-divider"></div>
      </div>
      <div class="demo-grid fade-in">
        <div class="demo-card" onclick="App.navigate('alerts')">
          <div class="demo-card-icon">🔔</div>
          <h3 class="demo-card-title">Proactive Alert Engine</h3>
          <p class="demo-card-desc">Register a life event → rule engine matches eligible schemes → notifications dispatched automatically in local language.</p>
          <span class="demo-card-tag">PUSH MODEL</span>
        </div>
        <div class="demo-card" onclick="App.navigate('beneficiary')">
          <div class="demo-card-icon">🎤</div>
          <h3 class="demo-card-title">Code-Switched Voice Query</h3>
          <p class="demo-card-desc">Speak in mixed Hindi-English. STT handles code-switching. Intent classified. Scheme matched. Action steps returned.</p>
          <span class="demo-card-tag">MULTILINGUAL STT</span>
        </div>
        <div class="demo-card" onclick="App.navigate('documents')">
          <div class="demo-card-icon">📋</div>
          <h3 class="demo-card-title">Document Gap Analysis</h3>
          <p class="demo-card-desc">Upload documents → OCR extraction → field-level cross-check → gap report with specific remediation steps.</p>
          <span class="demo-card-tag">PRE-APPLICATION AUDIT</span>
        </div>
        <div class="demo-card" onclick="App.navigate('csc')">
          <div class="demo-card-icon">🖥️</div>
          <h3 class="demo-card-title">CSC Operator Dashboard</h3>
          <p class="demo-card-desc">Manage beneficiary profiles, run batch eligibility checks, generate checklists, track applications — works offline.</p>
          <span class="demo-card-tag">OFFLINE-FIRST</span>
        </div>
      </div>

      <!-- Architecture -->
      <div class="section-header fade-in" style="margin-top:2.5rem">
        <h2 class="section-title">System Architecture</h2>
        <div class="section-divider"></div>
      </div>
      <div class="arch-diagram fade-in">
        <div class="arch-layer">
          <div class="arch-layer-title">📥 Ingestion Layer</div>
          <div class="arch-components">
            <div class="arch-comp">Life Event APIs</div>
            <div class="arch-comp">CSC Operator App</div>
            <div class="arch-comp">IVR / SMS Gateway</div>
            <div class="arch-comp">WhatsApp WABA</div>
          </div>
        </div>
        <div class="arch-arrow">⬇️</div>
        <div class="arch-layer">
          <div class="arch-layer-title">🧠 Intelligence Layer</div>
          <div class="arch-components">
            <div class="arch-comp">Code-Switched STT (Whisper ft.)</div>
            <div class="arch-comp">Proactive Eligibility Engine</div>
            <div class="arch-comp">LLM Intent Layer (Llama 3)</div>
            <div class="arch-comp">Document Verification (OCR)</div>
          </div>
        </div>
        <div class="arch-arrow">⬇️</div>
        <div class="arch-layer">
          <div class="arch-layer-title">💾 Data Layer</div>
          <div class="arch-components">
            <div class="arch-comp">Scheme DB (15+ schemes)</div>
            <div class="arch-comp">Beneficiary Profiles (encrypted)</div>
            <div class="arch-comp">Document Store</div>
            <div class="arch-comp">Rule Engine (JSON DSL)</div>
          </div>
        </div>
        <div class="arch-arrow">⬇️</div>
        <div class="arch-layer">
          <div class="arch-layer-title">📤 Delivery Layer</div>
          <div class="arch-components">
            <div class="arch-comp">IVR (Exotel)</div>
            <div class="arch-comp">WhatsApp (WABA)</div>
            <div class="arch-comp">SMS</div>
            <div class="arch-comp">CSC App</div>
          </div>
        </div>
      </div>

      <!-- Differentiators -->
      <div class="section-header fade-in" style="margin-top:2.5rem">
        <h2 class="section-title">Core Differentiators</h2>
        <div class="section-divider"></div>
      </div>
      <div class="demo-grid fade-in" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">
        <div class="gov-card"><h4 style="margin-bottom:.4rem;color:var(--text-dark)">🔄 Push, Not Pull</h4><p style="font-size:.82rem;color:var(--text-muted)">Alerts reach citizens before they ask. Life events trigger scheme matching automatically.</p></div>
        <div class="gov-card"><h4 style="margin-bottom:.4rem;color:var(--text-dark)">📄 Document Pre-Audit</h4><p style="font-size:.82rem;color:var(--text-muted)">Catches name mismatches, expired certificates, and missing fields before the counter.</p></div>
        <div class="gov-card"><h4 style="margin-bottom:.4rem;color:var(--text-dark)">🗣️ Code-Switched STT</h4><p style="font-size:.82rem;color:var(--text-muted)">Fine-tuned Whisper handles Hindi-English mixing at phoneme level. Target: &lt;18% WER.</p></div>
        <div class="gov-card"><h4 style="margin-bottom:.4rem;color:var(--text-dark)">📡 True Offline</h4><p style="font-size:.82rem;color:var(--text-muted)">Scheme DB + rule engine + STT run on-device. Only sync needs connectivity.</p></div>
        <div class="gov-card"><h4 style="margin-bottom:.4rem;color:var(--text-dark)">🏪 CSC Integration</h4><p style="font-size:.82rem;color:var(--text-muted)">Built for 5L+ CSC operators: batch processing, saved profiles, camp mode.</p></div>
        <div class="gov-card"><h4 style="margin-bottom:.4rem;color:var(--text-dark)">🔒 Auditable Rules</h4><p style="font-size:.82rem;color:var(--text-muted)">JSON rule DSL. Versioned. Updatable without code deploy. No black box.</p></div>
      </div>

      <!-- Footer -->
      <div class="gov-footer" style="margin:2.5rem -2rem -2rem -2rem">
        <p>🏛️ <strong>सहायक AI</strong> — Proactive Government Scheme Access Platform</p>
        <p style="margin-top:0.5rem">Built for <a href="#">AI for Bharat Hackathon 2024</a> | Ministry of Electronics & IT</p>
        <p style="margin-top:0.25rem;font-size:0.7rem;color:rgba(255,255,255,0.5)">Prototype for demonstration purposes only</p>
      </div>
    </div>
  `;
}
