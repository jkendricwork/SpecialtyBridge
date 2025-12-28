from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional


class TemplateBase(BaseModel):
    """Base template schema"""
    specialty_name: str = Field(..., max_length=200, min_length=1)
    description: Optional[str] = Field(None, max_length=500)
    prompt_template: str = Field(..., min_length=100)
    is_default: bool = False

    @field_validator('specialty_name')
    @classmethod
    def validate_specialty_name(cls, v):
        if not v.strip():
            raise ValueError('Specialty name cannot be empty')
        return v.strip()

    @field_validator('prompt_template')
    @classmethod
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
