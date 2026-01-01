import api from './api';

export const scholarshipService = {
  async search(params = {}) {
    const response = await api.get('/scholarships/', { params });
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

