from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.provider import (
    ProviderConfigUpdate,
    ProviderConfigResponse,
    ProviderInfo,
    ProviderTestResponse,
    ProviderModel
)
from app.models.provider import ProviderConfig
from app.services.anthropic_service import AnthropicService
from app.services.openai_service import OpenAIService
from app.services.ollama_service import OllamaService
from typing import List
from datetime import datetime
import logging

router = APIRouter(prefix="/api/v1/providers", tags=["providers"])
logger = logging.getLogger(__name__)


@router.get("", response_model=List[ProviderInfo])
async def list_providers(db: Session = Depends(get_db)):
    """List all providers with their configuration status and available models"""
    providers_info = []

    for provider_name in ["anthropic", "openai", "ollama"]:
        config = db.query(ProviderConfig).filter(
            ProviderConfig.provider_name == provider_name
        ).first()

        # Get service instance
        if provider_name == "anthropic":
            service = AnthropicService(api_key=config.api_key if config else None)
        elif provider_name == "openai":
            service = OpenAIService(api_key=config.api_key if config else None)
        else:  # ollama
            service = OllamaService(base_url=config.api_base_url if config else None)

        # Get available models
        try:
            models_data = await service.list_models()
            available_models = [
                ProviderModel(
                    id=m["id"],
                    name=m["name"],
                    description=m.get("description")
                )
                for m in models_data
            ]
        except Exception as e:
            logger.error(f"Failed to list models for {provider_name}: {str(e)}")
            available_models = []

        providers_info.append(
            ProviderInfo(
                provider_name=provider_name,
                is_configured=service.is_configured(),
                is_enabled=config.is_enabled if config else False,
                is_default=config.is_default if config else False,
                available_models=available_models,
                default_model=config.default_model if config else None
            )
        )

    return providers_info


@router.get("/{provider_name}/config", response_model=ProviderConfigResponse)
def get_provider_config(provider_name: str, db: Session = Depends(get_db)):
    """Get configuration for a specific provider"""
    config = db.query(ProviderConfig).filter(
        ProviderConfig.provider_name == provider_name
    ).first()

    if not config:
        raise HTTPException(status_code=404, detail="Provider configuration not found")

    return config


@router.put("/{provider_name}/config", response_model=ProviderConfigResponse)
def update_provider_config(
    provider_name: str,
    config_update: ProviderConfigUpdate,
    db: Session = Depends(get_db)
):
    """Update configuration for a specific provider"""
    config = db.query(ProviderConfig).filter(
        ProviderConfig.provider_name == provider_name
    ).first()

    if not config:
        raise HTTPException(status_code=404, detail="Provider configuration not found")

    update_data = config_update.model_dump(exclude_unset=True)

    # If setting this provider as default, unset other defaults
    if update_data.get("is_default"):
        db.query(ProviderConfig).filter(
            ProviderConfig.provider_name != provider_name
        ).update({ProviderConfig.is_default: False})

    # Apply updates
    for field, value in update_data.items():
        setattr(config, field, value)

    db.commit()
    db.refresh(config)

    logger.info(f"Updated provider config: {provider_name}")
    return config


@router.post("/{provider_name}/test", response_model=ProviderTestResponse)
async def test_provider_connection(provider_name: str, db: Session = Depends(get_db)):
    """Test connection to a specific provider"""
    config = db.query(ProviderConfig).filter(
        ProviderConfig.provider_name == provider_name
    ).first()

    if not config:
        raise HTTPException(status_code=404, detail="Provider configuration not found")

    # Get service instance
    try:
        if provider_name == "anthropic":
            service = AnthropicService(api_key=config.api_key)
        elif provider_name == "openai":
            service = OpenAIService(api_key=config.api_key)
        elif provider_name == "ollama":
            service = OllamaService(base_url=config.api_base_url)
        else:
            raise HTTPException(status_code=400, detail="Invalid provider name")

        if not service.is_configured():
            raise HTTPException(
                status_code=400,
                detail=f"Provider '{provider_name}' is not properly configured"
            )

        # Try to list models as a connection test
        models = await service.list_models()
        model_ids = [m["id"] for m in models]

        return ProviderTestResponse(
            success=True,
            message="Connection successful",
            available_models=model_ids,
            test_timestamp=datetime.now()
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Provider connection test failed: {str(e)}")
        return ProviderTestResponse(
            success=False,
            message=f"Connection failed: {str(e)}",
            available_models=None,
            test_timestamp=datetime.now()
        )
