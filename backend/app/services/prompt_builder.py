from typing import Optional


class PromptBuilder:
    """Service for building prompts for medical note generation"""

    @staticmethod
    def build_medical_note_prompt(
        template: str,
        current_content: str,
        historical_content: Optional[str] = None
    ) -> str:
        """
        Build complete prompt for medical note generation

        Args:
            template: The specialty-specific template instructions
            current_content: Current visit documentation
            historical_content: Optional historical patient information

        Returns:
            Complete formatted prompt ready for LLM
        """
        base_system = """You are a medical documentation specialist reformatting clinical notes.
Your task is to transform the provided documentation into a well-structured consultation note."""

        prompt_parts = [
            base_system,
            "",
            "SPECIALTY-SPECIFIC INSTRUCTIONS:",
            template,
            "",
            "=" * 80,
            "",
            "INPUT DOCUMENTATION:",
            ""
        ]

        if historical_content and historical_content.strip():
            prompt_parts.extend([
                "Historical Information:",
                "-" * 40,
                historical_content.strip(),
                "",
                "Current Visit Documentation:",
                "-" * 40,
                current_content.strip()
            ])
        else:
            prompt_parts.extend([
                "Historical Information: No historical information provided",
                "",
                "Current Visit Documentation:",
                "-" * 40,
                current_content.strip()
            ])

        prompt_parts.extend([
            "",
            "=" * 80,
            "",
            "TASK:",
            "Generate a formatted consultation note following the specialty-specific instructions above.",
            "If historical information is provided, incorporate relevant details to provide context.",
            "Focus primarily on the current visit documentation.",
            "Maintain a professional medical narrative style."
        ])

        return "\n".join(prompt_parts)
