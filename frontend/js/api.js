/* Sahayak AI — API Client */
const API = {
  base: '/api/v1',
  async get(path) {
    const res = await fetch(`${this.base}${path}`);
    if (!res.ok) throw new Error(`API Error: ${res.status}`);
    return res.json();
  },
  async post(path, data) {
    const res = await fetch(`${this.base}${path}`, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    });
    if (!res.ok) throw new Error(`API Error: ${res.status}`);
    return res.json();
  },
  schemes: {
    list: (q) => API.get(`/schemes/${q ? '?search=' + q : ''}`),
    get: (id) => API.get(`/schemes/${id}`),
    categories: () => API.get('/schemes/categories')
  },
  beneficiaries: {
    list: () => API.get('/beneficiaries/'),
    get: (id) => API.get(`/beneficiaries/${id}`),
    create: (data) => API.post('/beneficiaries/', data)
  },
  eligibility: {
    check: (data) => API.post('/eligibility/check', data),
    batch: (data) => API.post('/eligibility/batch', data),
    quick: (data) => API.post('/eligibility/quick-check', data)
  },
  documents: {
    verify: (data) => API.post('/documents/verify', data),
    types: () => API.get('/documents/types')
  },
  alerts: {
    events: () => API.get('/alerts/events'),
    trigger: (data) => API.post('/alerts/trigger', data),
    history: () => API.get('/alerts/history')
  },
  csc: {
    dashboard: () => API.get('/csc/dashboard'),
    batch: (data) => API.post('/csc/batch-process', data),
    submit: (data) => API.post('/csc/submit-application', data)
  }
};
