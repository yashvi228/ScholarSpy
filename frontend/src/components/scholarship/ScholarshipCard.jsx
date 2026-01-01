import { Link } from 'react-router-dom';
import './ScholarshipCard.css';

const ScholarshipCard = ({ scholarship }) => {
  const formatAmount = (amount) => {
    if (!amount) return 'Not specified';
    return `₹${amount.toLocaleString('en-IN')}`;
  };

  const formatDate = (date) => {
    if (!date) return 'Not specified';
    return new Date(date).toLocaleDateString('en-IN', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
    });
  };

  return (
    <div className="scholarship-card">
      <div className="scholarship-header">
        <h3 className="scholarship-title">{scholarship.title}</h3>
        {scholarship.eligibility_score && (
          <div className="eligibility-badge">
            {Math.round(scholarship.eligibility_score * 100)}% Match
          </div>
        )}
      </div>
      
      <div className="scholarship-provider">
        <span className="provider-label">Provider:</span>
        <span className="provider-name">{scholarship.provider}</span>
      </div>
      
      <p className="scholarship-description">
        {scholarship.description?.substring(0, 150)}
        {scholarship.description?.length > 150 && '...'}
      </p>
      
      <div className="scholarship-details">
        <div className="detail-item">
          <span className="detail-label">Amount:</span>
          <span className="detail-value">{formatAmount(scholarship.amount)}</span>
        </div>
        
        {scholarship.category && (
          <div className="detail-item">
            <span className="detail-label">Category:</span>
            <span className="detail-value">{scholarship.category}</span>
          </div>
        )}
        
        {scholarship.state && (
          <div className="detail-item">
            <span className="detail-label">State:</span>
            <span className="detail-value">{scholarship.state}</span>
          </div>
        )}
        
        <div className="detail-item">
          <span className="detail-label">Deadline:</span>
          <span className="detail-value">{formatDate(scholarship.application_deadline)}</span>
        </div>
      </div>
      
      <div className="scholarship-actions">
        <Link
          to={`/scholarship/${scholarship.id}`}
          className="btn-primary"
        >
          View Details
        </Link>
        {scholarship.application_link && (
          <a
            href={scholarship.application_link}
            target="_blank"
            rel="noopener noreferrer"
            className="btn-secondary"
          >
            Apply Now
          </a>
        )}
      </div>
    </div>
  );
};

export default ScholarshipCard;

