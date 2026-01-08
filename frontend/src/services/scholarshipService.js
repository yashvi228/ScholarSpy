import api from './api';

export const scholarshipService = {
  async search(params = {}) {
    // Clean up params - remove empty strings and undefined values
    const cleanParams = {};
    Object.keys(params).forEach(key => {
      const value = params[key];
      if (value !== undefined && value !== null && value !== '') {
        cleanParams[key] = value;
      }
    });
    
    console.log('ScholarshipService: Sending search request with params:', cleanParams);
    const response = await api.get('/scholarships/', { params: cleanParams });
    console.log('ScholarshipService: Received response:', {
      dataType: Array.isArray(response.data) ? 'array' : typeof response.data,
      length: Array.isArray(response.data) ? response.data.length : 'N/A'
    });
    return response.data;
  },

  async getById(id) {
    const response = await api.get(`/scholarships/${id}`);
    return response.data;
  },

  async getRecommended(limit = 10) {
    const response = await api.get('/scholarships/recommended/list', {
      params: { limit },
    });
    return response.data;
  },
};

