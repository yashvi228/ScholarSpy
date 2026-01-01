import { useState, useEffect } from 'react';
import { scholarshipService } from '../services/scholarshipService';
import ScholarshipCard from '../components/scholarship/ScholarshipCard';
import SearchBar from '../components/scholarship/SearchBar';
import Filters from '../components/scholarship/Filters';
import Loader from '../components/common/Loader';
import './Home.css';

const Home = () => {
  const [scholarships, setScholarships] = useState([]);
  const [loading, setLoading] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const [filters, setFilters] = useState({
    category: '',
    state: '',
    min_amount: '',
    max_amount: '',
  });
  const [page, setPage] = useState(1);

  useEffect(() => {
    loadScholarships();
  }, [searchQuery, filters, page]);

  const loadScholarships = async () => {
    try {
      setLoading(true);
      const params = {
        query: searchQuery || undefined,
        category: filters.category || undefined,
        state: filters.state || undefined,
        min_amount: filters.min_amount || undefined,
        max_amount: filters.max_amount || undefined,
        page,
        page_size: 20,
      };

      // Remove undefined values
      Object.keys(params).forEach(
        (key) => params[key] === undefined && delete params[key]
      );

      const data = await scholarshipService.search(params);
      setScholarships(data);
    } catch (error) {
      console.error('Error loading scholarships:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = (query) => {
    setSearchQuery(query);
    setPage(1);
  };

  const handleFilterChange = (newFilters) => {
    setFilters(newFilters);
    setPage(1);
  };

  return (
    <div className="home-container">
      <div className="home-hero">
        <h1>Find Your Perfect Scholarship</h1>
        <p>Search through thousands of scholarships tailored to your profile</p>
      </div>

      <div className="home-content">
        <SearchBar onSearch={handleSearch} />

        <Filters filters={filters} onFilterChange={handleFilterChange} />

        {loading ? (
          <Loader />
        ) : scholarships.length === 0 ? (
          <div className="no-results">
            <p>No scholarships found. Try adjusting your search or filters.</p>
          </div>
        ) : (
          <>
            <div className="results-header">
              <h2>Found {scholarships.length} scholarships</h2>
            </div>
            <div className="scholarships-grid">
              {scholarships.map((scholarship) => (
                <ScholarshipCard key={scholarship.id} scholarship={scholarship} />
              ))}
            </div>
          </>
        )}
      </div>
    </div>
  );
};

export default Home;

