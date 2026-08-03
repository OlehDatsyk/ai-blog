"""
Thin wrapper around the OpenAI Responses API.

All AI-assisted features in this application (article generation,
writing improvement, SEO optimization, grammar correction, title
generation, summarization, and tag suggestion) go through this single
module. Centralizing the API calls here means:

    * There is exactly one place that knows how to talk to OpenAI.
    * Swapping models, adding retries, or adding logging only requires
      editing this file.
    * Errors are translated into a small set of application-specific
      exceptions that routers can handle uniformly.

This module intentionally uses the Responses API (`client.responses.create`)
rather than the older Chat Completions API, per the project's AI
integration requirements.
"""
from __future__ import annotations

import json
import logging
from typing import Any

from openai import APIConnectionError, APIStatusError, OpenAI

from app.config import get_settings

logger = logging.getLogger(__name__)


class AIConfigurationError(RuntimeError):
    """Raised when the AI client is used without a configured API key."""


class AIRequestError(RuntimeError):
    """Raised when a call to the OpenAI API fails."""


class AIResponseParsingError(RuntimeError):
    """Raised when the model's response cannot be parsed as expected."""


def _get_client() -> OpenAI:
    settings = get_settings()
    if not settings.openai_api_key:
        raise AIConfigurationError(
            "OPENAI_API_KEY is not configured. Add it to your .env file to use "
            "AI features. See INSTRUCTION.md for setup instructions."
        )
    return OpenAI(api_key=settings.openai_api_key)


def generate_text(
    *,
    instructions: str,
    input_text: str,
    temperature: float = 0.7,
) -> str:
    """Call the OpenAI Responses API and return the plain-text output.

    Args:
        instructions: System-level instructions (persona, constraints).
        input_text: The user-facing prompt content.
        temperature: Sampling temperature, higher = more creative.

    Returns:
        The model's text output, stripped of leading/trailing whitespace.

    Raises:
        AIConfigurationError: If no API key is configured.
        AIRequestError: If the API call fails.
    """
    settings = get_settings()
    client = _get_client()

    try:
        response = client.responses.create(
            model=settings.openai_model,
            instructions=instructions,
            input=input_text,
            temperature=temperature,
        )
    except APIConnectionError as exc:
        logger.exception("Network error while calling OpenAI Responses API")
        raise AIRequestError(
            "Could not reach the OpenAI API. Check your internet connection."
        ) from exc
    except APIStatusError as exc:
        logger.exception("OpenAI API returned an error status")
        raise AIRequestError(
            f"The OpenAI API returned an error (status {exc.status_code}): "
            f"{exc.message}"
        ) from exc
    except Exception as exc:  # pragma: no cover - safety net
        logger.exception("Unexpected error while calling OpenAI Responses API")
        raise AIRequestError(f"Unexpected error calling the AI service: {exc}") from exc

    text = getattr(response, "output_text", None)
    if not text:
        raise AIResponseParsingError("The AI service returned an empty response.")
    return text.strip()


def generate_json(
    *,
    instructions: str,
    input_text: str,
    temperature: float = 0.4,
) -> dict[str, Any]:
    """Call the Responses API and parse the output as JSON.

    The prompt (see `app/ai/prompts.py`) must instruct the model to
    respond with only a JSON object. This helper strips common
    formatting mistakes (e.g. accidental Markdown code fences) before
    parsing.

    Raises:
        AIConfigurationError: If no API key is configured.
        AIRequestError: If the API call fails.
        AIResponseParsingError: If the output is not valid JSON.
    """
    raw = generate_text(
        instructions=instructions,
        input_text=input_text,
        temperature=temperature,
    )

    cleaned = raw.strip()
    if cleaned.startswith("```"):
        # Strip a leading ```json / ``` fence and trailing ``` fence, if present.
        cleaned = cleaned.strip("`")
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:]
        cleaned = cleaned.strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as exc:
        logger.error("Failed to parse AI JSON response: %s", raw)
        raise AIResponseParsingError(
            "The AI service returned a response that could not be understood. "
            "Please try again."
        ) from exc
