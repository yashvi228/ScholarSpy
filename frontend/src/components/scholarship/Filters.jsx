import { useState } from 'react';
import './Filters.css';

const Filters = ({ onFilterChange, filters }) => {
  const [isOpen, setIsOpen] = useState(false);

  const categories = ['SC', 'ST', 'OBC', 'General', 'EWS', 'Minority'];
  const states = [
    'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh',
    'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand',
    'Karnataka', 'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur',
    'Meghalaya', 'Mizoram', 'Nagaland', 'Odisha', 'Punjab',
    'Rajasthan', 'Sikkim', 'Tamil Nadu', 'Telangana', 'Tripura',
    'Uttar Pradesh', 'Uttarakhand', 'West Bengal'
  ];

  const handleChange = (key, value) => {
    onFilterChange({ ...filters, [key]: value });
  };

  const clearFilters = () => {
    onFilterChange({
      category: '',
      state: '',
      min_amount: '',
      max_amount: '',
    });
  };

  return (
    <div className="filters-container">
      <button
        className="filters-toggle"
        onClick={() => setIsOpen(!isOpen)}
      >
        {isOpen ? 'Hide Filters' : 'Show Filters'}
      </button>

      {isOpen && (
        <div className="filters-panel">
          <div className="filter-group">
            <label>Category</label>
            <select
              value={filters.category || ''}
              onChange={(e) => handleChange('category', e.target.value)}
            >
              <option value="">All Categories</option>
              {categories.map((cat) => (
                <option key={cat} value={cat}>
                  {cat}
                </option>
              ))}
            </select>
          </div>

          <div className="filter-group">
            <label>State</label>
            <select
              value={filters.state || ''}
              onChange={(e) => handleChange('state', e.target.value)}
            >
              <option value="">All States</option>
              {states.map((state) => (
                <option key={state} value={state}>
                  {state}
                </option>
              ))}
            </select>
          </div>

          <div className="filter-group">
            <label>Minimum Amount (₹)</label>
            <input
              type="number"
              value={filters.min_amount || ''}
              onChange={(e) => handleChange('min_amount', e.target.value)}
              placeholder="0"
            />
          </div>

          <div className="filter-group">
            <label>Maximum Amount (₹)</label>
            <input
              type="number"
              value={filters.max_amount || ''}
              onChange={(e) => handleChange('max_amount', e.target.value)}
              placeholder="No limit"
            />
          </div>

          <button className="clear-filters" onClick={clearFilters}>
            Clear Filters
          </button>
        </div>
      )}
    </div>
  );
};

export default Filters;

