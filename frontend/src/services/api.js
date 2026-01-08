import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    // Log error for debugging
    if (error.code === 'ERR_NETWORK' || error.message === 'Network Error') {
      console.error('Network error - Is the backend running at', API_BASE_URL, '?');
    } else {
      // Safely log error without trying to render objects
      const errorData = error.response?.data;
      const status = error.response?.status;
      
      if (errorData && typeof errorData === 'object') {
        try {
          console.error('API Error:', status, JSON.stringify(errorData, null, 2));
        } catch (e) {
          console.error('API Error:', status, 'Unable to stringify error data');
        }
      } else {
        console.error('API Error:', status, errorData || error.message);
      }
      
      // Special handling for 422 validation errors
      if (status === 422 && errorData?.detail) {
        console.error('Validation error details:', errorData.detail);
      }
    }
    
    if (error.response?.status === 401) {
      // Clear token and redirect to login
      localStorage.removeItem('token');
      // Don't redirect on login/register pages
      if (!window.location.pathname.includes('/login') && 
          !window.location.pathname.includes('/register')) {
        window.location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

export default api;

