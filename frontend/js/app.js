/* Sahayak AI — Main App Controller */
const App = {
    currentPage: 'landing',

    init() {
        this.setupNav();
        this.navigate('landing');
    },

    setupNav() {
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                this.navigate(link.dataset.page);
            });
        });
        document.getElementById('mobileMenuBtn')?.addEventListener('click', () => {
            document.getElementById('navLinks').classList.toggle('open');
        });
        document.getElementById('offlineToggle')?.addEventListener('click', () => {
            const badge = document.getElementById('offlineBadge');
            const isOffline = badge.style.display !== 'none';
            badge.style.display = isOffline ? 'none' : 'flex';
            this.toast(isOffline ? 'Back online — syncing data...' : 'Offline mode enabled — using cached data', isOffline ? 'success' : 'info');
        });
    },

    navigate(page) {
        this.currentPage = page;
        document.querySelectorAll('.nav-link').forEach(l => l.classList.toggle('active', l.dataset.page === page));
        document.getElementById('navLinks')?.classList.remove('open');

        const main = document.getElementById('mainContent');
        main.style.opacity = '0';

        setTimeout(() => {
            switch (page) {
                case 'landing': main.innerHTML = renderLanding(); break;
                case 'alerts': main.innerHTML = renderAlerts(); initAlerts(); break;
                case 'beneficiary': main.innerHTML = renderBeneficiary(); break;
                case 'documents': main.innerHTML = renderDocumentAudit(); initDocumentAudit(); break;
                case 'csc': main.innerHTML = renderCSCDashboard(); initCSCDashboard(); break;
                case 'schemes': main.innerHTML = renderSchemeBrowser(); initSchemeBrowser(); break;
                default: main.innerHTML = renderLanding();
            }
            main.style.opacity = '1';
            main.style.transition = 'opacity 0.3s ease';
            window.scrollTo({ top: 0, behavior: 'smooth' });
        }, 150);
    },

    toast(message, type = 'info') {
        const container = document.getElementById('toastContainer');
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        const icons = { success: '✅', error: '❌', info: 'ℹ️' };
        toast.innerHTML = `<span>${icons[type] || 'ℹ️'}</span> ${message}`;
        container.appendChild(toast);
        setTimeout(() => { toast.style.opacity = '0'; setTimeout(() => toast.remove(), 300); }, 4000);
    }
};

document.addEventListener('DOMContentLoaded', () => App.init());
