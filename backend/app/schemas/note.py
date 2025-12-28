from pydantic import BaseModel, Field, field_validator
from typing import Optional


class NoteGenerateRequest(BaseModel):
    """Schema for note generation request"""
    historical_content: Optional[str] = None
    current_content: str = Field(..., min_length=10)
    template_id: str
    provider: str = Field(default="anthropic", pattern="^(anthropic|openai|ollama)$")
    model: Optional[str] = None

    @field_validator('current_content')
    @classmethod
    def validate_current_content(cls, v):
        if not v.strip():
            raise ValueError('Current content cannot be empty')
        return v.strip()

    @field_validator('historical_content')
    @classmethod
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
