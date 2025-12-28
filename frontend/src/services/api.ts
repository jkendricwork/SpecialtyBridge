import axios, { AxiosError } from 'axios';
import type {
  Template,
  NoteGenerateRequest,
  NoteGenerateResponse,
  ProviderInfo,
  ProviderConfig
} from '../types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Error handler
const handleError = (error: AxiosError) => {
  if (error.response) {
    const detail = (error.response.data as any)?.detail || 'An error occurred';
    throw new Error(detail);
  }
  throw new Error('Network error');
};

// Templates API
export const templatesApi = {
  getAll: async (): Promise<Template[]> => {
    try {
      const response = await api.get('/api/v1/templates');
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      return [];
    }
  },

  getById: async (id: string): Promise<Template> => {
    try {
      const response = await api.get(`/api/v1/templates/${id}`);
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      throw error;
    }
  },

  create: async (template: Partial<Template>): Promise<Template> => {
    try {
      const response = await api.post('/api/v1/templates', template);
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      throw error;
    }
  },

  update: async (id: string, template: Partial<Template>): Promise<Template> => {
    try {
      const response = await api.put(`/api/v1/templates/${id}`, template);
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      throw error;
    }
  },

  delete: async (id: string): Promise<void> => {
    try {
      await api.delete(`/api/v1/templates/${id}`);
    } catch (error) {
      handleError(error as AxiosError);
    }
  },

  duplicate: async (id: string): Promise<Template> => {
    try {
      const response = await api.post(`/api/v1/templates/${id}/duplicate`);
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      throw error;
    }
  },
};

// Notes API
export const notesApi = {
  generate: async (request: NoteGenerateRequest): Promise<NoteGenerateResponse> => {
    try {
      const response = await api.post('/api/v1/notes/generate', request);
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      throw error;
    }
  },
};

// Providers API
export const providersApi = {
  getAll: async (): Promise<ProviderInfo[]> => {
    try {
      const response = await api.get('/api/v1/providers');
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      return [];
    }
  },

  getConfig: async (providerName: string): Promise<ProviderConfig> => {
    try {
      const response = await api.get(`/api/v1/providers/${providerName}/config`);
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      throw error;
    }
  },

  updateConfig: async (providerName: string, config: Partial<ProviderConfig>): Promise<ProviderConfig> => {
    try {
      const response = await api.put(`/api/v1/providers/${providerName}/config`, config);
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      throw error;
    }
  },

  testConnection: async (providerName: string): Promise<any> => {
    try {
      const response = await api.post(`/api/v1/providers/${providerName}/test`);
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      throw error;
    }
  },
};
