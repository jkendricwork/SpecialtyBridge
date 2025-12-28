import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import NoteGenerator from './components/NoteGenerator';
import TemplateManager from './components/TemplateManager';
import ProviderSettings from './components/ProviderSettings';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <nav className="bg-white shadow-sm border-b">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16">
              <div className="flex space-x-8">
                <Link
                  to="/"
                  className="inline-flex items-center px-1 pt-1 text-sm font-medium text-gray-900 border-b-2 border-transparent hover:border-blue-500"
                >
                  Generate Note
                </Link>
                <Link
                  to="/templates"
                  className="inline-flex items-center px-1 pt-1 text-sm font-medium text-gray-500 hover:text-gray-900 border-b-2 border-transparent hover:border-blue-500"
                >
                  Templates
                </Link>
                <Link
                  to="/settings"
                  className="inline-flex items-center px-1 pt-1 text-sm font-medium text-gray-500 hover:text-gray-900 border-b-2 border-transparent hover:border-blue-500"
                >
                  Settings
                </Link>
              </div>
              <div className="flex items-center">
                <h1 className="text-lg font-semibold text-gray-900">Medical Note Formatter</h1>
              </div>
            </div>
          </div>
        </nav>

        <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
          <Routes>
            <Route path="/" element={<NoteGenerator />} />
            <Route path="/templates" element={<TemplateManager />} />
            <Route path="/settings" element={<ProviderSettings />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
