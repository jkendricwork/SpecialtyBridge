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
