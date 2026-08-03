"""
Prompt templates for every AI-assisted writing feature.

Centralizing prompts here makes them easy to tune independently of
the request-handling logic in `app/routers/ai.py`, and easy to hand
to Claude Code with a request like:

    "Refactor the SEO optimization prompt in app/ai/prompts.py to also
    consider readability."
"""
from __future__ import annotations

SYSTEM_WRITER = (
    "You are an expert blog writer and editor. You write clear, engaging, "
    "well-structured Markdown content. You never wrap your output in Markdown "
    "code fences. You follow the user's instructions precisely and return "
    "only what is asked for."
)

SYSTEM_JSON = (
    "You are a precise assistant that responds with ONLY valid JSON matching "
    "the schema described by the user. Do not include any prose, explanation, "
    "or Markdown code fences before or after the JSON object."
)


def generate_article_prompt(topic: str, tone: str, length: str, keywords: list[str]) -> str:
    length_guidance = {
        "short": "around 300-450 words",
        "medium": "around 600-900 words",
        "long": "around 1200-1600 words",
    }.get(length, "around 600-900 words")

    keyword_line = (
        f"Naturally incorporate these keywords where relevant: {', '.join(keywords)}.\n"
        if keywords
        else ""
    )

    return (
        f"Write a complete, original blog article about: {topic}\n\n"
        f"Tone: {tone}\n"
        f"Target length: {length_guidance}.\n"
        f"{keyword_line}"
        "Structure the article in Markdown with a compelling opening paragraph, "
        "clear H2/H3 subheadings, short paragraphs, and a concise conclusion. "
        "Do not include a top-level H1 title (the title is generated separately). "
        "Return only the Markdown body content."
    )


def generate_title_from_topic_prompt(topic: str) -> str:
    return (
        f"Write a single, compelling, SEO-friendly blog post title for an article "
        f"about: {topic}\n"
        "Return only the title text, with no quotation marks, no punctuation at "
        "the end, and nothing else."
    )


def improve_writing_prompt(content_markdown: str, instructions: str | None) -> str:
    extra = f"\nAdditional instructions: {instructions}\n" if instructions else ""
    return (
        "Improve the clarity, flow, and engagement of the following Markdown blog "
        "content, while preserving its original meaning, structure, and any "
        "headings, lists, or code blocks. Do not add new factual claims.\n"
        f"{extra}\n"
        "--- CONTENT START ---\n"
        f"{content_markdown}\n"
        "--- CONTENT END ---\n\n"
        "Return only the improved Markdown content."
    )


def grammar_correction_prompt(content_markdown: str) -> str:
    return (
        "Correct any spelling, grammar, and punctuation errors in the following "
        "Markdown blog content. Preserve the original meaning, tone, and "
        "Markdown structure exactly. Then respond with ONLY valid JSON matching "
        "this schema:\n"
        '{"content_markdown": "<the corrected markdown>", '
        '"corrections_summary": "<one short sentence describing what was fixed>"}\n\n'
        "--- CONTENT START ---\n"
        f"{content_markdown}\n"
        "--- CONTENT END ---"
    )


def seo_optimize_prompt(title: str, content_markdown: str) -> str:
    return (
        "Analyze the following blog post title and Markdown content, then "
        "generate SEO metadata. Respond with ONLY valid JSON matching this "
        "schema:\n"
        '{"seo_title": "<max 60 characters>", '
        '"seo_description": "<max 155 characters, compelling meta description>", '
        '"suggested_keywords": ["keyword1", "keyword2", "..."]}\n\n'
        f"TITLE: {title}\n\n"
        "--- CONTENT START ---\n"
        f"{content_markdown}\n"
        "--- CONTENT END ---"
    )


def generate_titles_prompt(content_markdown: str, count: int) -> str:
    return (
        f"Read the following Markdown blog content and generate {count} distinct, "
        "compelling, SEO-friendly title options. Respond with ONLY valid JSON "
        'matching this schema: {"titles": ["title 1", "title 2", "..."]}\n\n'
        "--- CONTENT START ---\n"
        f"{content_markdown}\n"
        "--- CONTENT END ---"
    )


def generate_summary_prompt(content_markdown: str, max_words: int) -> str:
    return (
        f"Summarize the following Markdown blog content in no more than "
        f"{max_words} words, as a single engaging paragraph suitable for a post "
        "excerpt. Respond with ONLY valid JSON matching this schema: "
        '{"summary": "<the summary text>"}\n\n'
        "--- CONTENT START ---\n"
        f"{content_markdown}\n"
        "--- CONTENT END ---"
    )


def generate_tags_prompt(content_markdown: str, max_tags: int) -> str:
    return (
        f"Read the following Markdown blog content and suggest up to {max_tags} "
        "short, lowercase, relevant tags (one to two words each, no hashtags). "
        'Respond with ONLY valid JSON matching this schema: {"tags": ["tag1", '
        '"tag2", "..."]}\n\n'
        "--- CONTENT START ---\n"
        f"{content_markdown}\n"
        "--- CONTENT END ---"
    )
