"""
Database engine and session management for the AI Blog application.

Uses SQLAlchemy 2.0 style with a SQLite backend. SQLite is file-based,
requires no separate server, and is perfectly suited for a
single-writer blogging application.
"""
from __future__ import annotations

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import get_settings

settings = get_settings()

# `check_same_thread` is required for SQLite when the same connection
# might be accessed from different threads (which FastAPI's threadpool
# can do for sync endpoints).
connect_args = (
    {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}
)

engine = create_engine(
    settings.database_url,
    connect_args=connect_args,
    echo=False,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """Base class for all ORM models."""


def get_db() -> Generator[Session, None, None]:
    """FastAPI dependency that yields a database session per request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """Create all database tables.

    Imports models locally to avoid circular imports and to guarantee
    all models are registered on `Base.metadata` before creation.
    """
    from app import models  # noqa: F401

    Base.metadata.create_all(bind=engine)
