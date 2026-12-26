"""AI endpoints through the real OpenAI SDK, HTTP served by a mock transport.

test_ai.py replaces the functions in app/ai/client.py, so these are the
tests that notice when the pinned SDK and the Responses API calls disagree.
"""
from __future__ import annotations

import json

import httpx
import pytest
from fastapi.testclient import TestClient
from openai import OpenAI

from app.ai import client as ai_client


def _response(text: str) -> dict:
    return {
        "id": "resp_1",
        "object": "response",
        "created_at": 0,
        "status": "completed",
        "model": "gpt-4o-mini",
        "output": [
            {
                "type": "message",
                "id": "msg_1",
                "status": "completed",
                "role": "assistant",
                "content": [{"type": "output_text", "text": text, "annotations": []}],
            }
        ],
        "parallel_tool_calls": True,
        "tool_choice": "auto",
        "tools": [],
    }


def _use_sdk(monkeypatch: pytest.MonkeyPatch, text: str) -> list[httpx.Request]:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(200, json=_response(text))

    sdk = OpenAI(
        api_key="sk-test",
        http_client=httpx.Client(transport=httpx.MockTransport(handler)),
        max_retries=0,
    )
    monkeypatch.setattr(ai_client, "_get_client", lambda: sdk)
    return requests


def test_improve_writing_via_responses_api(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    requests = _use_sdk(monkeypatch, "  Much better writing.  ")

    response = client.post(
        "/api/ai/improve-writing", json={"content_markdown": "this is bad writing"}
    )

    assert response.status_code == 200, response.text
    assert "Much better writing." in response.text
    assert requests[0].url.path == "/v1/responses"
    body = json.loads(requests[0].content)
    assert body["instructions"]
    assert "this is bad writing" in body["input"]


def test_generate_titles_parses_json_output(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    _use_sdk(monkeypatch, '```json\n{"titles": ["First", "Second"]}\n```')

    response = client.post(
        "/api/ai/generate-titles", json={"content_markdown": "Some content.", "count": 2}
    )

    assert response.status_code == 200, response.text
    assert response.json() == {"titles": ["First", "Second"]}
