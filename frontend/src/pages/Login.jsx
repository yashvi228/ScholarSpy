import { useState, useEffect } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { safeErrorToString } from '../utils/errorHandler';
import './Login.css';

const Login = () => {
  const [formData, setFormData] = useState({
    email: '',
    password: '',
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const { login } = useAuth();
  const navigate = useNavigate();

  // Safety check: ensure error is always a string
  useEffect(() => {
    if (error && typeof error !== 'string') {
      console.warn('Login: Error state is not a string, converting...', error);
      setError(safeErrorToString(error) || 'An error occurred');
    }
  }, [error]);

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
    setError('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      console.log('Login attempt with:', { email: formData.email });
      const result = await login(formData);
      console.log('Login result:', result);
      
      setLoading(false);

      if (result && result.success) {
        console.log('Login successful, navigating to dashboard');
        navigate('/dashboard');
      } else {
        // Use safe error handler to ensure error is always a string
        let errorMessage = 'Login failed. Please check your credentials.';
        
        if (result?.error) {
          const converted = safeErrorToString(result.error);
          // Double-check it's a string
          if (typeof converted === 'string') {
            errorMessage = converted;
          }
        }
        
        console.error('Login failed:', errorMessage);
        // Ensure we're setting a string, never an object
        setError(String(errorMessage));
      }
    } catch (err) {
      console.error('Login exception:', err);
      setLoading(false);
      // Ensure error is always a string before setting state
      const errorMessage = safeErrorToString(err);
      // Double-check and force to string
      setError(typeof errorMessage === 'string' ? errorMessage : 'Login failed. Please try again.');
    }
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <h1>Welcome Back</h1>
        <p className="subtitle">Sign in to your ScholarLens account</p>

        {error && (
          <div className="error-message">
            {typeof error === 'string' ? error : 'An error occurred. Please try again.'}
          </div>
        )}

        <form onSubmit={handleSubmit} className="login-form">
          <div className="form-group">
            <label>Email</label>
            <input
              type="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              required
              placeholder="your.email@example.com"
            />
          </div>

          <div className="form-group">
            <label>Password</label>
            <input
              type="password"
              name="password"
              value={formData.password}
              onChange={handleChange}
              required
              placeholder="Enter your password"
            />
          </div>

          <button type="submit" className="login-button" disabled={loading}>
            {loading ? 'Signing in...' : 'Sign In'}
          </button>
        </form>

        <p className="signup-link">
          Don't have an account? <Link to="/register">Sign up</Link>
        </p>
      </div>
    </div>
  );
};

export default Login;

