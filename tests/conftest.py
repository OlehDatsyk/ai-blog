"""
Shared pytest fixtures.

Each test gets a fresh, isolated SQLite database file and a FastAPI
TestClient wired to it, so tests never touch the real data/blog.db
used during development. We set DATABASE_URL *before* importing the
app so both the app's own engine (used by the startup lifespan) and
our dependency override point at the same temporary file.
"""
from __future__ import annotations

import importlib
import os
import tempfile
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient


@pytest.fixture()
def client(monkeypatch: pytest.MonkeyPatch) -> Generator[TestClient, None, None]:
    fd, path = tempfile.mkstemp(suffix=".db")
    os.close(fd)
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{path}")
    monkeypatch.setenv("OPENAI_API_KEY", "")  # AI tests mock this out explicitly

    from app.config import get_settings

    get_settings.cache_clear()

    import app.database as database_module

    importlib.reload(database_module)

    from app.database import Base, get_db

    Base.metadata.create_all(bind=database_module.engine)

    import app.main as main_module

    importlib.reload(main_module)

    def override_get_db():
        db = database_module.SessionLocal()
        try:
            yield db
        finally:
            db.close()

    main_module.app.dependency_overrides[get_db] = override_get_db

    with TestClient(main_module.app) as test_client:
        yield test_client

    main_module.app.dependency_overrides.clear()
    os.remove(path)
    get_settings.cache_clear()
