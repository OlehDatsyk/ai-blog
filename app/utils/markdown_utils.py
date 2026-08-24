"""
Markdown rendering utilities.

Wraps the `markdown` library with a consistent set of extensions used
across the app (fenced code blocks, tables, table of contents, etc.)
and provides a helper to derive a plain-text excerpt from Markdown
source (useful for search indexing and SEO descriptions).
"""
from __future__ import annotations

import re

import bleach
import markdown as md

_MARKDOWN_EXTENSIONS = [
    "extra",
    "codehilite",
    "toc",
    "sane_lists",
    "nl2br",
]

_ALLOWED_TAGS = sorted(
    bleach.sanitizer.ALLOWED_TAGS
    | {
        "p", "pre", "span", "div", "h1", "h2", "h3", "h4", "h5", "h6",
        "img", "br", "hr", "table", "thead", "tbody", "tr", "th", "td",
        "code", "blockquote", "ul", "ol", "li", "a", "strong", "em",
    }
)
_ALLOWED_ATTRS = {
    "a": ["href", "title", "rel", "target"],
    "img": ["src", "alt", "title"],
    "code": ["class"],
    "span": ["class"],
    "div": ["class"],
}


def render_markdown(source: str) -> str:
    """Render Markdown source to sanitized HTML safe for display."""
    html = md.markdown(source or "", extensions=_MARKDOWN_EXTENSIONS)
    return bleach.clean(html, tags=_ALLOWED_TAGS, attributes=_ALLOWED_ATTRS, strip=True)


def strip_markdown(source: str) -> str:
    """Produce a rough plain-text version of Markdown source.

    Not a full parser -- good enough for excerpts and search snippets.
    """
    text = source or ""
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)  # code blocks
    text = re.sub(r"`([^`]*)`", r"\1", text)  # inline code
    text = re.sub(r"!\[.*?\]\(.*?\)", " ", text)  # images
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # links
    text = re.sub(r"[#>*_~\-`]+", " ", text)  # markdown punctuation
    text = re.sub(r"\s+", " ", text).strip()
    return text


def make_excerpt(source: str, max_chars: int = 220) -> str:
    """Derive a short plain-text excerpt from Markdown source."""
    plain = strip_markdown(source)
    if len(plain) <= max_chars:
        return plain
    truncated = plain[:max_chars].rsplit(" ", 1)[0]
    return f"{truncated}..."


def estimate_reading_time(source: str, words_per_minute: int = 200) -> int:
    """Estimate reading time in minutes, minimum of 1."""
    word_count = len(strip_markdown(source).split())
    minutes = max(1, round(word_count / words_per_minute))
    return minutes
