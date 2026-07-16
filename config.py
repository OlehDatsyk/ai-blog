"""
Application configuration.

Settings are loaded from environment variables (and a local .env file
when present) using pydantic-settings. Keeping configuration in one
place makes the app easy to reason about and easy to extend with
Claude Code.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)


class Settings(BaseSettings):
    """Central application settings.

    Every field can be overridden via an environment variable of the
    same name (case-insensitive), or via a `.env` file in the project
    root. See `.env.example` for a documented template.
    """

    # --- General ---------------------------------------------------
    app_name: str = "AI Blog"
    app_env: str = "development"
    debug: bool = True
    host: str = "127.0.0.1"
    port: int = 8000

    # --- Database ----------------------------------------------------
    database_url: str = f"sqlite:///{DATA_DIR / 'blog.db'}"

    # --- OpenAI ------------------------------------------------------
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"

    # --- Security ------------------------------------------------------
    secret_key: str = "change-this-secret-key-in-production"

    # --- Pagination ----------------------------------------------------
    posts_per_page: int = 9

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance.

    Using `lru_cache` means the .env file / environment is only parsed
    once per process, which is both faster and more predictable.
    """
    return Settings()
