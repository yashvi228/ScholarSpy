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
        // Only include query if it's not empty
        ...(searchQuery && searchQuery.trim() ? { query: searchQuery.trim() } : {}),
        ...(filters.category ? { category: filters.category } : {}),
        ...(filters.state ? { state: filters.state } : {}),
        ...(filters.min_amount ? { min_amount: parseFloat(filters.min_amount) } : {}),
        ...(filters.max_amount ? { max_amount: parseFloat(filters.max_amount) } : {}),
        page,
        page_size: 20,
      };

      console.log('Search params:', params);

      const data = await scholarshipService.search(params);
      
      // Handle different response formats
      let scholarshipsList = [];
      if (Array.isArray(data)) {
        scholarshipsList = data;
      } else if (data && Array.isArray(data.results)) {
        scholarshipsList = data.results;
      } else if (data && Array.isArray(data.scholarships)) {
        scholarshipsList = data.scholarships;
      } else if (data && data.items && Array.isArray(data.items)) {
        scholarshipsList = data.items;
      }
      
      console.log('Found scholarships:', scholarshipsList.length);
      setScholarships(scholarshipsList);
    } catch (error) {
      console.error('Error loading scholarships:', error);
      setScholarships([]);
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
            <p>
              {searchQuery 
                ? `No scholarships found matching "${searchQuery}". Try adjusting your search or filters.`
                : 'No scholarships found. Try adjusting your filters.'}
            </p>
          </div>
        ) : (
          <>
            <div className="results-header">
              <h2>
                Found {scholarships.length} scholarship{scholarships.length !== 1 ? 's' : ''}
                {searchQuery && ` for "${searchQuery}"`}
              </h2>
            </div>
            <div className="scholarships-grid">
              {scholarships.map((scholarship, index) => (
                <ScholarshipCard 
                  key={scholarship.id || scholarship._id || `scholarship-${index}`} 
                  scholarship={scholarship} 
                />
              ))}
            </div>
          </>
        )}
      </div>
    </div>
  );
};

export default Home;

