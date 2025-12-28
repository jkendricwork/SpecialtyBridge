# Medical Note Formatter - Backend

FastAPI backend for the Medical Note Formatter application.

## Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env with your API keys
```

4. Run the server:
```bash
uvicorn app.main:app --reload --port 8000
```

## API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation.

## Database

The application uses SQLite by default. The database file `medical_notes.db` is created automatically on first run with seed data including three default templates.

### Database Schema

- **templates**: Store specialty-specific formatting templates
- **provider_configs**: Store LLM provider configurations
- **generation_history** (future): Track note generation history

## Environment Variables

See `.env.example` for all available configuration options.

Required for each provider you want to use:
- `ANTHROPIC_API_KEY`: Your Anthropic API key
- `OPENAI_API_KEY`: Your OpenAI API key
- `OLLAMA_BASE_URL`: URL to your Ollama instance (default: http://localhost:11434)

## Project Structure

```
backend/
├── app/
│   ├── api/routes/     # API endpoint definitions
│   ├── models/         # SQLAlchemy database models
│   ├── schemas/        # Pydantic validation schemas
│   ├── services/       # Business logic and LLM integrations
│   ├── config.py       # Application configuration
│   ├── database.py     # Database setup and seed data
│   └── main.py         # FastAPI application entry point
├── tests/              # Test suite
├── requirements.txt    # Python dependencies
└── .env.example        # Environment variable template
```

## Development

Run with auto-reload:
```bash
uvicorn app.main:app --reload
```

Run tests:
```bash
pytest
```
