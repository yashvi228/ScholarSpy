import { createContext, useContext, useState, useEffect } from 'react';
import { authService } from '../services/authService';
import api from '../services/api';
import { safeErrorToString } from '../utils/errorHandler';

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check if user is authenticated on mount
    if (authService.isAuthenticated()) {
      fetchUserProfile();
    } else {
      setLoading(false);
    }
  }, []);

  const fetchUserProfile = async () => {
    try {
      const response = await api.get('/users/me');
      setUser(response.data);
    } catch (error) {
      console.error('Error fetching user profile:', error);
      // Don't logout on profile fetch failure - token is still valid
      // Just create a minimal user object from the token
      const token = authService.getToken();
      if (token) {
        try {
          // Try to decode token to get email (basic approach)
          const payload = JSON.parse(atob(token.split('.')[1]));
          setUser({
            email: payload.sub || payload.email || 'user@example.com',
            full_name: payload.sub || 'User'
          });
        } catch (e) {
          // If token decode fails, set a minimal user
          setUser({
            email: 'user@example.com',
            full_name: 'User'
          });
        }
      } else {
        // Only logout if there's no token
      authService.logout();
      }
    } finally {
      setLoading(false);
    }
  };

  const login = async (credentials) => {
    try {
      console.log('AuthContext: Attempting login for:', credentials.email);
      await authService.login(credentials);
      console.log('AuthContext: Login service call successful, fetching profile...');
      
      // Try to fetch profile, but don't fail login if it doesn't work
      try {
      await fetchUserProfile();
        console.log('AuthContext: Profile fetched, login complete');
      } catch (profileError) {
        // Profile fetch might fail if user endpoint isn't fully implemented
        // This is okay, we still have the token and can create a minimal user
        console.log('AuthContext: Profile fetch failed, but login succeeded:', profileError);
        const token = authService.getToken();
        if (token) {
          try {
            const payload = JSON.parse(atob(token.split('.')[1]));
            setUser({
              email: payload.sub || credentials.email,
              full_name: payload.sub || credentials.email.split('@')[0]
            });
          } catch (e) {
            setUser({
              email: credentials.email,
              full_name: credentials.email.split('@')[0]
            });
          }
        }
      }
      
      return { success: true };
    } catch (error) {
      console.error('AuthContext: Login error:', error);
      // Use safe error handler to ensure we always get a string
      let errorMessage = safeErrorToString(error);
      
      // Double-check it's a string, never an object
      if (typeof errorMessage !== 'string') {
        errorMessage = 'Login failed. Please try again.';
      }
      
      console.error('AuthContext: Error message:', errorMessage);
      
      return {
        success: false,
        error: errorMessage,
      };
    }
  };

  const register = async (userData) => {
    try {
      console.log('Attempting registration with:', { email: userData.email, full_name: userData.full_name });
      const response = await authService.register(userData);
      console.log('Registration successful, response:', response);
      
      // After registration, try to fetch profile, but don't fail if it doesn't work
      try {
        await fetchUserProfile();
      } catch (profileError) {
        // Profile fetch might fail if user endpoint isn't fully implemented
        // This is okay, we still have the token
        console.log('Profile fetch failed, but registration succeeded:', profileError);
      }
      return { success: true };
    } catch (error) {
      // Use safe error handler to ensure we always get a string
      let errorMessage = safeErrorToString(error);
      
      // Special handling for network errors
      if (error.code === 'ERR_NETWORK' || error.message === 'Network Error') {
        errorMessage = 'Cannot connect to backend server. Please make sure the backend is running at http://localhost:8000';
      }
      
      return {
        success: false,
        error: errorMessage || 'Registration failed. Please try again.',
      };
    }
  };

  const logout = () => {
    authService.logout();
    setUser(null);
  };

  const updateUser = async (userData) => {
    try {
      const response = await api.put('/users/me', userData);
      setUser(response.data);
      return { success: true };
    } catch (error) {
      return {
        success: false,
        error: error.response?.data?.detail || 'Update failed',
      };
    }
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        loading,
        login,
        register,
        logout,
        updateUser,
        isAuthenticated: authService.isAuthenticated(),
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
};

