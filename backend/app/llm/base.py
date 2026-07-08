"""Adapter LLM / LLM adapter.

Giấu provider (Anthropic/OpenAI) sau một interface chung. Service chỉ gọi `get_llm()`
mà không cần biết dùng provider nào ⇒ đổi provider = đổi 1 chỗ, không sửa service.
"""
from abc import ABC, abstractmethod

from app.core.config import settings


class LLMClient(ABC):
    """Interface tối thiểu cho một LLM provider."""

    @abstractmethod
    def complete(self, prompt: str, *, model: str | None = None) -> str:
        """Sinh text từ prompt. TODO: mở rộng cho messages/streaming/tools khi cần."""
        ...


class AnthropicClient(LLMClient):
    def complete(self, prompt: str, *, model: str | None = None) -> str:
        # TODO: hiện thực bằng SDK `anthropic`.
        #   from anthropic import Anthropic
        #   client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)
        #   resp = client.messages.create(model=model or settings.LLM_MODEL, ...)
        raise NotImplementedError("Điền code gọi Anthropic ở đây")


def get_llm() -> LLMClient:
    """Factory: trả client theo LLM_PROVIDER trong .env."""
    match settings.LLM_PROVIDER:
        case "anthropic":
            return AnthropicClient()
        # case "openai":
        #     return OpenAIClient()
        case _:
            raise ValueError(f"Provider chưa hỗ trợ: {settings.LLM_PROVIDER}")
