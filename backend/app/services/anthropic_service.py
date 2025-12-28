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
