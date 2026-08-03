"""Tests for search functionality (via the posts API and /search page)."""
from __future__ import annotations

from fastapi.testclient import TestClient


def _create_post(client: TestClient, **overrides) -> dict:
    payload = {
        "title": "Default Title",
        "content_markdown": "Default content.",
        "is_published": True,
    }
    payload.update(overrides)
    response = client.post("/api/posts", json=payload)
    assert response.status_code == 201, response.text
    return response.json()


def test_search_matches_title(client: TestClient) -> None:
    _create_post(client, title="Understanding Async Python")
    _create_post(client, title="A Guide to Baking Bread")

    response = client.get("/api/posts", params={"q": "Async"})
    body = response.json()
    assert body["total"] == 1
    assert body["items"][0]["title"] == "Understanding Async Python"


def test_search_matches_content(client: TestClient) -> None:
    _create_post(client, title="Post A", content_markdown="This mentions dolphins.")
    _create_post(client, title="Post B", content_markdown="This mentions elephants.")

    response = client.get("/api/posts", params={"q": "dolphins"})
    body = response.json()
    assert body["total"] == 1
    assert body["items"][0]["title"] == "Post A"


def test_search_is_case_insensitive(client: TestClient) -> None:
    _create_post(client, title="CamelCase Title")
    response = client.get("/api/posts", params={"q": "camelcase"})
    assert response.json()["total"] == 1


def test_search_only_returns_published_posts_by_default(client: TestClient) -> None:
    _create_post(client, title="Draft About Rockets", is_published=False)
    response = client.get("/api/posts", params={"q": "Rockets"})
    assert response.json()["total"] == 0

    response_with_drafts = client.get(
        "/api/posts", params={"q": "Rockets", "published_only": "false"}
    )
    assert response_with_drafts.json()["total"] == 1


def test_search_no_results(client: TestClient) -> None:
    _create_post(client, title="Something Unrelated")
    response = client.get("/api/posts", params={"q": "nonexistentterm12345"})
    assert response.json()["total"] == 0
    assert response.json()["items"] == []


def test_search_page_renders(client: TestClient) -> None:
    response = client.get("/search", params={"q": "test"})
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


def test_filter_by_category_slug(client: TestClient) -> None:
    category = client.post("/api/categories", json={"name": "Science"}).json()
    _create_post(client, title="Space Post", category_id=category["id"])
    _create_post(client, title="Uncategorized Post")

    response = client.get("/api/posts", params={"category": "science"})
    body = response.json()
    assert body["total"] == 1
    assert body["items"][0]["title"] == "Space Post"


def test_filter_by_tag_slug(client: TestClient) -> None:
    _create_post(client, title="Tagged Post", tag_names=["astronomy"])
    _create_post(client, title="Untagged Post")

    response = client.get("/api/posts", params={"tag": "astronomy"})
    body = response.json()
    assert body["total"] == 1
    assert body["items"][0]["title"] == "Tagged Post"
