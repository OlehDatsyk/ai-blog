"""
Convenience entry point for running the AI Blog application.

Usage:
    python run.py

This is what the Windows and macOS startup scripts call after setting
up the virtual environment and installing dependencies. It is
equivalent to running:

    uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
"""
from __future__ import annotations

import uvicorn

from app.config import get_settings


def main() -> None:
    settings = get_settings()
    print(f"Starting {settings.app_name} at http://{settings.host}:{settings.port}")
    print("Press CTRL+C to stop the server.\n")
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )


if __name__ == "__main__":
    main()
