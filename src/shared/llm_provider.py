"""LLM Provider factory for multi-provider support."""

import os
from typing import Any

from langchain_core.language_models import BaseChatModel


def get_llm(
    temperature: float = 0.3,
    model: str | None = None,
    base_url: str | None = None,
    api_key: str | None = None,
    **kwargs: Any,
) -> BaseChatModel:
    """Create an OpenAI-compatible chat model.

    Explicit arguments take precedence over environment variables:
      - LLM_BASE_URL or OPENAI_BASE_URL
      - LLM_MODEL or LLM_MODEL_NAME
      - LLM_API_KEY
    """
    llm_url = base_url or os.getenv("LLM_BASE_URL") or os.getenv("OPENAI_BASE_URL")
    llm_model = model or os.getenv("LLM_MODEL") or os.getenv("LLM_MODEL_NAME")
    llm_key = api_key or os.getenv("LLM_API_KEY")

    llm_url = llm_url.strip() if isinstance(llm_url, str) else None
    llm_model = llm_model.strip() if isinstance(llm_model, str) else None
    llm_key = llm_key.strip() if isinstance(llm_key, str) else None

    if not llm_model:
        raise ValueError("Missing model name. Set LLM_MODEL or LLM_MODEL_NAME.")
    if not llm_key:
        raise ValueError("Missing API key. Set LLM_API_KEY.")
    if not llm_url:
        raise ValueError("Missing API base URL. Set LLM_BASE_URL or OPENAI_BASE_URL.")

    from langchain_openai import ChatOpenAI

    return ChatOpenAI(
        model=llm_model,
        base_url=llm_url,
        api_key=llm_key,
        temperature=temperature,
        **kwargs,
    )
