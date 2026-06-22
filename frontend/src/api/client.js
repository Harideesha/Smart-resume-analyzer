import axios from 'axios';

const api = axios.create({ baseURL: '/api/v1' });

export const analyzeResume = (file) => {
  const form = new FormData();
  form.append('file', file);
  return api.post('/analyze', form, {
    headers: { 'Content-Type': 'multipart/form-data' },
    timeout: 120000,
  });
};

export const matchJob = (jobDescription) =>
  api.post('/match', { job_description: jobDescription }, { timeout: 120000 });

export const clearResume = () => api.delete('/resume');

export const healthCheck = () => axios.get('/health');
