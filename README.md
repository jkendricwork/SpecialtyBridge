# Medical Note Formatter

A web-based application that transforms general medical notes into specialty-specific formatted consultation notes using AI language models.

## Features

- **Multi-Provider LLM Support**: Use Anthropic Claude, OpenAI GPT, or local Ollama models
- **Historical Context Integration**: Incorporate previous patient documentation
- **Customizable Templates**: Create and manage specialty-specific formatting templates
- **Template Management**: Full CRUD operations for templates with usage tracking
- **Provider Configuration**: Easy setup and switching between AI providers
- **Modern UI**: Clean, responsive React interface with Tailwind CSS

## Tech Stack

### Backend
- **Python 3.11+** with FastAPI
- **SQLAlchemy 2.0+** for ORM
- **SQLite** (development) / **PostgreSQL** (production-ready)
- **Pydantic v2** for validation
- Official SDKs for Anthropic, OpenAI, and Ollama

### Frontend
- **React 18+** with TypeScript
- **Vite** for build tooling
- **Tailwind CSS 3+** for styling
- **Axios** for API calls
- **React Router** for navigation

## Quick Start

### Prerequisites

- Python 3.11 or higher
- Node.js 18 or higher
- npm or yarn
- (Optional) API keys for Anthropic and/or OpenAI
- (Optional) Ollama installed locally

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file from the example:
```bash
cp .env.example .env
```

5. Edit `.env` and add your API keys (at least one is required):
```env
ANTHROPIC_API_KEY=your-key-here
OPENAI_API_KEY=your-key-here
OLLAMA_BASE_URL=http://localhost:11434
```

6. Start the backend server:
```bash
uvicorn app.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env` file (optional, defaults to localhost:8000):
```bash
cp .env.example .env
```

4. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## Usage

### 1. Configure Providers

1. Navigate to the **Settings** page
2. For each provider you want to use:
   - Enter your API key (for Anthropic/OpenAI) or Base URL (for Ollama)
   - Select a default model
   - Enable the provider
   - Optionally set as default
3. Click **Test Connection** to verify
4. Click **Save Configuration**

### 2. Generate a Note

1. Go to the **Generate Note** page
2. Select a template from the dropdown
3. Choose your provider and model
4. (Optional) Paste historical documentation in the first textarea
5. Paste current visit documentation in the second textarea (required)
6. Click **Generate Note**
7. Use the Copy, Download, or Regenerate buttons as needed

### 3. Manage Templates

1. Navigate to the **Templates** page
2. View all existing templates
3. Create new templates with the **Create Template** button
4. Edit existing templates by clicking the edit icon
5. Duplicate templates to create variations
6. Delete templates that are no longer needed

## Project Structure

```
SpecialtyBridge/
├── backend/
│   ├── app/
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── api/routes/      # API endpoints
│   │   ├── services/        # Business logic
│   │   ├── config.py        # Configuration
│   │   ├── database.py      # Database setup
│   │   └── main.py          # FastAPI app
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── services/        # API service layer
│   │   ├── types/           # TypeScript types
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## API Documentation

Once the backend is running, visit:
- Interactive API docs: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`

### Key Endpoints

- `POST /api/v1/notes/generate` - Generate a formatted note
- `GET /api/v1/templates` - List all templates
- `POST /api/v1/templates` - Create a new template
- `PUT /api/v1/templates/{id}` - Update a template
- `DELETE /api/v1/templates/{id}` - Delete a template
- `GET /api/v1/providers` - List all providers with status
- `PUT /api/v1/providers/{name}/config` - Update provider config
- `POST /api/v1/providers/{name}/test` - Test provider connection

## Default Templates

The application comes with three pre-configured templates:

1. **Psychiatry Consult**: For depression and treatment-resistant cases
2. **General Medical Consult**: Standard internal medicine format
3. **Cardiology Consult**: Specialized cardiovascular format

## Security Considerations

- **API Keys**: Store API keys in `.env` file, never commit them to version control
- **PHI/HIPAA**: This application does NOT store patient data. Notes are generated in-memory only
- **Local Deployment**: Designed for local use. For production deployment, add authentication
- **CORS**: Configure `CORS_ORIGINS` in `.env` to restrict access

## Troubleshooting

### Backend Issues

**Database errors:**
```bash
# Delete the database file and restart
rm backend/medical_notes.db
# Restart the backend server
```

**Import errors:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate
# Reinstall dependencies
pip install -r requirements.txt
```

### Frontend Issues

**Build errors:**
```bash
# Clear node modules and reinstall
rm -rf node_modules
npm install
```

**API connection errors:**
- Ensure backend is running on port 8000
- Check CORS settings in backend `.env`
- Verify `VITE_API_BASE_URL` in frontend `.env`

### Provider Issues

**Anthropic/OpenAI not working:**
- Verify API key is correct in Settings
- Test connection using the Test button
- Check API key permissions and quota

**Ollama not connecting:**
- Ensure Ollama is installed: `ollama serve`
- Verify URL is correct (default: `http://localhost:11434`)
- Pull a model: `ollama pull llama2`
- Test connection from Settings page

## Development

### Backend Development

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
```

### Frontend Development

```bash
cd frontend
npm run dev
```

### Testing

```bash
# Backend tests
cd backend
pytest

# Frontend linting
cd frontend
npm run lint
```

## License

This project is provided as-is for medical documentation assistance.

## Contributing

Contributions are welcome! Please ensure:
- Code follows existing style conventions
- All tests pass
- Documentation is updated
- Security best practices are followed

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review API documentation at `/docs`
3. Check console logs for error details
