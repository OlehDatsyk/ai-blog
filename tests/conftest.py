"""
Shared pytest fixtures.

Each test gets a fresh, isolated SQLite database file and a FastAPI
TestClient wired to it, so tests never touch the real data/blog.db
used during development.

The app is imported once. Re-importing (reloading) app.database per
test would create a new `Base` and `get_db` that the already-imported
models and routers never see, so later tests would run against a
database without tables and without the dependency override.
"""
from __future__ import annotations

import os
import tempfile
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# The app's own engine is only used by the startup lifespan (create_all).
# Point it at a throwaway file *before* importing the app.
_fd, _STARTUP_DB = tempfile.mkstemp(suffix=".db")
os.close(_fd)
os.environ["DATABASE_URL"] = f"sqlite:///{_STARTUP_DB}"
os.environ["OPENAI_API_KEY"] = ""  # AI tests mock the client explicitly

from app import database, models  # noqa: E402,F401  (models registers the tables)
from app.main import app  # noqa: E402


@pytest.fixture()
def client() -> Generator[TestClient, None, None]:
    fd, path = tempfile.mkstemp(suffix=".db")
    os.close(fd)
    engine = create_engine(f"sqlite:///{path}", connect_args={"check_same_thread": False})
    database.Base.metadata.create_all(bind=engine)
    testing_session = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    def override_get_db():
        db = testing_session()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[database.get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    # Close pooled connections first: Windows refuses to delete an open file.
    engine.dispose()
    os.remove(path)


def pytest_sessionfinish(session, exitstatus):
    database.engine.dispose()
    if os.path.exists(_STARTUP_DB):
        os.remove(_STARTUP_DB)
