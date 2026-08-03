"""
Lightweight SEO helper utilities.

These are simple heuristics (not a replacement for the AI-powered SEO
endpoint in `app/routers/ai.py`) used to provide sensible defaults
when a post is saved without explicit SEO fields.
"""
from __future__ import annotations

from app.utils.markdown_utils import make_excerpt


def default_seo_title(title: str, site_name: str = "AI Blog") -> str:
    """Build a default SEO title, trimmed to a search-engine-friendly length."""
    combined = f"{title} | {site_name}"
    return combined if len(combined) <= 60 else combined[:57].rstrip() + "..."


def default_seo_description(content_markdown: str) -> str:
    """Build a default SEO meta description from post content."""
    return make_excerpt(content_markdown, max_chars=155)
