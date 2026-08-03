"""Tests for the categories API (app/routers/categories.py)."""
from __future__ import annotations

from fastapi.testclient import TestClient


def test_create_category(client: TestClient) -> None:
    response = client.post("/api/categories", json={"name": "Technology", "description": "Tech posts"})
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "Technology"
    assert body["slug"] == "technology"
    assert body["description"] == "Tech posts"


def test_list_categories(client: TestClient) -> None:
    client.post("/api/categories", json={"name": "Zebra"})
    client.post("/api/categories", json={"name": "Alpha"})

    response = client.get("/api/categories")
    names = [c["name"] for c in response.json()]
    assert names == ["Alpha", "Zebra"]  # alphabetically ordered


def test_update_category(client: TestClient) -> None:
    created = client.post("/api/categories", json={"name": "Old Name"}).json()
    response = client.patch(f"/api/categories/{created['id']}", json={"name": "New Name"})
    assert response.status_code == 200
    body = response.json()
    assert body["name"] == "New Name"
    assert body["slug"] == "new-name"


def test_delete_category(client: TestClient) -> None:
    created = client.post("/api/categories", json={"name": "Temporary"}).json()
    response = client.delete(f"/api/categories/{created['id']}")
    assert response.status_code == 204

    get_response = client.get(f"/api/categories/{created['id']}")
    assert get_response.status_code == 404


def test_get_missing_category_returns_404(client: TestClient) -> None:
    response = client.get("/api/categories/9999")
    assert response.status_code == 404
