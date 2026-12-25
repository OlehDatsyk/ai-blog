"""
Tests for the AI-assisted writing endpoints (app/routers/ai.py).

These tests never call the real OpenAI API: they monkeypatch the
functions in `app/ai/client.py` that the service layer depends on, so
the test suite runs fully offline and deterministically.
"""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.ai import client as ai_client
from app.ai import prompts
from app.ai.client import AIConfigurationError


def test_generate_article_success(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    title_prompt = prompts.generate_title_from_topic_prompt("Python best practices")

    def fake_generate_text(*, instructions, input_text, temperature=0.7):
        # Match the title prompt exactly: the article prompt also mentions
        # "title" ("the title is generated separately").
        if input_text == title_prompt:
            return "10 Tips for Better Python Code"
        return "## Introduction\n\nThis is a generated article body."

    monkeypatch.setattr(ai_client, "generate_text", fake_generate_text)

    response = client.post(
        "/api/ai/generate-article",
        json={"topic": "Python best practices", "tone": "informative", "length": "short", "keywords": []},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["title"] == "10 Tips for Better Python Code"
    assert "generated article body" in body["content_markdown"]
    assert body["excerpt"]


def test_generate_article_without_api_key_returns_503(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    def fake_generate_text(*, instructions, input_text, temperature=0.7):
        raise AIConfigurationError("OPENAI_API_KEY is not configured.")

    monkeypatch.setattr(ai_client, "generate_text", fake_generate_text)

    response = client.post(
        "/api/ai/generate-article",
        json={"topic": "Anything", "tone": "informative", "length": "short", "keywords": []},
    )
    assert response.status_code == 503


def test_improve_writing(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        ai_client, "generate_text", lambda **kwargs: "This is much better writing."
    )
    response = client.post(
        "/api/ai/improve-writing",
        json={"content_markdown": "this is bad writing"},
    )
    assert response.status_code == 200
    assert response.json()["content_markdown"] == "This is much better writing."


def test_grammar_correction(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        ai_client,
        "generate_json",
        lambda **kwargs: {
            "content_markdown": "Corrected text.",
            "corrections_summary": "Fixed 2 typos.",
        },
    )
    response = client.post(
        "/api/ai/grammar-correction",
        json={"content_markdown": "Text wit typos."},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["content_markdown"] == "Corrected text."
    assert body["corrections_summary"] == "Fixed 2 typos."


def test_seo_optimize(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        ai_client,
        "generate_json",
        lambda **kwargs: {
            "seo_title": "Great SEO Title",
            "seo_description": "A compelling description.",
            "suggested_keywords": ["python", "fastapi"],
        },
    )
    response = client.post(
        "/api/ai/seo-optimize",
        json={"title": "My Post", "content_markdown": "Some content."},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["seo_title"] == "Great SEO Title"
    assert body["suggested_keywords"] == ["python", "fastapi"]


def test_generate_titles(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        ai_client,
        "generate_json",
        lambda **kwargs: {"titles": ["Title One", "Title Two", "Title Three"]},
    )
    response = client.post(
        "/api/ai/generate-titles",
        json={"content_markdown": "Some content.", "count": 3},
    )
    assert response.status_code == 200
    assert len(response.json()["titles"]) == 3


def test_generate_summary(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        ai_client, "generate_json", lambda **kwargs: {"summary": "A short summary."}
    )
    response = client.post(
        "/api/ai/generate-summary",
        json={"content_markdown": "Some long content.", "max_words": 20},
    )
    assert response.status_code == 200
    assert response.json()["summary"] == "A short summary."


def test_generate_tags(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        ai_client,
        "generate_json",
        lambda **kwargs: {"tags": ["Python", "WEB-DEV", "  api  "]},
    )
    response = client.post(
        "/api/ai/generate-tags",
        json={"content_markdown": "Some content.", "max_tags": 5},
    )
    assert response.status_code == 200
    assert response.json()["tags"] == ["python", "web-dev", "api"]


def test_ai_upstream_failure_returns_502(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    from app.ai.client import AIRequestError

    def fake_generate_text(*, instructions, input_text, temperature=0.7):
        raise AIRequestError("The OpenAI API returned an error.")

    monkeypatch.setattr(ai_client, "generate_text", fake_generate_text)

    response = client.post(
        "/api/ai/improve-writing", json={"content_markdown": "Some content."}
    )
    assert response.status_code == 502
