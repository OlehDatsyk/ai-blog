"""Tests for the posts API (app/routers/posts.py)."""
from __future__ import annotations

from fastapi.testclient import TestClient


def _create_post(client: TestClient, **overrides) -> dict:
    payload = {
        "title": "My First Post",
        "content_markdown": "# Hello\n\nThis is my **first** post.",
        "tag_names": ["python", "fastapi"],
        "is_published": True,
    }
    payload.update(overrides)
    response = client.post("/api/posts", json=payload)
    assert response.status_code == 201, response.text
    return response.json()


def test_create_post(client: TestClient) -> None:
    post = _create_post(client)
    assert post["title"] == "My First Post"
    assert post["slug"] == "my-first-post"
    assert post["is_published"] is True
    assert {t["name"] for t in post["tags"]} == {"python", "fastapi"}
    assert post["excerpt"]  # auto-generated from content


def test_create_post_generates_unique_slugs(client: TestClient) -> None:
    first = _create_post(client, title="Hello World")
    second = _create_post(client, title="Hello World")
    assert first["slug"] == "hello-world"
    assert second["slug"] == "hello-world-2"


def test_get_post_by_id(client: TestClient) -> None:
    created = _create_post(client)
    response = client.get(f"/api/posts/{created['id']}")
    assert response.status_code == 200
    assert response.json()["title"] == created["title"]


def test_get_post_by_slug(client: TestClient) -> None:
    created = _create_post(client)
    response = client.get(f"/api/posts/slug/{created['slug']}")
    assert response.status_code == 200
    assert response.json()["id"] == created["id"]


def test_get_missing_post_returns_404(client: TestClient) -> None:
    response = client.get("/api/posts/9999")
    assert response.status_code == 404


def test_update_post(client: TestClient) -> None:
    created = _create_post(client)
    response = client.patch(
        f"/api/posts/{created['id']}",
        json={"title": "Updated Title", "is_published": False},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["title"] == "Updated Title"
    assert body["is_published"] is False
    assert body["published_at"] is None


def test_delete_post(client: TestClient) -> None:
    created = _create_post(client)
    delete_response = client.delete(f"/api/posts/{created['id']}")
    assert delete_response.status_code == 204

    get_response = client.get(f"/api/posts/{created['id']}")
    assert get_response.status_code == 404


def test_list_posts_pagination(client: TestClient) -> None:
    for i in range(5):
        _create_post(client, title=f"Post Number {i}")

    response = client.get("/api/posts", params={"page": 1, "per_page": 2})
    assert response.status_code == 200
    body = response.json()
    assert len(body["items"]) == 2
    assert body["total"] == 5
    assert body["pages"] == 3


def test_list_posts_excludes_drafts_by_default(client: TestClient) -> None:
    _create_post(client, title="Published Post", is_published=True)
    _create_post(client, title="Draft Post", is_published=False)

    response = client.get("/api/posts")
    assert response.status_code == 200
    titles = [item["title"] for item in response.json()["items"]]
    assert "Published Post" in titles
    assert "Draft Post" not in titles


def test_list_posts_search(client: TestClient) -> None:
    _create_post(client, title="Learning FastAPI", content_markdown="FastAPI is great.")
    _create_post(client, title="Cooking Pasta", content_markdown="Boil water first.")

    response = client.get("/api/posts", params={"q": "FastAPI"})
    body = response.json()
    assert body["total"] == 1
    assert body["items"][0]["title"] == "Learning FastAPI"


def test_post_with_category(client: TestClient) -> None:
    category_response = client.post("/api/categories", json={"name": "Technology"})
    category = category_response.json()

    post = _create_post(client, category_id=category["id"])
    assert post["category"]["name"] == "Technology"
