"""
API routes for AI-assisted writing features.

Every endpoint here delegates the actual OpenAI Responses API call to
`app/ai/service.py`, and translates AI-layer exceptions into
appropriate HTTP responses:

    * AIConfigurationError -> 503 (feature unavailable, not the caller's fault)
    * AIRequestError        -> 502 (upstream service failed)
    * AIResponseParsingError -> 502 (upstream response was malformed)
"""
from __future__ import annotations

from collections.abc import Callable
from typing import TypeVar

from fastapi import APIRouter, HTTPException

from app.ai import service
from app.ai.client import AIConfigurationError, AIRequestError, AIResponseParsingError
from app.schemas import (
    GenerateArticleRequest,
    GenerateArticleResponse,
    GenerateSummaryRequest,
    GenerateSummaryResponse,
    GenerateTagsRequest,
    GenerateTagsResponse,
    GenerateTitlesRequest,
    GenerateTitlesResponse,
    GrammarCorrectionRequest,
    GrammarCorrectionResponse,
    ImproveWritingRequest,
    ImproveWritingResponse,
    SeoOptimizeRequest,
    SeoOptimizeResponse,
)

router = APIRouter(prefix="/api/ai", tags=["ai"])

T = TypeVar("T")


def _run(func: Callable[[], T]) -> T:
    """Execute an AI service call, translating exceptions into HTTP errors."""
    try:
        return func()
    except AIConfigurationError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except AIRequestError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except AIResponseParsingError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@router.post("/generate-article", response_model=GenerateArticleResponse)
def generate_article(payload: GenerateArticleRequest) -> GenerateArticleResponse:
    """Generate a complete draft article (title, Markdown body, excerpt) from a topic."""
    result = _run(
        lambda: service.generate_article(
            payload.topic, payload.tone, payload.length, payload.keywords
        )
    )
    return GenerateArticleResponse(**result)


@router.post("/improve-writing", response_model=ImproveWritingResponse)
def improve_writing(payload: ImproveWritingRequest) -> ImproveWritingResponse:
    """Improve the clarity, flow, and engagement of existing Markdown content."""
    result = _run(
        lambda: service.improve_writing(payload.content_markdown, payload.instructions)
    )
    return ImproveWritingResponse(**result)


@router.post("/grammar-correction", response_model=GrammarCorrectionResponse)
def grammar_correction(payload: GrammarCorrectionRequest) -> GrammarCorrectionResponse:
    """Correct spelling, grammar, and punctuation in Markdown content."""
    result = _run(lambda: service.correct_grammar(payload.content_markdown))
    return GrammarCorrectionResponse(**result)


@router.post("/seo-optimize", response_model=SeoOptimizeResponse)
def seo_optimize(payload: SeoOptimizeRequest) -> SeoOptimizeResponse:
    """Generate an SEO title, meta description, and suggested keywords."""
    result = _run(lambda: service.optimize_seo(payload.title, payload.content_markdown))
    return SeoOptimizeResponse(**result)


@router.post("/generate-titles", response_model=GenerateTitlesResponse)
def generate_titles(payload: GenerateTitlesRequest) -> GenerateTitlesResponse:
    """Generate several candidate titles for existing Markdown content."""
    result = _run(lambda: service.generate_titles(payload.content_markdown, payload.count))
    return GenerateTitlesResponse(**result)


@router.post("/generate-summary", response_model=GenerateSummaryResponse)
def generate_summary(payload: GenerateSummaryRequest) -> GenerateSummaryResponse:
    """Generate a short summary/excerpt for existing Markdown content."""
    result = _run(
        lambda: service.generate_summary(payload.content_markdown, payload.max_words)
    )
    return GenerateSummaryResponse(**result)


@router.post("/generate-tags", response_model=GenerateTagsResponse)
def generate_tags(payload: GenerateTagsRequest) -> GenerateTagsResponse:
    """Generate suggested tags for existing Markdown content."""
    result = _run(lambda: service.generate_tags(payload.content_markdown, payload.max_tags))
    return GenerateTagsResponse(**result)
