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
