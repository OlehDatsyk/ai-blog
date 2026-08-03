"""Tests for the tags API (app/routers/tags.py)."""
from __future__ import annotations

from fastapi.testclient import TestClient


def test_create_tag(client: TestClient) -> None:
    response = client.post("/api/tags", json={"name": "Python"})
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "python"  # normalized to lowercase
    assert body["slug"] == "python"


def test_create_tag_is_idempotent(client: TestClient) -> None:
    first = client.post("/api/tags", json={"name": "Python"}).json()
    second = client.post("/api/tags", json={"name": "python"}).json()
    assert first["id"] == second["id"]


def test_list_tags(client: TestClient) -> None:
    client.post("/api/tags", json={"name": "zebra"})
    client.post("/api/tags", json={"name": "alpha"})

    response = client.get("/api/tags")
    names = [t["name"] for t in response.json()]
    assert names == ["alpha", "zebra"]


def test_delete_tag(client: TestClient) -> None:
    created = client.post("/api/tags", json={"name": "temporary"}).json()
    response = client.delete(f"/api/tags/{created['id']}")
    assert response.status_code == 204

    get_response = client.get(f"/api/tags/{created['id']}")
    assert get_response.status_code == 404


def test_tags_attached_to_post_are_created_automatically(client: TestClient) -> None:
    client.post(
        "/api/posts",
        json={
            "title": "Post With New Tags",
            "content_markdown": "Content",
            "tag_names": ["brand-new-tag"],
            "is_published": True,
        },
    )
    response = client.get("/api/tags")
    names = [t["name"] for t in response.json()]
    assert "brand-new-tag" in names
