from pydantic import BaseModel, Field, field_validator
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

    @field_validator('api_key', mode='before')
    @classmethod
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
