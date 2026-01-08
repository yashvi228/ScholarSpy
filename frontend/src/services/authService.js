import api from './api';

export const authService = {
  async register(userData) {
    try {
      const response = await api.post('/auth/register', userData);
      if (response.data.access_token) {
        localStorage.setItem('token', response.data.access_token);
      }
      return response.data;
    } catch (error) {
      console.error('Registration API error:', error);
      // Re-throw to let AuthContext handle it
      throw error;
    }
  },

  async login(credentials) {
    try {
      console.log('authService: Sending login request to /auth/login');
      console.log('authService: Request payload:', { 
        email: credentials.email, 
        hasPassword: !!credentials.password 
      });
      
      // Validate input before sending
      if (!credentials.email || !credentials.password) {
        throw new Error('Email and password are required');
      }
      
      const response = await api.post('/auth/login', {
        email: String(credentials.email).trim(),
        password: String(credentials.password),
      });
      
      console.log('authService: Login response received:', {
        hasToken: !!response.data?.access_token,
        tokenType: response.data?.token_type
      });
      
      if (response.data?.access_token) {
        localStorage.setItem('token', response.data.access_token);
        console.log('authService: Token saved to localStorage');
      } else {
        console.warn('authService: No access token in response');
      }
      return response.data;
    } catch (error) {
      // Log error details safely (without rendering objects)
      const status = error.response?.status;
      const statusText = error.response?.statusText;
      const errorData = error.response?.data;
      
      console.error('authService: Login API error - Status:', status, 'StatusText:', statusText);
      
      if (errorData) {
        try {
          const errorStr = JSON.stringify(errorData);
          console.error('authService: Error data:', errorStr);
        } catch (e) {
          console.error('authService: Error data (unable to stringify)');
        }
      }
      
      // Re-throw to let AuthContext handle it
      throw error;
    }
  },

  logout() {
    localStorage.removeItem('token');
    window.location.href = '/login';
  },

  getToken() {
    return localStorage.getItem('token');
  },

  isAuthenticated() {
    return !!localStorage.getItem('token');
  },
};

