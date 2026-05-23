"""
core/llm.py — Shared LLM factory with rate-limit retry logic.

Centralises ChatMistralAI instantiation so that model name, API key,
and temperature are never scattered across multiple files.

Rate limiting strategy:
  - Mistral free tier: ~1 req/s, limited tokens/min
  - We wrap invoke calls with exponential backoff on 429 errors
  - Sequential chunk processing in summarizer prevents burst requests
"""

from __future__ import annotations

import logging
import time
import random
from typing import Any

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import BaseMessage

from config import MISTRAL_API_KEY, MISTRAL_MODEL

logger = logging.getLogger(__name__)

# ── Retry settings ─────────────────────────────────────────────────────────────
_MAX_RETRIES   = 6       # maximum number of retry attempts
_BASE_DELAY    = 5.0     # initial wait in seconds on first 429
_MAX_DELAY     = 90.0    # cap the backoff at 90 seconds
_JITTER        = 2.0     # random jitter ± seconds to avoid thundering herd


def _is_rate_limit_error(exc: Exception) -> bool:
    """Return True if the exception is a Mistral 429 rate-limit error."""
    msg = str(exc).lower()
    return "429" in msg or "rate limit" in msg or "rate_limited" in msg


class _RateLimitSafeChat(ChatMistralAI):
    """
    ChatMistralAI subclass that transparently retries on 429 errors
    using exponential backoff with jitter.
    """

    def invoke(self, input: Any, config: Any = None, **kwargs) -> BaseMessage:
        delay = _BASE_DELAY
        for attempt in range(1, _MAX_RETRIES + 1):
            try:
                return super().invoke(input, config, **kwargs)
            except Exception as exc:
                if _is_rate_limit_error(exc) and attempt < _MAX_RETRIES:
                    jitter = random.uniform(-_JITTER, _JITTER)
                    wait = min(delay + jitter, _MAX_DELAY)
                    logger.warning(
                        "Mistral rate limit hit (attempt %d/%d). "
                        "Waiting %.1fs before retry…",
                        attempt, _MAX_RETRIES, wait,
                    )
                    time.sleep(wait)
                    delay = min(delay * 2, _MAX_DELAY)  # exponential backoff
                else:
                    raise


def get_llm(temperature: float = 0.3) -> _RateLimitSafeChat:
    """
    Return a configured ChatMistralAI instance with automatic rate-limit retry.

    Args:
        temperature: Sampling temperature (0 = deterministic, 1 = creative).

    Returns:
        A ready-to-use ChatMistralAI chat model that handles 429 transparently.
    """
    if not MISTRAL_API_KEY:
        raise RuntimeError(
            "MISTRAL_API_KEY is not set. Add it to your .env file or environment."
        )
    return _RateLimitSafeChat(
        model=MISTRAL_MODEL,
        mistral_api_key=MISTRAL_API_KEY,
        temperature=temperature,
    )
