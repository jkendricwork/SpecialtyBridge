import { useState, useEffect } from 'react';
import { templatesApi, notesApi, providersApi } from '../services/api';
import type { Template, ProviderInfo, NoteGenerateResponse } from '../types';
import { Loader2, Copy, Download, RefreshCw } from 'lucide-react';

export default function NoteGenerator() {
  const [templates, setTemplates] = useState<Template[]>([]);
  const [providers, setProviders] = useState<ProviderInfo[]>([]);
  const [selectedTemplate, setSelectedTemplate] = useState<string>('');
  const [selectedProvider, setSelectedProvider] = useState<string>('anthropic');
  const [selectedModel, setSelectedModel] = useState<string>('');
  const [historicalContent, setHistoricalContent] = useState('');
  const [currentContent, setCurrentContent] = useState('');
  const [generatedNote, setGeneratedNote] = useState('');
  const [metadata, setMetadata] = useState<NoteGenerateResponse | null>(null);
  const [isGenerating, setIsGenerating] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [copySuccess, setCopySuccess] = useState(false);

  useEffect(() => {
    loadTemplates();
    loadProviders();
  }, []);

  const loadTemplates = async () => {
    try {
      const data = await templatesApi.getAll();
      setTemplates(data);
      const defaultTemplate = data.find(t => t.is_default);
      if (defaultTemplate) {
        setSelectedTemplate(defaultTemplate.id);
      }
    } catch (err) {
      setError('Failed to load templates');
    }
  };

  const loadProviders = async () => {
    try {
      const data = await providersApi.getAll();
      setProviders(data);
      const defaultProvider = data.find(p => p.is_default);
      if (defaultProvider) {
        setSelectedProvider(defaultProvider.provider_name);
        setSelectedModel(defaultProvider.default_model || '');
      }
    } catch (err) {
      setError('Failed to load providers');
    }
  };

  const handleProviderChange = (providerName: string) => {
    setSelectedProvider(providerName);
    const provider = providers.find(p => p.provider_name === providerName);
    if (provider) {
      setSelectedModel(provider.default_model || '');
    }
  };

  const handleGenerate = async () => {
    if (!currentContent.trim() || !selectedTemplate) {
      setError('Please fill in all required fields');
      return;
    }

    setIsGenerating(true);
    setError(null);

    try {
      const response = await notesApi.generate({
        historical_content: historicalContent.trim() || null,
        current_content: currentContent.trim(),
        template_id: selectedTemplate,
        provider: selectedProvider as 'anthropic' | 'openai' | 'ollama',
        model: selectedModel || null,
      });

      setGeneratedNote(response.generated_note);
      setMetadata(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to generate note');
    } finally {
      setIsGenerating(false);
    }
  };

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(generatedNote);
      setCopySuccess(true);
      setTimeout(() => setCopySuccess(false), 2000);
    } catch (err) {
      setError('Failed to copy to clipboard');
    }
  };

  const handleDownload = () => {
    const blob = new Blob([generatedNote], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `medical-note-${new Date().toISOString().split('T')[0]}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  };

  const handleClear = () => {
    if (window.confirm('Clear all fields?')) {
      setHistoricalContent('');
      setCurrentContent('');
      setGeneratedNote('');
      setMetadata(null);
      setError(null);
    }
  };

  const availableModels = providers.find(p => p.provider_name === selectedProvider)?.available_models || [];
  const currentProvider = providers.find(p => p.provider_name === selectedProvider);

  return (
    <div className="space-y-6">
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-6">Generate Medical Note</h2>

        {error && (
          <div className="mb-4 p-4 bg-red-50 border border-red-200 text-red-800 rounded-md">
            {error}
          </div>
        )}

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Template <span className="text-red-500">*</span>
            </label>
            <select
              value={selectedTemplate}
              onChange={(e) => setSelectedTemplate(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
            >
              <option value="">Select a template</option>
              {templates.map((template) => (
                <option key={template.id} value={template.id}>
                  {template.specialty_name} {template.is_default && '(Default)'}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Provider
            </label>
            <select
              value={selectedProvider}
              onChange={(e) => handleProviderChange(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
            >
              {providers.filter(p => p.is_enabled && p.is_configured).map((provider) => (
                <option key={provider.provider_name} value={provider.provider_name}>
                  {provider.provider_name.charAt(0).toUpperCase() + provider.provider_name.slice(1)}
                  {provider.is_default && ' (Default)'}
                </option>
              ))}
            </select>
          </div>

          {availableModels.length > 0 && (
            <div className="md:col-span-2">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Model
              </label>
              <select
                value={selectedModel}
                onChange={(e) => setSelectedModel(e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
              >
                {availableModels.map((model) => (
                  <option key={model.id} value={model.id}>
                    {model.name} {model.description && `- ${model.description}`}
                  </option>
                ))}
              </select>
            </div>
          )}
        </div>

        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Historical Documentation (Optional)
            </label>
            <textarea
              value={historicalContent}
              onChange={(e) => setHistoricalContent(e.target.value)}
              placeholder="Paste previous visit notes, evaluations, or patient history..."
              rows={6}
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 font-mono text-sm"
            />
            <p className="mt-1 text-sm text-gray-500">
              {historicalContent.length} characters
            </p>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Current Visit Documentation <span className="text-red-500">*</span>
            </label>
            <textarea
              value={currentContent}
              onChange={(e) => setCurrentContent(e.target.value)}
              placeholder="Paste current visit documentation..."
              rows={8}
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 font-mono text-sm"
            />
            <p className="mt-1 text-sm text-gray-500">
              {currentContent.length} characters
            </p>
          </div>
        </div>

        <div className="mt-6 flex space-x-4">
          <button
            onClick={handleGenerate}
            disabled={isGenerating || !currentContent.trim() || !selectedTemplate}
            className="flex items-center px-6 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
          >
            {isGenerating ? (
              <>
                <Loader2 className="w-4 h-4 mr-2 animate-spin" />
                Generating...
              </>
            ) : (
              'Generate Note'
            )}
          </button>

          <button
            onClick={handleClear}
            className="px-6 py-2 bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300"
          >
            Clear All
          </button>
        </div>
      </div>

      {generatedNote && (
        <div className="bg-white shadow rounded-lg p-6">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-xl font-bold text-gray-900">Generated Note</h3>
            <div className="flex space-x-2">
              <button
                onClick={handleCopy}
                className="flex items-center px-4 py-2 bg-gray-100 text-gray-700 rounded-md hover:bg-gray-200"
              >
                <Copy className="w-4 h-4 mr-2" />
                {copySuccess ? 'Copied!' : 'Copy'}
              </button>
              <button
                onClick={handleDownload}
                className="flex items-center px-4 py-2 bg-gray-100 text-gray-700 rounded-md hover:bg-gray-200"
              >
                <Download className="w-4 h-4 mr-2" />
                Download
              </button>
              <button
                onClick={handleGenerate}
                className="flex items-center px-4 py-2 bg-gray-100 text-gray-700 rounded-md hover:bg-gray-200"
              >
                <RefreshCw className="w-4 h-4 mr-2" />
                Regenerate
              </button>
            </div>
          </div>

          <div className="bg-gray-50 p-4 rounded-md border border-gray-200">
            <pre className="whitespace-pre-wrap font-mono text-sm text-gray-800">
              {generatedNote}
            </pre>
          </div>

          {metadata && (
            <div className="mt-4 grid grid-cols-2 md:grid-cols-4 gap-4 text-sm text-gray-600">
              <div>
                <span className="font-medium">Provider:</span> {metadata.provider_used}
              </div>
              <div>
                <span className="font-medium">Model:</span> {metadata.model_used}
              </div>
              <div>
                <span className="font-medium">Tokens:</span> {metadata.tokens_used || 'N/A'}
              </div>
              <div>
                <span className="font-medium">Time:</span> {metadata.generation_time_ms ? `${(metadata.generation_time_ms / 1000).toFixed(2)}s` : 'N/A'}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
