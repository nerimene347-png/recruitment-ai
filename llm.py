"""LLM factory: one place to choose the model provider for all agents."""
import os

from dotenv import load_dotenv
from langchain_core.language_models.chat_models import BaseChatModel

load_dotenv()


def get_llm(temperature: float = 0.0) -> BaseChatModel:
    """Return a chat model based on LLM_PROVIDER / LLM_MODEL in the .env file.

    Temperature is 0 by default so scoring stays as consistent as possible.
    """
    provider = os.getenv("LLM_PROVIDER", "ollama").lower()
    model = os.getenv("LLM_MODEL")

    if provider == "anthropic":
        from langchain_anthropic import ChatAnthropic

        return ChatAnthropic(
            model=model or "claude-haiku-5-5",
            temperature=temperature,
            max_tokens=2000,
        )
    if provider == "openai":
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(model=model or "gpt-4o-mini", temperature=temperature)
    if provider == "ollama":
        from langchain_ollama import ChatOllama

        return ChatOllama(model=model or "llama3.1", temperature=temperature)

    raise ValueError(
        f"Unknown LLM_PROVIDER '{provider}'. Use: ollama, anthropic or openai."
    )