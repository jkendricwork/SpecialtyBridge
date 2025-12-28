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
