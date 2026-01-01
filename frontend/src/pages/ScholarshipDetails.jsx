import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { scholarshipService } from '../services/scholarshipService';
import Loader from '../components/common/Loader';
import './ScholarshipDetails.css';

const ScholarshipDetails = () => {
  const { id } = useParams();
  const [scholarship, setScholarship] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    loadScholarship();
  }, [id]);

  const loadScholarship = async () => {
    try {
      setLoading(true);
      const data = await scholarshipService.getById(id);
      setScholarship(data);
    } catch (err) {
      setError('Scholarship not found');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <Loader />;
  }

  if (error || !scholarship) {
    return (
      <div className="details-container">
        <div className="error-message">{error || 'Scholarship not found'}</div>
      </div>
    );
  }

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
    <div className="details-container">
      <div className="scholarship-details">
        <div className="details-header">
          <h1>{scholarship.title}</h1>
          {scholarship.eligibility_score && (
            <div className="eligibility-badge-large">
              {Math.round(scholarship.eligibility_score * 100)}% Match
            </div>
          )}
        </div>

        <div className="details-section">
          <h2>Provider</h2>
          <p className="provider-name">{scholarship.provider}</p>
        </div>

        <div className="details-section">
          <h2>Description</h2>
          <p>{scholarship.description}</p>
        </div>

        <div className="details-grid">
          <div className="detail-item">
            <span className="detail-label">Amount</span>
            <span className="detail-value">{formatAmount(scholarship.amount)}</span>
          </div>

          {scholarship.category && (
            <div className="detail-item">
              <span className="detail-label">Category</span>
              <span className="detail-value">{scholarship.category}</span>
            </div>
          )}

          {scholarship.state && (
            <div className="detail-item">
              <span className="detail-label">State</span>
              <span className="detail-value">{scholarship.state}</span>
            </div>
          )}

          <div className="detail-item">
            <span className="detail-label">Deadline</span>
            <span className="detail-value">{formatDate(scholarship.application_deadline)}</span>
          </div>
        </div>

        {scholarship.eligibility_criteria && (
          <div className="details-section">
            <h2>Eligibility Criteria</h2>
            <p>{scholarship.eligibility_criteria}</p>
          </div>
        )}

        {scholarship.tags && scholarship.tags.length > 0 && (
          <div className="details-section">
            <h2>Tags</h2>
            <div className="tags-container">
              {scholarship.tags.map((tag, index) => (
                <span key={index} className="tag">
                  {tag}
                </span>
              ))}
            </div>
          </div>
        )}

        <div className="details-actions">
          {scholarship.application_link && (
            <a
              href={scholarship.application_link}
              target="_blank"
              rel="noopener noreferrer"
              className="apply-button"
            >
              Apply Now
            </a>
          )}
          <a
            href={scholarship.source_url}
            target="_blank"
            rel="noopener noreferrer"
            className="source-button"
          >
            View Source
          </a>
        </div>
      </div>
    </div>
  );
};

export default ScholarshipDetails;

