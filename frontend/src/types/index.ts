export interface Template {
  id: string;
  specialty_name: string;
  description: string | null;
  prompt_template: string;
  is_default: boolean;
  usage_count: number;
  created_at: string;
  updated_at: string | null;
}

export interface NoteGenerateRequest {
  historical_content: string | null;
  current_content: string;
  template_id: string;
  provider: 'anthropic' | 'openai' | 'ollama';
  model: string | null;
}

export interface NoteGenerateResponse {
  generated_note: string;
  tokens_used: number | null;
  model_used: string;
  provider_used: string;
  template_used: string;
  generation_time_ms: number | null;
}

export interface ProviderModel {
  id: string;
  name: string;
  description: string | null;
}

export interface ProviderInfo {
  provider_name: string;
  is_configured: boolean;
  is_enabled: boolean;
  is_default: boolean;
  available_models: ProviderModel[];
  default_model: string | null;
}

export interface ProviderConfig {
  id: string;
  provider_name: string;
  api_key: string | null;
  api_base_url: string | null;
  default_model: string | null;
  is_enabled: boolean;
  is_default: boolean;
  config_json: any;
  created_at: string;
  updated_at: string | null;
}
