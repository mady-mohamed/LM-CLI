"""LLM client abstraction."""

from dataclasses import dataclass


@dataclass
class LLMClient:
    """Minimal client placeholder for language model interactions."""

    model: str = "default"

    def complete(self, prompt: str) -> str:
        """Return a completion for a prompt."""
        raise NotImplementedError("LLM completion is not implemented yet")
