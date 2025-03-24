import axios from 'axios';
import { AuthResponse, User } from '../types';

const API_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  withCredentials: true,  // Important for CORS with credentials
});

// Add request interceptor to include auth token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Add response interceptor for better error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error.response?.data || error.message);
    throw error;
  }
);

export interface Query {
  id: number;
  natural_language: string;
  sql_query: string;
  result: string;
  created_at: string;
  user_id: number;
}

export interface LoginResponse {
  access_token: string;
  token_type: string;
}

export const auth = {
  login: async (username: string, password: string): Promise<AuthResponse> => {
    try {
      const formData = new FormData();
      formData.append('username', username);
      formData.append('password', password);
      
      const response = await api.post('/token', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });
      
      // Store the token in localStorage
      localStorage.setItem('token', response.data.access_token);
      
      return response.data;
    } catch (error) {
      console.error('Login error:', error);
      throw error;
    }
  },
  
  register: async (username: string, password: string): Promise<User> => {
    try {
      const response = await api.post('/auth/register', {
        username,
        password,
      });
      return response.data;
    } catch (error) {
      console.error('Registration error:', error);
      throw error;
    }
  },
  
  getCurrentUser: async (): Promise<User> => {
    const response = await api.get('/users/me');
    return response.data;
  },
};

export const queries = {
  create: async (query: string) => {
    const response = await api.post('/queries', { natural_language: query });
    return response.data;
  },
  
  getAll: async () => {
    const response = await api.get('/queries');
    return response.data;
  },
  
  getById: async (id: string) => {
    const response = await api.get(`/queries/${id}`);
    return response.data;
  },

  delete: async (id: number) => {
    const response = await api.delete(`/queries/${id}`);
    return response.data;
  },
};

export interface QueryResponse {
  id: number;
  natural_language: string;
  sql_query: string;
  executed: boolean;
  execution_result?: string;
  error_message?: string;
}

export const convertToSQL = async (
  natural_language: string,
  table_schema?: string
): Promise<QueryResponse> => {
  const response = await api.post('/queries/convert', {
    natural_language,
    table_schema,
  });
  return response.data;
};

export const executeQuery = async (queryId: number): Promise<QueryResponse> => {
  const response = await api.post(`/queries/execute/${queryId}`);
  return response.data;
};

export const getQueryHistory = async (
  skip: number = 0,
  limit: number = 10
): Promise<QueryResponse[]> => {
  const response = await api.get('/queries/history', {
    params: { skip, limit },
  });
  return response.data;
}; 