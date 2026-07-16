"""
AI service layer.

Each function here implements one AI-assisted writing feature by
combining a prompt template (`app/ai/prompts.py`) with the OpenAI
Responses API client (`app/ai/client.py`). Routers call these
functions and never talk to the AI client directly -- this keeps
`app/routers/ai.py` focused on HTTP concerns.
"""
from __future__ import annotations

from app.ai import client, prompts
from app.utils.markdown_utils import make_excerpt


def generate_article(topic: str, tone: str, length: str, keywords: list[str]) -> dict:
    """Generate a full article (title, Markdown content, excerpt) for a topic."""
    title = client.generate_text(
        instructions=prompts.SYSTEM_WRITER,
        input_text=prompts.generate_title_from_topic_prompt(topic),
        temperature=0.8,
    ).strip().strip('"')

    content_markdown = client.generate_text(
        instructions=prompts.SYSTEM_WRITER,
        input_text=prompts.generate_article_prompt(topic, tone, length, keywords),
        temperature=0.8,
    ).strip()

    excerpt = make_excerpt(content_markdown)

    return {
        "title": title,
        "content_markdown": content_markdown,
        "excerpt": excerpt,
    }


def improve_writing(content_markdown: str, instructions: str | None) -> dict:
    """Improve clarity, flow, and engagement of existing Markdown content."""
    improved = client.generate_text(
        instructions=prompts.SYSTEM_WRITER,
        input_text=prompts.improve_writing_prompt(content_markdown, instructions),
        temperature=0.6,
    ).strip()
    return {"content_markdown": improved}


def correct_grammar(content_markdown: str) -> dict:
    """Correct spelling, grammar, and punctuation in Markdown content."""
    data = client.generate_json(
        instructions=prompts.SYSTEM_JSON,
        input_text=prompts.grammar_correction_prompt(content_markdown),
        temperature=0.2,
    )
    return {
        "content_markdown": data.get("content_markdown", content_markdown),
        "corrections_summary": data.get("corrections_summary", "No summary provided."),
    }


def optimize_seo(title: str, content_markdown: str) -> dict:
    """Generate SEO title, description, and suggested keywords."""
    data = client.generate_json(
        instructions=prompts.SYSTEM_JSON,
        input_text=prompts.seo_optimize_prompt(title, content_markdown),
        temperature=0.4,
    )
    return {
        "seo_title": data.get("seo_title", title)[:60],
        "seo_description": data.get("seo_description", "")[:300],
        "suggested_keywords": data.get("suggested_keywords", []),
    }


def generate_titles(content_markdown: str, count: int) -> dict:
    """Generate several candidate titles for the given Markdown content."""
    data = client.generate_json(
        instructions=prompts.SYSTEM_JSON,
        input_text=prompts.generate_titles_prompt(content_markdown, count),
        temperature=0.9,
    )
    titles = data.get("titles", [])
    return {"titles": titles[:count]}


def generate_summary(content_markdown: str, max_words: int) -> dict:
    """Generate a short summary/excerpt for the given Markdown content."""
    data = client.generate_json(
        instructions=prompts.SYSTEM_JSON,
        input_text=prompts.generate_summary_prompt(content_markdown, max_words),
        temperature=0.5,
    )
    return {"summary": data.get("summary", "")}


def generate_tags(content_markdown: str, max_tags: int) -> dict:
    """Generate suggested tags for the given Markdown content."""
    data = client.generate_json(
        instructions=prompts.SYSTEM_JSON,
        input_text=prompts.generate_tags_prompt(content_markdown, max_tags),
        temperature=0.5,
    )
    tags = [t.strip().lower() for t in data.get("tags", []) if t.strip()]
    return {"tags": tags[:max_tags]}
