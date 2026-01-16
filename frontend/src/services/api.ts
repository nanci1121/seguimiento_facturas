import axios from 'axios';

const api = axios.create({
    baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000/api',
});

// Add token if exists
api.interceptors.request.use((config) => {
    const token = localStorage.getItem('token');
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
});

export const invoiceService = {
    upload: (file: File) => {
        const formData = new FormData();
        formData.append('file', file);
        return api.post('/invoices/upload', formData, {
            headers: { 'Content-Type': 'multipart/form-data' },
        });
    },
    getAll: () => api.get('/invoices'),
    getMetrics: () => api.get('/metrics'),
};

export const authService = {
    login: (credentials: any) => api.post('/auth/login', credentials),
};

export default api;
