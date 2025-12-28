# Medical Note Reformatting Application
## Complete Project Specification

**Version:** 1.0.0  
**Date:** December 28, 2024  
**Author:** Project Specification for Claude Code Implementation

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Project Overview](#project-overview)
3. [Technical Architecture](#technical-architecture)
4. [Feature Requirements](#feature-requirements)
5. [Database Schema](#database-schema)
6. [API Specification](#api-specification)
7. [Backend Implementation](#backend-implementation)
8. [Frontend Implementation](#frontend-implementation)
9. [LLM Provider Integration](#llm-provider-integration)
10. [Deployment Strategy](#deployment-strategy)
11. [Security Considerations](#security-considerations)
12. [Testing Requirements](#testing-requirements)
13. [Implementation Phases](#implementation-phases)

---

## Executive Summary

This document specifies a web-based medical documentation application that transforms general medical notes into specialty-specific formatted consultation notes using AI language models. The system supports multiple LLM providers (Anthropic Claude, OpenAI, and local Ollama models) and allows users to create customizable prompt templates for different medical specialties.

### Key Features
- Multi-provider LLM support (Anthropic, OpenAI, Ollama)
- Historical context integration for comprehensive notes
- Customizable specialty-specific templates
- Simple, intuitive web interface
- Template management system
- Provider configuration and switching

---

## Project Overview

### Purpose
Reduce documentation time for medical professionals by automatically reformatting general medical notes into specialty-specific formats using AI, while maintaining the ability to incorporate historical patient context.

### Core Value Proposition
- **Time Savings:** Automate note reformatting process
- **Consistency:** Ensure standardized format across specialties
- **Flexibility:** Support multiple AI providers and custom templates
- **Context-Aware:** Leverage historical patient data

### Target Users
- Medical professionals across specialties
- Healthcare documentation specialists
- Medical consultants

---

## Technical Architecture

### Technology Stack

**Backend:**
- **Framework:** Python 3.11+ with FastAPI
- **Database:** SQLite (development) / PostgreSQL (production-ready)
- **LLM SDKs:** 
  - `anthropic` (official Anthropic Python SDK)
  - `openai` (official OpenAI Python SDK)
  - `httpx` (for Ollama API calls)
- **ORM:** SQLAlchemy 2.0+
- **Validation:** Pydantic v2

**Frontend:**
- **Framework:** React 18+ with TypeScript
- **Build Tool:** Vite
- **Styling:** Tailwind CSS 3+
- **HTTP Client:** Axios
- **State Management:** React hooks (useState, useEffect)

**Deployment:**
- **Containerization:** Docker + Docker Compose
- **Web Server:** Uvicorn (ASGI server)
- **Reverse Proxy:** Nginx (production)

### Architecture Pattern
- **Backend:** RESTful API with service layer architecture
- **Frontend:** Component-based SPA
- **Communication:** JSON over HTTP/HTTPS
- **Database:** Relational with ORM

---

## Feature Requirements

### 1. Note Generation Interface

#### Input Components

**Historical Documentation Textarea (Optional)**
- Large, auto-expanding textarea
- Placeholder: "Paste previous visit notes, evaluations, or patient history (optional)"
- Character counter
- Clear button
- Optional field indicator

**Current Visit Documentation Textarea (Required)**
- Large, auto-expanding textarea
- Placeholder: "Paste current visit documentation (required)"
- Character counter
- Clear button
- Required field indicator
- Validation on submit

**Specialty Template Selector (Required)**
- Dropdown/select component
- Displays: Specialty name + brief description
- Sorted alphabetically
- Shows "Default" indicator for default template
- Required field validation

**Provider Selector**
- Dropdown with enabled providers
- Shows: Provider name + availability status
- Default: Last used or system default
- Displays selected provider's icon/logo

**Model Selector**
- Dropdown populated based on selected provider
- Shows available models for chosen provider
- Default: Provider's configured default model
- Displays model capabilities/size info

#### Action Buttons

**Generate Note Button**
- Primary action button
- Disabled when required fields empty
- Shows loading spinner during generation
- Displays estimated time for long operations

**Clear All Button**
- Secondary action
- Confirmation dialog
- Clears all input fields

#### Output Display

**Generated Note Area**
- Read-only text display
- Preserves formatting
- Syntax highlighting (optional)
- Word/character count

**Output Actions:**
- Copy to Clipboard (with confirmation toast)
- Download as .txt file
- Download as .docx file (optional enhancement)
- Regenerate with same inputs
- Edit and regenerate

**Metadata Display:**
- Provider used
- Model used
- Tokens consumed
- Generation time
- Template used

### 2. Template Management System

#### Template List View

**Display Options:**
- Table view (default)
- Card/grid view
- Compact list view

**Table Columns:**
- Specialty Name
- Description (truncated)
- Last Modified Date
- Usage Count
- Is Default indicator
- Actions column

**Filtering & Search:**
- Search by specialty name
- Filter by: Recently used, Most used, Default
- Sort by: Name (A-Z, Z-A), Date created, Date modified, Usage count

#### Template Actions

**Per-Template Actions:**
- **Edit:** Opens template editor with current values
- **Delete:** Confirmation dialog → soft delete or hard delete
- **Duplicate:** Creates copy with "(Copy)" suffix
- **Set as Default:** Radio button or toggle
- **View Details:** Shows full template in modal
- **Export:** Download as JSON

**Bulk Actions:**
- Select multiple templates
- Bulk delete (with confirmation)
- Bulk export

**Global Actions:**
- **Create New Template:** Opens blank editor
- **Import Templates:** Upload JSON file
- **Export All:** Download all templates as JSON

#### Template Editor

**Form Fields:**

1. **Specialty Name** (Required)
   - Text input
   - Unique constraint
   - Max length: 200 characters
   - Validation: No special characters in name
   - Auto-suggest based on common specialties

2. **Description** (Optional)
   - Text input or textarea
   - Max length: 500 characters
   - Helps users understand template purpose

3. **Prompt Template** (Required)
   - Large code editor or textarea
   - Syntax highlighting for variables
   - Line numbers
   - Min length: 100 characters
   - Available variables documented:
     - `{HISTORICAL_CONTENT}` - Historical documentation
     - `{CURRENT_CONTENT}` - Current visit documentation

4. **Is Default** (Checkbox)
   - Only one template can be default
   - Auto-unchecks others when set

**Editor Features:**
- **Preview Mode:** Toggle between edit and preview
- **Test Template:** 
  - Provide sample inputs
  - Generate test note
  - Show token estimate
  - Don't save test results

**Action Buttons:**
- **Save:** Validates and saves template
- **Save & Test:** Saves then opens test interface
- **Cancel:** Returns to list (confirm if unsaved changes)
- **Reset:** Clear form to defaults

**Validation:**
- Real-time validation as user types
- Clear error messages
- Highlight invalid fields
- Prevent save until valid

### 3. Provider Configuration

#### Provider Settings Interface

**Provider Cards:**
Each provider (Anthropic, OpenAI, Ollama) displayed as card with:

1. **Provider Header:**
   - Provider name and logo
   - Status indicator (Configured/Not Configured)
   - Enable/Disable toggle
   - Set as Default option

2. **Configuration Fields:**

   **For Anthropic:**
   - API Key (password input, masked)
   - Default Model (dropdown)
   - Test Connection button

   **For OpenAI:**
   - API Key (password input, masked)
   - Default Model (dropdown)
   - Organization ID (optional)
   - Test Connection button

   **For Ollama:**
   - Base URL (text input, default: http://localhost:11434)
   - Default Model (dropdown, populated from Ollama)
   - Test Connection button
   - Refresh Models button

3. **Model Selection:**
   - Dropdown showing available models
   - Model descriptions
   - Recommended model indicator

4. **Status & Testing:**
   - Connection status (Connected/Disconnected)
   - Last tested timestamp
   - Test button → validates credentials and connectivity
   - Shows available models after successful test

**Actions:**
- Save Configuration (per provider)
- Test Connection
- Reset to Defaults
- View API Documentation (external link)

---

## Database Schema

### Tables

#### 1. Templates Table

```sql
CREATE TABLE templates (
    id VARCHAR(36) PRIMARY KEY,
    specialty_name VARCHAR(200) UNIQUE NOT NULL,
    description TEXT,
    prompt_template TEXT NOT NULL,
    is_default BOOLEAN DEFAULT FALSE,
    usage_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE INDEX idx_templates_specialty ON templates(specialty_name);
CREATE INDEX idx_templates_default ON templates(is_default);
```

#### 2. Provider Configs Table

```sql
CREATE TABLE provider_configs (
    id VARCHAR(36) PRIMARY KEY,
    provider_name VARCHAR(50) UNIQUE NOT NULL,
    api_key VARCHAR(500),
    api_base_url VARCHAR(500),
    default_model VARCHAR(100),
    is_enabled BOOLEAN DEFAULT TRUE,
    is_default BOOLEAN DEFAULT FALSE,
    config_json JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT chk_provider CHECK (provider_name IN ('anthropic', 'openai', 'ollama'))
);

CREATE INDEX idx_provider_name ON provider_configs(provider_name);
```

#### 3. Generation History Table (Optional - Phase 2)

```sql
CREATE TABLE generation_history (
    id VARCHAR(36) PRIMARY KEY,
    template_id VARCHAR(36) REFERENCES templates(id),
    provider_name VARCHAR(50),
    model_used VARCHAR(100),
    tokens_used INTEGER,
    generation_time_ms INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Seed Data

#### Default Templates

**1. Psychiatry Consult Template:**
```json
{
  "specialty_name": "Psychiatry Consult",
  "description": "Consultation note for patients with depression considering treatment-resistant options",
  "prompt_template": "You are a consulting psychiatrist evaluating medical records for patients with depression considering treatment resistant treatment options. You will be provided some clinical documentation that I would like you to use as the basis of your consult note. Please author a consult note in the following format, pulling information from the note provided.\n\nThe 1st Paragraph should be an identification statement. Example: [Name] is a [age] who presents for visit today because of [reason for visit].\n\nThe second paragraph should contain a timeline of the patient's history of symptoms and treatment leading up to the admission to the current hospitalization.\n\nThe 3rd Paragraph should include a detailed review of the psychiatric symptoms the patient is experiencing of any mental illness. This should also include symptoms as described by other clinicians or family members of the patient. Please group these symptoms according to DSM-5 diagnostic criteria. Focus on any mention of depressive symptoms first, then discuss any symptoms of mania, anxiety, or psychosis. Please include any and all of the psychiatric symptoms discussed in the transcript.\n\nThe 4th Paragraph should be a review of any stressful factors in the patient's life, any traumatic events the patient has experienced in their life, or aspects of the patient's life that could be considered burdensome.\n\nThe 5th Paragraph should be a review of any of the medications the patient has tried in the past. Please include doses, time frames the medications were taken, and why the medication was stopped if given. Also include any history of talk therapy or other treatments in this 4th paragraph.\n\nPlease include any other information that does not fit into any of the previous paragraphs into a final paragraph labeled \"extra\". Please try and include as much information and detail as is present in the transcript. Try not to leave anything out. Please write the note in a narrative format. Do not label paragraphs, and do not use bullet points or lists.",
  "is_default": true
}
```

**2. General Medical Consult Template:**
```json
{
  "specialty_name": "General Medical Consult",
  "description": "Standard internal medicine consultation note format",
  "prompt_template": "You are a general internal medicine consultant. Please format the provided documentation into a standard consultation note with the following structure:\n\nChief Complaint and History of Present Illness: Summarize why the patient is being seen and the timeline of their current condition.\n\nPast Medical History: List relevant prior medical conditions, surgeries, and hospitalizations.\n\nMedications: Current medications with doses.\n\nPhysical Examination: Relevant physical exam findings.\n\nAssessment and Plan: Your clinical assessment and recommended management plan.\n\nWrite in a clear, professional medical narrative format without bullet points or numbered lists."
}
```

**3. Cardiology Consult Template:**
```json
{
  "specialty_name": "Cardiology Consult",
  "description": "Specialized cardiovascular consultation format",
  "prompt_template": "You are a cardiologist providing consultation. Format the documentation as follows:\n\nCardiac History: Summarize the patient's cardiovascular history including risk factors (hypertension, diabetes, hyperlipidemia, smoking, family history).\n\nCurrent Cardiac Symptoms: Detailed description of chest pain, shortness of breath, palpitations, edema, or other cardiac symptoms.\n\nCardiac Diagnostic Testing: Review any EKGs, echocardiograms, stress tests, or cardiac catheterizations mentioned.\n\nCardiac Medications: Focus on cardiac medications including antiplatelet agents, anticoagulants, beta-blockers, ACE inhibitors, statins, etc.\n\nCardiovascular Assessment: Your clinical impression of the cardiac condition.\n\nRecommendations: Specific cardiac management recommendations including medications, procedures, or lifestyle modifications.\n\nWrite in narrative format suitable for a cardiology consultation."
}
```

---

## API Specification

### Base URL
```
Development: http://localhost:8000
Production: https://your-domain.com
```

### API Versioning
All endpoints prefixed with `/api/v1/`

### Authentication
Phase 1: None (local deployment)
Phase 2: JWT-based authentication

### Response Format
All responses follow this structure:

**Success Response:**
```json
{
  "data": { ... },
  "message": "Success message",
  "timestamp": "2024-12-28T10:00:00Z"
}
```

**Error Response:**
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": { ... }
  },
  "timestamp": "2024-12-28T10:00:00Z"
}
```

### Endpoints

#### Notes Endpoints

**1. Generate Note**
```http
POST /api/v1/notes/generate
Content-Type: application/json

Request Body:
{
  "historical_content": "string | null",
  "current_content": "string (required, min: 10 chars)",
  "template_id": "uuid (required)",
  "provider": "anthropic | openai | ollama",
  "model": "string | null (uses provider default if null)"
}

Response: 200 OK
{
  "generated_note": "string",
  "tokens_used": 1234,
  "model_used": "claude-sonnet-4-5-20250929",
  "provider_used": "anthropic",
  "template_used": "Psychiatry Consult",
  "generation_time_ms": 3500
}

Errors:
- 400: Invalid request (missing required fields)
- 404: Template not found
- 500: Generation failed
- 503: Provider unavailable
```

#### Templates Endpoints

**2. List All Templates**
```http
GET /api/v1/templates
Query Parameters:
  - sort_by: specialty_name | created_at | usage_count (default: specialty_name)
  - order: asc | desc (default: asc)
  - search: string (filters by specialty name)

Response: 200 OK
{
  "templates": [
    {
      "id": "uuid",
      "specialty_name": "string",
      "description": "string | null",
      "prompt_template": "string",
      "is_default": boolean,
      "usage_count": integer,
      "created_at": "timestamp",
      "updated_at": "timestamp | null"
    }
  ],
  "total": integer
}
```

**3. Get Template by ID**
```http
GET /api/v1/templates/{template_id}

Response: 200 OK
{
  "id": "uuid",
  "specialty_name": "string",
  "description": "string | null",
  "prompt_template": "string",
  "is_default": boolean,
  "usage_count": integer,
  "created_at": "timestamp",
  "updated_at": "timestamp | null"
}

Errors:
- 404: Template not found
```

**4. Create Template**
```http
POST /api/v1/templates
Content-Type: application/json

Request Body:
{
  "specialty_name": "string (required, unique, max: 200)",
  "description": "string | null (max: 500)",
  "prompt_template": "string (required, min: 100)",
  "is_default": boolean (default: false)
}

Response: 201 Created
{
  "id": "uuid",
  "specialty_name": "string",
  "description": "string | null",
  "prompt_template": "string",
  "is_default": boolean,
  "usage_count": 0,
  "created_at": "timestamp",
  "updated_at": null
}

Errors:
- 400: Validation error
- 409: Specialty name already exists
```

**5. Update Template**
```http
PUT /api/v1/templates/{template_id}
Content-Type: application/json

Request Body: (all fields optional)
{
  "specialty_name": "string",
  "description": "string | null",
  "prompt_template": "string",
  "is_default": boolean
}

Response: 200 OK
{
  "id": "uuid",
  "specialty_name": "string",
  "description": "string | null",
  "prompt_template": "string",
  "is_default": boolean,
  "usage_count": integer,
  "created_at": "timestamp",
  "updated_at": "timestamp"
}

Errors:
- 404: Template not found
- 400: Validation error
- 409: Specialty name conflict
```

**6. Delete Template**
```http
DELETE /api/v1/templates/{template_id}

Response: 204 No Content

Errors:
- 404: Template not found
- 400: Cannot delete default template (change default first)
```

**7. Duplicate Template**
```http
POST /api/v1/templates/{template_id}/duplicate

Response: 201 Created
{
  "id": "new-uuid",
  "specialty_name": "Original Name (Copy)",
  ...
}

Errors:
- 404: Template not found
```

#### Providers Endpoints

**8. List All Providers**
```http
GET /api/v1/providers

Response: 200 OK
{
  "providers": [
    {
      "provider_name": "anthropic",
      "is_configured": boolean,
      "is_enabled": boolean,
      "is_default": boolean,
      "available_models": [
        {
          "id": "claude-sonnet-4-5-20250929",
          "name": "Claude Sonnet 4.5",
          "description": "Balanced performance and efficiency"
        }
      ],
      "default_model": "claude-sonnet-4-5-20250929"
    }
  ]
}
```

**9. Get Provider Configuration**
```http
GET /api/v1/providers/{provider_name}/config

Response: 200 OK
{
  "id": "uuid",
  "provider_name": "anthropic",
  "api_key": "sk-ant-****...****",  // masked
  "api_base_url": null,
  "default_model": "claude-sonnet-4-5-20250929",
  "is_enabled": true,
  "is_default": false,
  "config_json": {},
  "created_at": "timestamp",
  "updated_at": "timestamp"
}

Errors:
- 404: Provider not found
```

**10. Update Provider Configuration**
```http
PUT /api/v1/providers/{provider_name}/config
Content-Type: application/json

Request Body: (all fields optional)
{
  "api_key": "string",
  "api_base_url": "string | null",
  "default_model": "string",
  "is_enabled": boolean,
  "is_default": boolean,
  "config_json": {}
}

Response: 200 OK
{
  "id": "uuid",
  "provider_name": "anthropic",
  "api_key": "sk-ant-****...****",  // masked
  "api_base_url": null,
  "default_model": "claude-sonnet-4-5-20250929",
  "is_enabled": true,
  "is_default": true,
  "config_json": {},
  "created_at": "timestamp",
  "updated_at": "timestamp"
}

Errors:
- 404: Provider not found
- 400: Validation error
```

**11. Test Provider Connection**
```http
POST /api/v1/providers/{provider_name}/test

Response: 200 OK
{
  "success": true,
  "message": "Connection successful",
  "available_models": ["model1", "model2"],
  "test_timestamp": "timestamp"
}

Errors:
- 400: Provider not configured
- 503: Connection failed
```

---

## Backend Implementation

### Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI application entry point
│   ├── config.py                  # Configuration management
│   ├── database.py                # Database connection and session
│   │
│   ├── models/                    # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   ├── template.py
│   │   └── provider.py
│   │
│   ├── schemas/                   # Pydantic models for validation
│   │   ├── __init__.py
│   │   ├── template.py
│   │   ├── note.py
│   │   └── provider.py
│   │
│   ├── api/                       # API routes
│   │   ├── __init__.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── templates.py
│   │       ├── notes.py
│   │       └── providers.py
│   │
│   ├── services/                  # Business logic layer
│   │   ├── __init__.py
│   │   ├── llm_service.py        # Abstract base class
│   │   ├── anthropic_service.py
│   │   ├── openai_service.py
│   │   ├── ollama_service.py
│   │   ├── template_service.py
│   │   └── prompt_builder.py
│   │
│   └── utils/                     # Utility functions
│       ├── __init__.py
│       ├── exceptions.py
│       └── security.py
│
├── tests/                         # Test suite
│   ├── __init__.py
│   ├── test_api/
│   │   ├── test_templates.py
│   │   ├── test_notes.py
│   │   └── test_providers.py
│   ├── test_services/
│   │   └── test_llm_services.py
│   └── conftest.py
│
├── alembic/                       # Database migrations
│   ├── versions/
│   └── env.py
│
├── requirements.txt
├── Dockerfile
├── .env.example
└── README.md
```

### Core Files

#### 1. main.py
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from app.database import init_db
from app.api.routes import templates, notes, providers
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Medical Note Reformatting Application"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(templates.router)
app.include_router(notes.router)
app.include_router(providers.router)

@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    init_db()
    logger.info("Application started successfully")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION
    }

@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "database": "connected",
        "timestamp": "2024-12-28T10:00:00Z"
    }
```

#### 2. config.py
```python
from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import List

class Settings(BaseSettings):
    # Application Settings
    APP_NAME: str = "Medical Note Formatter"
    APP_VERSION: str = "1.0.0"
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000
    DEBUG: bool = False
    
    # Database Settings
    DATABASE_URL: str = "sqlite:///./medical_notes.db"
    # For PostgreSQL: "postgresql://user:password@localhost/dbname"
    
    # CORS Settings
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]
    
    # LLM Provider API Keys
    ANTHROPIC_API_KEY: str = ""
    OPENAI_API_KEY: str = ""
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    
    # Default Models
    ANTHROPIC_DEFAULT_MODEL: str = "claude-sonnet-4-5-20250929"
    OPENAI_DEFAULT_MODEL: str = "gpt-4o"
    OLLAMA_DEFAULT_MODEL: str = "llama2"
    
    # Generation Settings
    MAX_TOKENS: int = 8000
    TEMPERATURE: float = 0.7
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # API Rate Limiting (future)
    RATE_LIMIT_PER_MINUTE: int = 60
    
    class Config:
        env_file = ".env"
        case_sensitive = True

@lru_cache()
def get_settings() -> Settings:
    return Settings()
```

#### 3. database.py
```python
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from app.config import get_settings
import logging

logger = logging.getLogger(__name__)
settings = get_settings()

# Create engine
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {},
    echo=settings.DEBUG
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create base class for models
Base = declarative_base()

def get_db() -> Session:
    """Dependency for getting database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Initialize database tables"""
    from app.models import template, provider
    Base.metadata.create_all(bind=engine)
    logger.info("Database initialized successfully")
    
    # Create seed data
    db = SessionLocal()
    try:
        create_seed_data(db)
    finally:
        db.close()

def create_seed_data(db: Session):
    """Create initial seed data"""
    from app.models.template import Template
    from app.models.provider import ProviderConfig
    
    # Check if templates already exist
    existing_templates = db.query(Template).count()
    if existing_templates == 0:
        logger.info("Creating seed templates...")
        
        # Psychiatry Consult Template
        psychiatry_template = Template(
            specialty_name="Psychiatry Consult",
            description="Consultation note for patients with depression considering treatment-resistant options",
            prompt_template="""You are a consulting psychiatrist evaluating medical records for patients with depression considering treatment resistant treatment options. You will be provided some clinical documentation that I would like you to use as the basis of your consult note. Please author a consult note in the following format, pulling information from the note provided.

The 1st Paragraph should be an identification statement. Example: [Name] is a [age] who presents for visit today because of [reason for visit].

The second paragraph should contain a timeline of the patient's history of symptoms and treatment leading up to the admission to the current hospitalization.

The 3rd Paragraph should include a detailed review of the psychiatric symptoms the patient is experiencing of any mental illness. This should also include symptoms as described by other clinicians or family members of the patient. Please group these symptoms according to DSM-5 diagnostic criteria. Focus on any mention of depressive symptoms first, then discuss any symptoms of mania, anxiety, or psychosis. Please include any and all of the psychiatric symptoms discussed in the transcript.

The 4th Paragraph should be a review of any stressful factors in the patient's life, any traumatic events the patient has experienced in their life, or aspects of the patient's life that could be considered burdensome.

The 5th Paragraph should be a review of any of the medications the patient has tried in the past. Please include doses, time frames the medications were taken, and why the medication was stopped if given. Also include any history of talk therapy or other treatments in this 4th paragraph.

Please include any other information that does not fit into any of the previous paragraphs into a final paragraph labeled "extra". Please try and include as much information and detail as is present in the transcript. Try not to leave anything out. Please write the note in a narrative format. Do not label paragraphs, and do not use bullet points or lists.""",
            is_default=True,
            usage_count=0
        )
        
        # General Medical Consult Template
        general_template = Template(
            specialty_name="General Medical Consult",
            description="Standard internal medicine consultation note format",
            prompt_template="""You are a general internal medicine consultant. Please format the provided documentation into a standard consultation note with the following structure:

Chief Complaint and History of Present Illness: Summarize why the patient is being seen and the timeline of their current condition.

Past Medical History: List relevant prior medical conditions, surgeries, and hospitalizations.

Medications: Current medications with doses.

Physical Examination: Relevant physical exam findings.

Assessment and Plan: Your clinical assessment and recommended management plan.

Write in a clear, professional medical narrative format without bullet points or numbered lists.""",
            is_default=False,
            usage_count=0
        )
        
        # Cardiology Consult Template
        cardiology_template = Template(
            specialty_name="Cardiology Consult",
            description="Specialized cardiovascular consultation format",
            prompt_template="""You are a cardiologist providing consultation. Format the documentation as follows:

Cardiac History: Summarize the patient's cardiovascular history including risk factors (hypertension, diabetes, hyperlipidemia, smoking, family history).

Current Cardiac Symptoms: Detailed description of chest pain, shortness of breath, palpitations, edema, or other cardiac symptoms.

Cardiac Diagnostic Testing: Review any EKGs, echocardiograms, stress tests, or cardiac catheterizations mentioned.

Cardiac Medications: Focus on cardiac medications including antiplatelet agents, anticoagulants, beta-blockers, ACE inhibitors, statins, etc.

Cardiovascular Assessment: Your clinical impression of the cardiac condition.

Recommendations: Specific cardiac management recommendations including medications, procedures, or lifestyle modifications.

Write in narrative format suitable for a cardiology consultation.""",
            is_default=False,
            usage_count=0
        )
        
        db.add_all([psychiatry_template, general_template, cardiology_template])
        db.commit()
        logger.info("Seed templates created successfully")
    
    # Check if provider configs exist
    existing_providers = db.query(ProviderConfig).count()
    if existing_providers == 0:
        logger.info("Creating default provider configurations...")
        
        anthropic_config = ProviderConfig(
            provider_name="anthropic",
            api_key=settings.ANTHROPIC_API_KEY if settings.ANTHROPIC_API_KEY else None,
            default_model=settings.ANTHROPIC_DEFAULT_MODEL,
            is_enabled=True,
            is_default=True
        )
        
        openai_config = ProviderConfig(
            provider_name="openai",
            api_key=settings.OPENAI_API_KEY if settings.OPENAI_API_KEY else None,
            default_model=settings.OPENAI_DEFAULT_MODEL,
            is_enabled=False,
            is_default=False
        )
        
        ollama_config = ProviderConfig(
            provider_name="ollama",
            api_base_url=settings.OLLAMA_BASE_URL,
            default_model=settings.OLLAMA_DEFAULT_MODEL,
            is_enabled=False,
            is_default=False
        )
        
        db.add_all([anthropic_config, openai_config, ollama_config])
        db.commit()
        logger.info("Default provider configurations created")
```

#### 4. models/template.py
```python
from sqlalchemy import Column, String, Text, Boolean, Integer, DateTime
from sqlalchemy.sql import func
from app.database import Base
import uuid

class Template(Base):
    """Template model for medical note formatting"""
    __tablename__ = "templates"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    specialty_name = Column(String(200), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    prompt_template = Column(Text, nullable=False)
    is_default = Column(Boolean, default=False, index=True)
    usage_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Template(specialty_name='{self.specialty_name}', is_default={self.is_default})>"
```

#### 5. models/provider.py
```python
from sqlalchemy import Column, String, Text, Boolean, DateTime, JSON
from sqlalchemy.sql import func
from app.database import Base
import uuid

class ProviderConfig(Base):
    """Provider configuration model"""
    __tablename__ = "provider_configs"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    provider_name = Column(String(50), unique=True, nullable=False, index=True)
    api_key = Column(String(500), nullable=True)  # Should be encrypted in production
    api_base_url = Column(String(500), nullable=True)
    default_model = Column(String(100), nullable=True)
    is_enabled = Column(Boolean, default=True)
    is_default = Column(Boolean, default=False)
    config_json = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<ProviderConfig(provider_name='{self.provider_name}', is_enabled={self.is_enabled})>"
```

#### 6. schemas/template.py
```python
from pydantic import BaseModel, Field, validator
from datetime import datetime
from typing import Optional

class TemplateBase(BaseModel):
    """Base template schema"""
    specialty_name: str = Field(..., max_length=200, min_length=1)
    description: Optional[str] = Field(None, max_length=500)
    prompt_template: str = Field(..., min_length=100)
    is_default: bool = False
    
    @validator('specialty_name')
    def validate_specialty_name(cls, v):
        if not v.strip():
            raise ValueError('Specialty name cannot be empty')
        return v.strip()
    
    @validator('prompt_template')
    def validate_prompt_template(cls, v):
        if len(v.strip()) < 100:
            raise ValueError('Prompt template must be at least 100 characters')
        return v.strip()

class TemplateCreate(TemplateBase):
    """Schema for creating a template"""
    pass

class TemplateUpdate(BaseModel):
    """Schema for updating a template (all fields optional)"""
    specialty_name: Optional[str] = Field(None, max_length=200, min_length=1)
    description: Optional[str] = Field(None, max_length=500)
    prompt_template: Optional[str] = Field(None, min_length=100)
    is_default: Optional[bool] = None

class TemplateResponse(TemplateBase):
    """Schema for template response"""
    id: str
    usage_count: int
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True
```

#### 7. schemas/note.py
```python
from pydantic import BaseModel, Field, validator
from typing import Optional

class NoteGenerateRequest(BaseModel):
    """Schema for note generation request"""
    historical_content: Optional[str] = None
    current_content: str = Field(..., min_length=10)
    template_id: str
    provider: str = Field(default="anthropic", pattern="^(anthropic|openai|ollama)$")
    model: Optional[str] = None
    
    @validator('current_content')
    def validate_current_content(cls, v):
        if not v.strip():
            raise ValueError('Current content cannot be empty')
        return v.strip()
    
    @validator('historical_content')
    def validate_historical_content(cls, v):
        if v is not None and not v.strip():
            return None
        return v.strip() if v else None

class NoteGenerateResponse(BaseModel):
    """Schema for note generation response"""
    generated_note: str
    tokens_used: Optional[int] = None
    model_used: str
    provider_used: str
    template_used: str
    generation_time_ms: Optional[int] = None
```

#### 8. schemas/provider.py
```python
from pydantic import BaseModel, Field, HttpUrl, validator
from typing import Optional, Dict, Any, List
from datetime import datetime

class ProviderConfigBase(BaseModel):
    """Base provider configuration schema"""
    provider_name: str = Field(..., pattern="^(anthropic|openai|ollama)$")
    api_key: Optional[str] = None
    api_base_url: Optional[str] = None
    default_model: Optional[str] = None
    is_enabled: bool = True
    is_default: bool = False
    config_json: Optional[Dict[str, Any]] = None

class ProviderConfigCreate(ProviderConfigBase):
    """Schema for creating provider configuration"""
    pass

class ProviderConfigUpdate(BaseModel):
    """Schema for updating provider configuration (all fields optional)"""
    api_key: Optional[str] = None
    api_base_url: Optional[str] = None
    default_model: Optional[str] = None
    is_enabled: Optional[bool] = None
    is_default: Optional[bool] = None
    config_json: Optional[Dict[str, Any]] = None

class ProviderConfigResponse(ProviderConfigBase):
    """Schema for provider configuration response"""
    id: str
    created_at: datetime
    updated_at: Optional[datetime]
    
    @validator('api_key', pre=True, always=True)
    def mask_api_key(cls, v):
        """Mask API key for security"""
        if v and len(v) > 8:
            return f"{v[:4]}...{v[-4:]}"
        return "****" if v else None
    
    class Config:
        from_attributes = True

class ProviderModel(BaseModel):
    """Schema for provider model information"""
    id: str
    name: str
    description: Optional[str] = None

class ProviderInfo(BaseModel):
    """Schema for provider information"""
    provider_name: str
    is_configured: bool
    is_enabled: bool
    is_default: bool
    available_models: List[ProviderModel]
    default_model: Optional[str]

class ProviderTestResponse(BaseModel):
    """Schema for provider connection test response"""
    success: bool
    message: str
    available_models: Optional[List[str]] = None
    test_timestamp: datetime
```

#### 9. services/llm_service.py
```python
from abc import ABC, abstractmethod
from typing import Optional, Dict, Any, List

class LLMService(ABC):
    """Abstract base class for LLM providers"""
    
    @abstractmethod
    async def generate_completion(
        self,
        prompt: str,
        model: Optional[str] = None,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Generate completion from LLM
        
        Args:
            prompt: The prompt to send to the LLM
            model: Model identifier (uses default if None)
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            
        Returns:
            Dictionary containing:
                - content: Generated text
                - tokens_used: Number of tokens consumed
                - model: Model that was used
        """
        pass
    
    @abstractmethod
    async def list_models(self) -> List[Dict[str, Any]]:
        """
        List available models for this provider
        
        Returns:
            List of dictionaries with model information:
                - id: Model identifier
                - name: Human-readable model name
                - description: Model description
        """
        pass
    
    @abstractmethod
    def is_configured(self) -> bool:
        """
        Check if provider is properly configured
        
        Returns:
            True if provider can be used, False otherwise
        """
        pass
```

#### 10. services/anthropic_service.py
```python
from anthropic import AsyncAnthropic
from app.services.llm_service import LLMService
from app.config import get_settings
from typing import Optional, Dict, Any, List
import logging

logger = logging.getLogger(__name__)
settings = get_settings()

class AnthropicService(LLMService):
    """Service for Anthropic Claude API"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or settings.ANTHROPIC_API_KEY
        self.client = AsyncAnthropic(api_key=self.api_key) if self.api_key else None
        self.default_model = settings.ANTHROPIC_DEFAULT_MODEL
    
    def is_configured(self) -> bool:
        """Check if Anthropic API key is configured"""
        return bool(self.api_key and self.client)
    
    async def generate_completion(
        self,
        prompt: str,
        model: Optional[str] = None,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Generate completion using Anthropic Claude"""
        if not self.client:
            raise ValueError("Anthropic API key not configured")
        
        model = model or self.default_model
        max_tokens = max_tokens or settings.MAX_TOKENS
        temperature = temperature or settings.TEMPERATURE
        
        try:
            response = await self.client.messages.create(
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                messages=[{"role": "user", "content": prompt}]
            )
            
            return {
                "content": response.content[0].text,
                "tokens_used": response.usage.input_tokens + response.usage.output_tokens,
                "model": model
            }
        except Exception as e:
            logger.error(f"Anthropic API error: {str(e)}")
            raise Exception(f"Failed to generate completion: {str(e)}")
    
    async def list_models(self) -> List[Dict[str, Any]]:
        """List available Anthropic models"""
        return [
            {
                "id": "claude-opus-4-20250514",
                "name": "Claude Opus 4",
                "description": "Most capable model for complex tasks"
            },
            {
                "id": "claude-sonnet-4-5-20250929",
                "name": "Claude Sonnet 4.5",
                "description": "Balanced performance and efficiency"
            },
            {
                "id": "claude-sonnet-4-20250514",
                "name": "Claude Sonnet 4",
                "description": "Fast and efficient"
            },
            {
                "id": "claude-haiku-4-5-20251001",
                "name": "Claude Haiku 4.5",
                "description": "Fastest model for simple tasks"
            }
        ]
```

#### 11. services/openai_service.py
```python
from openai import AsyncOpenAI
from app.services.llm_service import LLMService
from app.config import get_settings
from typing import Optional, Dict, Any, List
import logging

logger = logging.getLogger(__name__)
settings = get_settings()

class OpenAIService(LLMService):
    """Service for OpenAI API"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or settings.OPENAI_API_KEY
        self.client = AsyncOpenAI(api_key=self.api_key) if self.api_key else None
        self.default_model = settings.OPENAI_DEFAULT_MODEL
    
    def is_configured(self) -> bool:
        """Check if OpenAI API key is configured"""
        return bool(self.api_key and self.client)
    
    async def generate_completion(
        self,
        prompt: str,
        model: Optional[str] = None,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Generate completion using OpenAI"""
        if not self.client:
            raise ValueError("OpenAI API key not configured")
        
        model = model or self.default_model
        max_tokens = max_tokens or settings.MAX_TOKENS
        temperature = temperature or settings.TEMPERATURE
        
        try:
            response = await self.client.chat.completions.create(
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                messages=[{"role": "user", "content": prompt}]
            )
            
            return {
                "content": response.choices[0].message.content,
                "tokens_used": response.usage.total_tokens,
                "model": model
            }
        except Exception as e:
            logger.error(f"OpenAI API error: {str(e)}")
            raise Exception(f"Failed to generate completion: {str(e)}")
    
    async def list_models(self) -> List[Dict[str, Any]]:
        """List available OpenAI models"""
        return [
            {
                "id": "gpt-4o",
                "name": "GPT-4o",
                "description": "Most capable GPT-4 model"
            },
            {
                "id": "gpt-4o-mini",
                "name": "GPT-4o Mini",
                "description": "Efficient GPT-4 model"
            },
            {
                "id": "gpt-4-turbo",
                "name": "GPT-4 Turbo",
                "description": "Previous generation flagship"
            },
            {
                "id": "gpt-3.5-turbo",
                "name": "GPT-3.5 Turbo",
                "description": "Fast and cost-effective"
            }
        ]
```

#### 12. services/ollama_service.py
```python
import httpx
from app.services.llm_service import LLMService
from app.config import get_settings
from typing import Optional, Dict, Any, List
import logging

logger = logging.getLogger(__name__)
settings = get_settings()

class OllamaService(LLMService):
    """Service for Ollama local LLM"""
    
    def __init__(self, base_url: Optional[str] = None):
        self.base_url = (base_url or settings.OLLAMA_BASE_URL).rstrip("/")
        self.default_model = settings.OLLAMA_DEFAULT_MODEL
    
    def is_configured(self) -> bool:
        """Check if Ollama is accessible"""
        try:
            response = httpx.get(f"{self.base_url}/api/tags", timeout=2.0)
            return response.status_code == 200
        except Exception as e:
            logger.debug(f"Ollama connection check failed: {str(e)}")
            return False
    
    async def generate_completion(
        self,
        prompt: str,
        model: Optional[str] = None,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Generate completion using Ollama"""
        model = model or self.default_model
        temperature = temperature or settings.TEMPERATURE
        max_tokens = max_tokens or settings.MAX_TOKENS
        
        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": model,
                        "prompt": prompt,
                        "stream": False,
                        "options": {
                            "temperature": temperature,
                            "num_predict": max_tokens
                        }
                    }
                )
                response.raise_for_status()
                data = response.json()
                
                return {
                    "content": data.get("response", ""),
                    "tokens_used": data.get("eval_count", 0) + data.get("prompt_eval_count", 0),
                    "model": model
                }
        except httpx.TimeoutException:
            logger.error(f"Ollama request timed out")
            raise Exception("Request timed out. Ollama may be processing a large prompt.")
        except httpx.HTTPStatusError as e:
            logger.error(f"Ollama HTTP error: {str(e)}")
            raise Exception(f"Ollama API error: {str(e)}")
        except Exception as e:
            logger.error(f"Ollama error: {str(e)}")
            raise Exception(f"Failed to generate completion: {str(e)}")
    
    async def list_models(self) -> List[Dict[str, Any]]:
        """List available Ollama models"""
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.get(f"{self.base_url}/api/tags")
                response.raise_for_status()
                data = response.json()
                
                return [
                    {
                        "id": model["name"],
                        "name": model["name"],
                        "description": f"Size: {self._format_size(model.get('size', 0))}"
                    }
                    for model in data.get("models", [])
                ]
        except Exception as e:
            logger.error(f"Failed to list Ollama models: {str(e)}")
            return []
    
    @staticmethod
    def _format_size(bytes_size: int) -> str:
        """Format bytes to human-readable size"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes_size < 1024.0:
                return f"{bytes_size:.1f} {unit}"
            bytes_size /= 1024.0
        return f"{bytes_size:.1f} TB"
```

#### 13. services/prompt_builder.py
```python
from typing import Optional

class PromptBuilder:
    """Service for building prompts for medical note generation"""
    
    @staticmethod
    def build_medical_note_prompt(
        template: str,
        current_content: str,
        historical_content: Optional[str] = None
    ) -> str:
        """
        Build complete prompt for medical note generation
        
        Args:
            template: The specialty-specific template instructions
            current_content: Current visit documentation
            historical_content: Optional historical patient information
            
        Returns:
            Complete formatted prompt ready for LLM
        """
        base_system = """You are a medical documentation specialist reformatting clinical notes.
Your task is to transform the provided documentation into a well-structured consultation note."""
        
        prompt_parts = [
            base_system,
            "",
            "SPECIALTY-SPECIFIC INSTRUCTIONS:",
            template,
            "",
            "=" * 80,
            "",
            "INPUT DOCUMENTATION:",
            ""
        ]
        
        if historical_content and historical_content.strip():
            prompt_parts.extend([
                "Historical Information:",
                "-" * 40,
                historical_content.strip(),
                "",
                "Current Visit Documentation:",
                "-" * 40,
                current_content.strip()
            ])
        else:
            prompt_parts.extend([
                "Historical Information: No historical information provided",
                "",
                "Current Visit Documentation:",
                "-" * 40,
                current_content.strip()
            ])
        
        prompt_parts.extend([
            "",
            "=" * 80,
            "",
            "TASK:",
            "Generate a formatted consultation note following the specialty-specific instructions above.",
            "If historical information is provided, incorporate relevant details to provide context.",
            "Focus primarily on the current visit documentation.",
            "Maintain a professional medical narrative style."
        ])
        
        return "\n".join(prompt_parts)
```

#### 14. services/template_service.py
```python
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models.template import Template
from app.schemas.template import TemplateCreate, TemplateUpdate
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)

class TemplateService:
    """Service for template management operations"""
    
    @staticmethod
    def get_all_templates(
        db: Session,
        sort_by: str = "specialty_name",
        order: str = "asc",
        search: Optional[str] = None
    ) -> List[Template]:
        """Get all templates with optional filtering and sorting"""
        query = db.query(Template)
        
        # Apply search filter
        if search:
            query = query.filter(Template.specialty_name.ilike(f"%{search}%"))
        
        # Apply sorting
        if sort_by == "created_at":
            sort_column = Template.created_at
        elif sort_by == "usage_count":
            sort_column = Template.usage_count
        else:
            sort_column = Template.specialty_name
        
        if order == "desc":
            query = query.order_by(sort_column.desc())
        else:
            query = query.order_by(sort_column.asc())
        
        return query.all()
    
    @staticmethod
    def get_template_by_id(db: Session, template_id: str) -> Optional[Template]:
        """Get a specific template by ID"""
        return db.query(Template).filter(Template.id == template_id).first()
    
    @staticmethod
    def create_template(db: Session, template: TemplateCreate) -> Template:
        """Create a new template"""
        try:
            # If this template is marked as default, unset other defaults
            if template.is_default:
                db.query(Template).update({Template.is_default: False})
            
            db_template = Template(**template.model_dump())
            db.add(db_template)
            db.commit()
            db.refresh(db_template)
            
            logger.info(f"Created template: {db_template.specialty_name}")
            return db_template
            
        except IntegrityError as e:
            db.rollback()
            logger.error(f"Failed to create template: {str(e)}")
            raise ValueError(f"Template with specialty name '{template.specialty_name}' already exists")
    
    @staticmethod
    def update_template(
        db: Session,
        template_id: str,
        template: TemplateUpdate
    ) -> Optional[Template]:
        """Update an existing template"""
        db_template = TemplateService.get_template_by_id(db, template_id)
        if not db_template:
            return None
        
        try:
            update_data = template.model_dump(exclude_unset=True)
            
            # If setting this template as default, unset other defaults
            if update_data.get("is_default"):
                db.query(Template).filter(Template.id != template_id).update(
                    {Template.is_default: False}
                )
            
            # Apply updates
            for field, value in update_data.items():
                setattr(db_template, field, value)
            
            db.commit()
            db.refresh(db_template)
            
            logger.info(f"Updated template: {db_template.specialty_name}")
            return db_template
            
        except IntegrityError as e:
            db.rollback()
            logger.error(f"Failed to update template: {str(e)}")
            raise ValueError(f"Template with specialty name '{template.specialty_name}' already exists")
    
    @staticmethod
    def delete_template(db: Session, template_id: str) -> bool:
        """Delete a template"""
        db_template = TemplateService.get_template_by_id(db, template_id)
        if not db_template:
            return False
        
        try:
            db.delete(db_template)
            db.commit()
            logger.info(f"Deleted template: {db_template.specialty_name}")
            return True
        except Exception as e:
            db.rollback()
            logger.error(f"Failed to delete template: {str(e)}")
            raise
    
    @staticmethod
    def increment_usage(db: Session, template_id: str):
        """Increment the usage counter for a template"""
        db_template = TemplateService.get_template_by_id(db, template_id)
        if db_template:
            db_template.usage_count += 1
            db.commit()
    
    @staticmethod
    def get_default_template(db: Session) -> Optional[Template]:
        """Get the default template"""
        return db.query(Template).filter(Template.is_default == True).first()
```

### API Routes Implementation

Due to length constraints, I'll provide the key routes file. The complete implementation follows the patterns shown in the API specification section.

#### 15. api/routes/notes.py
```python
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.note import NoteGenerateRequest, NoteGenerateResponse
from app.services.template_service import TemplateService
from app.services.prompt_builder import PromptBuilder
from app.services.anthropic_service import AnthropicService
from app.services.openai_service import OpenAIService
from app.services.ollama_service import OllamaService
from app.models.provider import ProviderConfig
import logging
import time

router = APIRouter(prefix="/api/v1/notes", tags=["notes"])
logger = logging.getLogger(__name__)

def get_llm_service(provider: str, db: Session):
    """Get appropriate LLM service based on provider"""
    # Get provider config from database
    config = db.query(ProviderConfig).filter(
        ProviderConfig.provider_name == provider
    ).first()
    
    # Create service instance
    if provider == "anthropic":
        api_key = config.api_key if config else None
        service = AnthropicService(api_key=api_key)
    elif provider == "openai":
        api_key = config.api_key if config else None
        service = OpenAIService(api_key=api_key)
    elif provider == "ollama":
        base_url = config.api_base_url if config else None
        service = OllamaService(base_url=base_url)
    else:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported provider: {provider}"
        )
    
    # Check if service is configured
    if not service.is_configured():
        raise HTTPException(
            status_code=400,
            detail=f"Provider '{provider}' is not properly configured. Please configure it in settings."
        )
    
    return service, config

@router.post("/generate", response_model=NoteGenerateResponse)
async def generate_note(
    request: NoteGenerateRequest,
    db: Session = Depends(get_db)
):
    """
    Generate formatted medical note using AI
    
    This endpoint takes historical and current documentation,
    applies a specialty template, and generates a formatted note.
    """
    start_time = time.time()
    
    # Get template
    template = TemplateService.get_template_by_id(db, request.template_id)
    if not template:
        raise HTTPException(
            status_code=404,
            detail=f"Template with ID '{request.template_id}' not found"
        )
    
    # Get LLM service
    try:
        llm_service, provider_config = get_llm_service(request.provider, db)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error initializing LLM service: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Failed to initialize LLM service"
        )
    
    # Build prompt
    prompt = PromptBuilder.build_medical_note_prompt(
        template=template.prompt_template,
        current_content=request.current_content,
        historical_content=request.historical_content
    )
    
    # Determine model to use
    model = request.model
    if not model and provider_config:
        model = provider_config.default_model
    
    # Generate note
    try:
        result = await llm_service.generate_completion(
            prompt=prompt,
            model=model
        )
        
        # Increment template usage counter
        TemplateService.increment_usage(db, request.template_id)
        
        # Calculate generation time
        generation_time_ms = int((time.time() - start_time) * 1000)
        
        return NoteGenerateResponse(
            generated_note=result["content"],
            tokens_used=result.get("tokens_used"),
            model_used=result["model"],
            provider_used=request.provider,
            template_used=template.specialty_name,
            generation_time_ms=generation_time_ms
        )
        
    except Exception as e:
        logger.error(f"Error generating note: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate note: {str(e)}"
        )
```

### Requirements.txt
```txt
# Web Framework
fastapi==0.109.0
uvicorn[standard]==0.27.0
python-multipart==0.0.6

# Database
sqlalchemy==2.0.25
alembic==1.13.1

# LLM Providers
anthropic==0.18.1
openai==1.12.0
httpx==0.26.0

# Validation & Config
pydantic==2.5.3
pydantic-settings==2.1.0

# Utilities
python-dotenv==1.0.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4

# Testing
pytest==7.4.4
pytest-asyncio==0.23.3
httpx==0.26.0
```

### .env.example
```bash
# Application Settings
APP_NAME=Medical Note Formatter
APP_VERSION=1.0.0
APP_HOST=0.0.0.0
APP_PORT=8000
DEBUG=false

# Database
DATABASE_URL=sqlite:///./medical_notes.db
# DATABASE_URL=postgresql://user:password@localhost/medical_notes

# CORS - Add your frontend URLs
CORS_ORIGINS=["http://localhost:3000", "http://localhost:5173"]

# LLM Provider API Keys
ANTHROPIC_API_KEY=your-anthropic-api-key-here
OPENAI_API_KEY=your-openai-api-key-here
OLLAMA_BASE_URL=http://localhost:11434

# Default Models
ANTHROPIC_DEFAULT_MODEL=claude-sonnet-4-5-20250929
OPENAI_DEFAULT_MODEL=gpt-4o
OLLAMA_DEFAULT_MODEL=llama2

# Generation Settings
MAX_TOKENS=8000
TEMPERATURE=0.7

# Security
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Dockerfile (Backend)
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## Frontend Implementation

### Project Structure

```
frontend/
├── public/
│   ├── index.html
│   └── favicon.ico
├── src/
│   ├── components/
│   │   ├── NoteGenerator.tsx
│   │   ├── TemplateManager.tsx
│   │   ├── TemplateList.tsx
│   │   ├── TemplateEditor.tsx
│   │   ├── ProviderSettings.tsx
│   │   ├── ModelSelector.tsx
│   │   └── Layout.tsx
│   ├── services/
│   │   └── api.ts
│   ├── types/
│   │   └── index.ts
│   ├── hooks/
│   │   ├── useProviders.ts
│   │   └── useTemplates.ts
│   ├── utils/
│   │   └── constants.ts
│   ├── App.tsx
│   ├── main.tsx
│   └── index.css
├── package.json
├── tsconfig.json
├── vite.config.ts
├── tailwind.config.js
├── postcss.config.js
└── Dockerfile
```

### Key Frontend Files

#### package.json
```json
{
  "name": "medical-note-formatter-frontend",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview",
    "lint": "eslint . --ext ts,tsx"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.21.0",
    "axios": "^1.6.2",
    "lucide-react": "^0.300.0"
  },
  "devDependencies": {
    "@types/react": "^18.2.43",
    "@types/react-dom": "^18.2.17",
    "@typescript-eslint/eslint-plugin": "^6.14.0",
    "@typescript-eslint/parser": "^6.14.0",
    "@vitejs/plugin-react": "^4.2.1",
    "autoprefixer": "^10.4.16",
    "eslint": "^8.55.0",
    "eslint-plugin-react-hooks": "^4.6.0",
    "postcss": "^8.4.32",
    "tailwindcss": "^3.4.0",
    "typescript": "^5.2.2",
    "vite": "^5.0.8"
  }
}
```

#### types/index.ts
```typescript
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
```

#### services/api.ts
```typescript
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
    throw new Error(error.response.data?.detail || 'An error occurred');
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
```

#### App.tsx (Basic Structure)
```typescript
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import NoteGenerator from './components/NoteGenerator';
import TemplateManager from './components/TemplateManager';
import ProviderSettings from './components/ProviderSettings';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <nav className="bg-white shadow-sm">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16">
              <div className="flex space-x-8">
                <Link
                  to="/"
                  className="inline-flex items-center px-1 pt-1 text-sm font-medium text-gray-900"
                >
                  Generate Note
                </Link>
                <Link
                  to="/templates"
                  className="inline-flex items-center px-1 pt-1 text-sm font-medium text-gray-500 hover:text-gray-900"
                >
                  Templates
                </Link>
                <Link
                  to="/settings"
                  className="inline-flex items-center px-1 pt-1 text-sm font-medium text-gray-500 hover:text-gray-900"
                >
                  Settings
                </Link>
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
```

### Docker Compose

```yaml
version: '3.8'

services:
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=sqlite:///./medical_notes.db
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - OLLAMA_BASE_URL=http://host.docker.internal:11434
    volumes:
      - ./backend:/app
      - backend-data:/app/data
    depends_on:
      - db
    networks:
      - app-network

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      - VITE_API_BASE_URL=http://localhost:8000
    volumes:
      - ./frontend:/app
      - /app/node_modules
    networks:
      - app-network

  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_USER=medicalapp
      - POSTGRES_PASSWORD=changeme
      - POSTGRES_DB=medical_notes
    volumes:
      - postgres-data:/var/lib/postgresql/data
    networks:
      - app-network
    ports:
      - "5432:5432"

volumes:
  backend-data:
  postgres-data:

networks:
  app-network:
    driver: bridge
```

---

## Implementation Phases

### Phase 1: Core Backend (Week 1)
**Goal:** Working API with database and one LLM provider

**Tasks:**
1. Set up project structure
2. Configure FastAPI, SQLAlchemy, database
3. Implement Template model and CRUD operations
4. Implement Anthropic service
5. Create note generation endpoint
6. Add seed data with example templates
7. Test all endpoints with Postman/curl

**Deliverables:**
- Working REST API
- Database with seed templates
- Note generation working with Anthropic

### Phase 2: Multi-Provider Support (Week 2)
**Goal:** Support all three LLM providers

**Tasks:**
1. Implement ProviderConfig model
2. Create OpenAI service
3. Create Ollama service
4. Add provider configuration endpoints
5. Update note generation to support provider selection
6. Add provider testing endpoint
7. Test with all three providers

**Deliverables:**
- Provider management system
- Working note generation with Anthropic, OpenAI, Ollama
- Provider configuration API

### Phase 3: Frontend Development (Week 3)
**Goal:** Complete user interface

**Tasks:**
1. Set up React + TypeScript + Vite project
2. Configure Tailwind CSS
3. Create API service layer
4. Build NoteGenerator component
5. Build TemplateManager component
6. Build ProviderSettings component
7. Connect all components to backend API
8. Add loading states and error handling

**Deliverables:**
- Complete web interface
- All features accessible via UI
- Responsive design

### Phase 4: Polish & Deployment (Week 4)
**Goal:** Production-ready application

**Tasks:**
1. Create Docker containers
2. Set up docker-compose
3. Add comprehensive error handling
4. Implement input validation
5. Add usage analytics (optional)
6. Write documentation
7. Create deployment guide
8. Security audit

**Deliverables:**
- Dockerized application
- Complete documentation
- Deployment instructions
- README with setup guide

---

## Security Considerations

### API Security
1. **API Key Storage:** Encrypt API keys at rest (use cryptography library)
2. **Environment Variables:** Never commit .env files
3. **CORS:** Restrict to known frontend URLs
4. **Rate Limiting:** Implement to prevent abuse (future)
5. **Input Validation:** Sanitize all user inputs
6. **SQL Injection:** Use ORM (SQLAlchemy) with parameterized queries

### PHI/HIPAA Compliance
1. **No Data Storage:** Application does NOT store patient information
2. **Ephemeral Processing:** Notes generated in memory, not persisted
3. **Logging:** Avoid logging patient data
4. **Disclaimer:** Add prominent disclaimer about PHI handling
5. **User Responsibility:** Users responsible for de-identification
6. **Audit Trail:** Consider adding audit logging (Phase 2)

### Authentication (Future)
1. JWT-based authentication
2. Password hashing with bcrypt
3. Role-based access control
4. Session management

---

## Testing Requirements

### Unit Tests
```python
# Test template CRUD operations
# Test prompt building logic
# Test LLM service initialization
# Test provider configuration
```

### Integration Tests
```python
# Test end-to-end note generation
# Test provider switching
# Test error handling
# Test database operations
```

### User Acceptance Testing
- Medical professionals test output quality
- Test all user workflows
- Verify specialty templates produce correct format
- Test with edge cases (very long notes, missing data)

---

## Getting Started with Claude Code

### Step 1: Create Project Directory
```bash
mkdir medical-note-formatter
cd medical-note-formatter
```

### Step 2: Save This Document
```bash
# Save this specification as PROJECT_SPEC.md
```

### Step 3: Start Claude Code
```bash
claude-code
```

### Step 4: Initial Prompt
```
I have a complete project specification in PROJECT_SPEC.md. Please:

1. Read and understand the full specification
2. Create the directory structure for both backend and frontend
3. Start with Phase 1: Backend Core
   - Set up FastAPI project structure
   - Create requirements.txt with all dependencies
   - Implement database models (Template, ProviderConfig)
   - Create the Anthropic service
   - Build basic API endpoints

Let's start by creating the backend directory structure and requirements.txt file.
```

### Step 5: Iterative Development
Continue working through phases, testing each component before moving to the next.

---

## Appendix

### Useful Commands

#### Backend Development
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run development server
uvicorn app.main:app --reload --port 8000

# Run tests
pytest

# Create database migration
alembic revision --autogenerate -m "description"
alembic upgrade head
```

#### Frontend Development
```bash
# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

#### Docker
```bash
# Build and start all services
docker-compose up --build

# Stop all services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild specific service
docker-compose up --build backend
```

### Troubleshooting

**Common Issues:**

1. **Ollama not connecting:**
   - Ensure Ollama is running: `ollama serve`
   - Check URL: `http://localhost:11434`
   - Pull models: `ollama pull llama2`

2. **Database errors:**
   - Delete database file and restart
   - Check migrations: `alembic current`

3. **CORS errors:**
   - Verify frontend URL in CORS_ORIGINS
   - Check browser console for details

4. **API key errors:**
   - Verify keys in .env file
   - Check provider configuration in database

---

## Support & Resources

### Documentation Links
- FastAPI: https://fastapi.tiangolo.com/
- React: https://react.dev/
- Anthropic API: https://docs.anthropic.com/
- OpenAI API: https://platform.openai.com/docs/
- Ollama: https://ollama.ai/

### Project Repository Structure
```
medical-note-formatter/
├── backend/          # FastAPI backend
├── frontend/         # React frontend
├── docs/            # Additional documentation
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

**End of Specification**

This specification provides everything needed to build the Medical Note Reformatting Application. Follow the implementation phases systematically, test thoroughly at each step, and refer back to this document when questions arise.