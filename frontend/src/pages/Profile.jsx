import { useAuth } from '../context/AuthContext';
import ProfileForm from '../components/profile/ProfileForm';
import Loader from '../components/common/Loader';
import './Profile.css';

const Profile = () => {
  const { user, loading, isAuthenticated } = useAuth();

  if (!isAuthenticated) {
    return (
      <div className="profile-container">
        <div className="profile-message">
          <h2>Please log in to view your profile</h2>
        </div>
      </div>
    );
  }

  if (loading) {
    return <Loader />;
  }

  return (
    <div className="profile-container">
      <div className="profile-header">
        <h1>My Profile</h1>
        <div className="profile-info">
          <div className="info-item">
            <span className="info-label">Email:</span>
            <span className="info-value">{user?.email}</span>
          </div>
          {user?.created_at && (
            <div className="info-item">
              <span className="info-label">Member since:</span>
              <span className="info-value">
                {new Date(user.created_at).toLocaleDateString('en-IN', {
                  year: 'numeric',
                  month: 'long',
                })}
              </span>
            </div>
          )}
        </div>
      </div>

      <ProfileForm />
    </div>
  );
};

export default Profile;

