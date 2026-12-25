"""
FastAPI application factory and entry point.

Run directly with:
    python -m app.main

Or, more commonly, via the project's `run.py` script or Uvicorn:
    uvicorn app.main:app --reload
"""
from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.config import BASE_DIR, get_settings
from app.database import init_db
from app.routers import ai, categories, pages, posts, tags

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize the database schema on startup."""
    logger.info("Initializing database...")
    init_db()
    logger.info("Database ready.")
    yield
    logger.info("Shutting down.")


def create_app() -> FastAPI:
    """Application factory: builds and configures the FastAPI instance."""
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        description="An AI-powered blogging platform built with FastAPI.",
        version="1.0.0",
        lifespan=lifespan,
    )

    # Static files (CSS, JS, images)
    app.mount(
        "/static",
        StaticFiles(directory=str(BASE_DIR / "app" / "static")),
        name="static",
    )

    # JSON API routers
    app.include_router(posts.router)
    app.include_router(categories.router)
    app.include_router(tags.router)
    app.include_router(ai.router)

    # HTML page router (must be included so its routes are reachable;
    # kept last so API routes are matched first where paths could overlap)
    app.include_router(pages.router)

    templates = Jinja2Templates(directory=str(BASE_DIR / "app" / "templates"))

    @app.exception_handler(404)
    async def not_found_handler(request: Request, exc) -> HTMLResponse:
        if request.url.path.startswith("/api"):
            return JSONResponse(status_code=404, content={"detail": "Not found"})
        return templates.TemplateResponse(
            request,
            "404.html",
            {"request": request, "app_name": settings.app_name},
            status_code=status.HTTP_404_NOT_FOUND,
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        logger.warning("Validation error on %s: %s", request.url.path, exc.errors())
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={"detail": exc.errors()},
        )

    @app.get("/health", tags=["health"])
    def health_check() -> dict:
        """Simple liveness check used by the startup scripts and monitoring."""
        return {"status": "ok", "app": settings.app_name}

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    settings = get_settings()
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )
