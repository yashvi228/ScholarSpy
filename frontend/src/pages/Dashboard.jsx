import { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { scholarshipService } from '../services/scholarshipService';
import ScholarshipCard from '../components/scholarship/ScholarshipCard';
import Loader from '../components/common/Loader';
import './Dashboard.css';

const Dashboard = () => {
  const { user, isAuthenticated } = useAuth();
  const [scholarships, setScholarships] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (isAuthenticated) {
      loadRecommended();
    } else {
      setLoading(false);
    }
  }, [isAuthenticated]);

  const loadRecommended = async () => {
    try {
      setLoading(true);
      const data = await scholarshipService.getRecommended(20);
      // Ensure data is an array
      if (Array.isArray(data)) {
        setScholarships(data);
      } else if (data && Array.isArray(data.results)) {
        setScholarships(data.results);
      } else if (data && Array.isArray(data.scholarships)) {
        setScholarships(data.scholarships);
      } else {
        setScholarships([]);
      }
    } catch (error) {
      console.error('Error loading recommendations:', error);
      // Set empty array on error instead of leaving it undefined
      setScholarships([]);
    } finally {
      setLoading(false);
    }
  };

  if (!isAuthenticated) {
    return (
      <div className="dashboard-container">
        <div className="dashboard-message">
          <h2>Please log in to view your personalized dashboard</h2>
          <p>Get personalized scholarship recommendations based on your profile.</p>
        </div>
      </div>
    );
  }

  if (loading) {
    return <Loader />;
  }

  return (
    <div className="dashboard-container">
      <div className="dashboard-header">
        <h1>Welcome back, {user?.full_name || user?.email || 'User'}!</h1>
        <p>Here are your personalized scholarship recommendations</p>
      </div>

      {scholarships.length === 0 ? (
        <div className="no-results">
          <p>No recommendations available at the moment.</p>
          <p>Complete your profile to get better recommendations!</p>
          <p style={{ marginTop: '1rem', fontSize: '0.9rem', color: '#666' }}>
            You can also <a href="/" style={{ color: '#007bff' }}>search for scholarships</a> manually.
          </p>
        </div>
      ) : (
        <div className="scholarships-grid">
          {scholarships.map((scholarship, index) => (
            <ScholarshipCard 
              key={scholarship.id || scholarship._id || `scholarship-${index}`} 
              scholarship={scholarship} 
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default Dashboard;

