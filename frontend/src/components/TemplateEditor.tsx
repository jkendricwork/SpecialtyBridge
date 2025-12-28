import { useState, useEffect } from 'react';
import { templatesApi } from '../services/api';
import type { Template } from '../types';
import { Save, X } from 'lucide-react';

interface TemplateEditorProps {
  template: Template | null;
  onSave: () => void;
  onCancel: () => void;
}

export default function TemplateEditor({ template, onSave, onCancel }: TemplateEditorProps) {
  const [specialtyName, setSpecialtyName] = useState('');
  const [description, setDescription] = useState('');
  const [promptTemplate, setPromptTemplate] = useState('');
  const [isDefault, setIsDefault] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (template) {
      setSpecialtyName(template.specialty_name);
      setDescription(template.description || '');
      setPromptTemplate(template.prompt_template);
      setIsDefault(template.is_default);
    }
  }, [template]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    if (!specialtyName.trim()) {
      setError('Specialty name is required');
      return;
    }

    if (promptTemplate.trim().length < 100) {
      setError('Prompt template must be at least 100 characters');
      return;
    }

    setIsSaving(true);

    try {
      const data = {
        specialty_name: specialtyName.trim(),
        description: description.trim() || null,
        prompt_template: promptTemplate.trim(),
        is_default: isDefault,
      };

      if (template) {
        await templatesApi.update(template.id, data);
      } else {
        await templatesApi.create(data);
      }

      onSave();
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to save template');
    } finally {
      setIsSaving(false);
    }
  };

  return (
    <div className="bg-white shadow rounded-lg p-6">
      <h2 className="text-2xl font-bold text-gray-900 mb-6">
        {template ? 'Edit Template' : 'Create New Template'}
      </h2>

      {error && (
        <div className="mb-4 p-4 bg-red-50 border border-red-200 text-red-800 rounded-md">
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-6">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Specialty Name <span className="text-red-500">*</span>
          </label>
          <input
            type="text"
            value={specialtyName}
            onChange={(e) => setSpecialtyName(e.target.value)}
            maxLength={200}
            placeholder="e.g., Psychiatry Consult"
            className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
          />
          <p className="mt-1 text-sm text-gray-500">
            {specialtyName.length}/200 characters
          </p>
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Description
          </label>
          <input
            type="text"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            maxLength={500}
            placeholder="Brief description of this template..."
            className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
          />
          <p className="mt-1 text-sm text-gray-500">
            {description.length}/500 characters
          </p>
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Prompt Template <span className="text-red-500">*</span>
          </label>
          <textarea
            value={promptTemplate}
            onChange={(e) => setPromptTemplate(e.target.value)}
            rows={15}
            placeholder="Enter the template instructions for the AI..."
            className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 font-mono text-sm"
          />
          <p className="mt-1 text-sm text-gray-500">
            {promptTemplate.length} characters (minimum 100)
          </p>
        </div>

        <div className="flex items-center">
          <input
            type="checkbox"
            id="isDefault"
            checked={isDefault}
            onChange={(e) => setIsDefault(e.target.checked)}
            className="h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
          />
          <label htmlFor="isDefault" className="ml-2 block text-sm text-gray-700">
            Set as default template
          </label>
        </div>

        <div className="flex space-x-4 pt-4 border-t">
          <button
            type="submit"
            disabled={isSaving}
            className="flex items-center px-6 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
          >
            <Save className="w-4 h-4 mr-2" />
            {isSaving ? 'Saving...' : 'Save Template'}
          </button>

          <button
            type="button"
            onClick={onCancel}
            className="flex items-center px-6 py-2 bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300"
          >
            <X className="w-4 h-4 mr-2" />
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}
