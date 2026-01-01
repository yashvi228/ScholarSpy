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
      setScholarships(data);
    } catch (error) {
      console.error('Error loading recommendations:', error);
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
        <h1>Welcome back, {user?.full_name || user?.email}!</h1>
        <p>Here are your personalized scholarship recommendations</p>
      </div>

      {scholarships.length === 0 ? (
        <div className="no-results">
          <p>No recommendations available at the moment.</p>
          <p>Complete your profile to get better recommendations!</p>
        </div>
      ) : (
        <div className="scholarships-grid">
          {scholarships.map((scholarship) => (
            <ScholarshipCard key={scholarship.id} scholarship={scholarship} />
          ))}
        </div>
      )}
    </div>
  );
};

export default Dashboard;

