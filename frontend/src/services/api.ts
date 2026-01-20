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
    getById: (id: number) => api.get(`/invoices/${id}`),
    delete: (id: number) => api.delete(`/invoices/${id}`),
    reprocess: (id: number) => api.post(`/invoices/${id}/reprocess`),
    getMetrics: () => api.get('/metrics'),
};

export const noteService = {
    getAll: (invoiceId: number) => api.get(`/invoices/${invoiceId}/notes`),
    create: (invoiceId: number, content: string) =>
        api.post(`/invoices/${invoiceId}/notes`, { content }),
    update: (noteId: number, content: string) =>
        api.put(`/notes/${noteId}`, { content }),
    delete: (noteId: number) => api.delete(`/notes/${noteId}`),
};

export const authService = {
    login: (credentials: any) => api.post('/auth/login', credentials),
};

export default api;
