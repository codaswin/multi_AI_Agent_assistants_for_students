// frontend/src/services/api.js
import axios from 'axios';

// Create a centralized Axios instance
const api = axios.create({
  baseURL: 'http://localhost:8000/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
  // Increased timeout to 3 minutes to accommodate multi-agent sequential processing
  timeout: 180000, 
});

// Request Interceptor (Useful for adding Auth Tokens later)
api.interceptors.request.use(
  (config) => {
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response Interceptor (Global Error Handling)
api.interceptors.response.use(
  (response) => {
    return response.data; 
  },
  (error) => {
    console.error("API Error intercepted:", error.response?.data || error.message);
    return Promise.reject(error);
  }
);

export default api;