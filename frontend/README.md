# Medical Note Formatter - Frontend

React + TypeScript frontend for the Medical Note Formatter application.

## Setup

1. Install dependencies:
```bash
npm install
```

2. Configure environment (optional):
```bash
cp .env.example .env
```

3. Start development server:
```bash
npm run dev
```

The application will be available at `http://localhost:5173`

## Build

Create production build:
```bash
npm run build
```

Preview production build:
```bash
npm run preview
```

## Project Structure

```
frontend/
├── src/
│   ├── components/     # React components
│   │   ├── NoteGenerator.tsx      # Main note generation interface
│   │   ├── TemplateManager.tsx    # Template list and management
│   │   ├── TemplateEditor.tsx     # Template create/edit form
│   │   └── ProviderSettings.tsx   # Provider configuration
│   ├── services/       # API service layer
│   │   └── api.ts                 # API client with axios
│   ├── types/          # TypeScript type definitions
│   │   └── index.ts               # Shared types
│   ├── App.tsx         # Main application component
│   ├── main.tsx        # Application entry point
│   └── index.css       # Global styles (Tailwind)
├── public/             # Static assets
├── package.json        # Dependencies and scripts
├── vite.config.ts      # Vite configuration
├── tailwind.config.js  # Tailwind CSS configuration
└── tsconfig.json       # TypeScript configuration
```

## Components

### NoteGenerator
Main interface for generating medical notes. Allows users to:
- Select templates and providers
- Input historical and current documentation
- Generate formatted notes
- Copy, download, or regenerate results

### TemplateManager
Template management interface with:
- List view of all templates
- Search and filter functionality
- Edit, duplicate, and delete actions
- Template usage statistics

### TemplateEditor
Form for creating and editing templates:
- Specialty name and description fields
- Large prompt template textarea
- Default template selection
- Validation and error handling

### ProviderSettings
Configuration interface for LLM providers:
- API key management
- Model selection
- Connection testing
- Enable/disable providers

## Development

The frontend uses Vite's proxy feature to forward API requests to the backend. Make sure the backend is running on port 8000.

API requests to `/api/*` are automatically proxied to `http://localhost:8000`.

## Technologies

- **React 18**: UI library
- **TypeScript**: Type safety
- **Vite**: Build tool and dev server
- **Tailwind CSS**: Utility-first styling
- **React Router**: Client-side routing
- **Axios**: HTTP client
- **Lucide React**: Icon library
