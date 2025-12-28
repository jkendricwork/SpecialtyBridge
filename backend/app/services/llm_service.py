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
