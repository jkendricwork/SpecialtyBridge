import { useState, useEffect } from 'react';
import { providersApi } from '../services/api';
import type { ProviderInfo, ProviderConfig } from '../types';
import { Save, CheckCircle, XCircle, Loader2 } from 'lucide-react';

export default function ProviderSettings() {
  const [providers, setProviders] = useState<ProviderInfo[]>([]);
  const [configs, setConfigs] = useState<{ [key: string]: ProviderConfig }>({});
  const [isLoading, setIsLoading] = useState(true);
  const [isSaving, setIsSaving] = useState<string | null>(null);
  const [isTesting, setIsTesting] = useState<string | null>(null);
  const [testResults, setTestResults] = useState<{ [key: string]: { success: boolean; message: string } }>({});
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadProviders();
  }, []);

  const loadProviders = async () => {
    setIsLoading(true);
    try {
      const providersData = await providersApi.getAll();
      setProviders(providersData);

      const configsData: { [key: string]: ProviderConfig } = {};
      for (const provider of providersData) {
        try {
          const config = await providersApi.getConfig(provider.provider_name);
          configsData[provider.provider_name] = config;
        } catch (err) {
          console.error(`Failed to load config for ${provider.provider_name}`);
        }
      }
      setConfigs(configsData);
      setError(null);
    } catch (err) {
      setError('Failed to load providers');
    } finally {
      setIsLoading(false);
    }
  };

  const handleUpdateConfig = async (providerName: string, updates: Partial<ProviderConfig>) => {
    setIsSaving(providerName);
    try {
      const updatedConfig = await providersApi.updateConfig(providerName, updates);
      setConfigs(prev => ({ ...prev, [providerName]: updatedConfig }));
      setError(null);
      await loadProviders(); // Reload to get updated status
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update configuration');
    } finally {
      setIsSaving(null);
    }
  };

  const handleTestConnection = async (providerName: string) => {
    setIsTesting(providerName);
    try {
      const result = await providersApi.testConnection(providerName);
      setTestResults(prev => ({
        ...prev,
        [providerName]: {
          success: result.success,
          message: result.message
        }
      }));
    } catch (err) {
      setTestResults(prev => ({
        ...prev,
        [providerName]: {
          success: false,
          message: err instanceof Error ? err.message : 'Connection test failed'
        }
      }));
    } finally {
      setIsTesting(null);
    }
  };

  const handleInputChange = (providerName: string, field: string, value: any) => {
    setConfigs(prev => ({
      ...prev,
      [providerName]: {
        ...prev[providerName],
        [field]: value
      }
    }));
  };

  if (isLoading) {
    return (
      <div className="bg-white shadow rounded-lg p-6">
        <div className="text-center py-8 text-gray-500">Loading provider settings...</div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-6">Provider Settings</h2>

        {error && (
          <div className="mb-4 p-4 bg-red-50 border border-red-200 text-red-800 rounded-md">
            {error}
          </div>
        )}

        <div className="space-y-6">
          {providers.map((provider) => {
            const config = configs[provider.provider_name];
            if (!config) return null;

            const testResult = testResults[provider.provider_name];

            return (
              <div key={provider.provider_name} className="border border-gray-200 rounded-lg p-6">
                <div className="flex justify-between items-start mb-4">
                  <div>
                    <h3 className="text-lg font-semibold text-gray-900 capitalize">
                      {provider.provider_name}
                    </h3>
                    <div className="flex items-center mt-1 space-x-2">
                      <span
                        className={`px-2 py-1 text-xs rounded-full ${
                          provider.is_configured
                            ? 'bg-green-100 text-green-800'
                            : 'bg-yellow-100 text-yellow-800'
                        }`}
                      >
                        {provider.is_configured ? 'Configured' : 'Not Configured'}
                      </span>
                      {provider.is_default && (
                        <span className="px-2 py-1 text-xs rounded-full bg-blue-100 text-blue-800">
                          Default
                        </span>
                      )}
                    </div>
                  </div>
                </div>

                <div className="space-y-4">
                  {provider.provider_name !== 'ollama' && (
                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">
                        API Key
                      </label>
                      <input
                        type="password"
                        value={config.api_key || ''}
                        onChange={(e) => handleInputChange(provider.provider_name, 'api_key', e.target.value)}
                        placeholder="Enter your API key..."
                        className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                      />
                    </div>
                  )}

                  {provider.provider_name === 'ollama' && (
                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">
                        Base URL
                      </label>
                      <input
                        type="text"
                        value={config.api_base_url || ''}
                        onChange={(e) => handleInputChange(provider.provider_name, 'api_base_url', e.target.value)}
                        placeholder="http://localhost:11434"
                        className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                      />
                    </div>
                  )}

                  {provider.available_models.length > 0 && (
                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">
                        Default Model
                      </label>
                      <select
                        value={config.default_model || ''}
                        onChange={(e) => handleInputChange(provider.provider_name, 'default_model', e.target.value)}
                        className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                      >
                        <option value="">Select a model</option>
                        {provider.available_models.map((model) => (
                          <option key={model.id} value={model.id}>
                            {model.name} {model.description && `- ${model.description}`}
                          </option>
                        ))}
                      </select>
                    </div>
                  )}

                  <div className="flex items-center space-x-4">
                    <label className="flex items-center">
                      <input
                        type="checkbox"
                        checked={config.is_enabled}
                        onChange={(e) => handleInputChange(provider.provider_name, 'is_enabled', e.target.checked)}
                        className="h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
                      />
                      <span className="ml-2 text-sm text-gray-700">Enable this provider</span>
                    </label>

                    <label className="flex items-center">
                      <input
                        type="checkbox"
                        checked={config.is_default}
                        onChange={(e) => handleInputChange(provider.provider_name, 'is_default', e.target.checked)}
                        className="h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
                      />
                      <span className="ml-2 text-sm text-gray-700">Set as default</span>
                    </label>
                  </div>

                  {testResult && (
                    <div
                      className={`p-3 rounded-md flex items-start ${
                        testResult.success
                          ? 'bg-green-50 border border-green-200'
                          : 'bg-red-50 border border-red-200'
                      }`}
                    >
                      {testResult.success ? (
                        <CheckCircle className="w-5 h-5 text-green-600 mr-2 flex-shrink-0 mt-0.5" />
                      ) : (
                        <XCircle className="w-5 h-5 text-red-600 mr-2 flex-shrink-0 mt-0.5" />
                      )}
                      <span className={testResult.success ? 'text-green-800' : 'text-red-800'}>
                        {testResult.message}
                      </span>
                    </div>
                  )}

                  <div className="flex space-x-3 pt-2">
                    <button
                      onClick={() => handleUpdateConfig(provider.provider_name, config)}
                      disabled={isSaving === provider.provider_name}
                      className="flex items-center px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
                    >
                      {isSaving === provider.provider_name ? (
                        <>
                          <Loader2 className="w-4 h-4 mr-2 animate-spin" />
                          Saving...
                        </>
                      ) : (
                        <>
                          <Save className="w-4 h-4 mr-2" />
                          Save Configuration
                        </>
                      )}
                    </button>

                    <button
                      onClick={() => handleTestConnection(provider.provider_name)}
                      disabled={isTesting === provider.provider_name}
                      className="flex items-center px-4 py-2 bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300 disabled:bg-gray-100 disabled:cursor-not-allowed"
                    >
                      {isTesting === provider.provider_name ? (
                        <>
                          <Loader2 className="w-4 h-4 mr-2 animate-spin" />
                          Testing...
                        </>
                      ) : (
                        'Test Connection'
                      )}
                    </button>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </div>

      <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
        <h3 className="text-sm font-medium text-blue-900 mb-2">Important Notes:</h3>
        <ul className="list-disc list-inside text-sm text-blue-800 space-y-1">
          <li>API keys are stored securely and masked when displayed</li>
          <li>For Ollama, ensure the service is running locally before testing</li>
          <li>Only one provider can be set as default at a time</li>
          <li>Changes take effect immediately after saving</li>
        </ul>
      </div>
    </div>
  );
}
