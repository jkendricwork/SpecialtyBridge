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
