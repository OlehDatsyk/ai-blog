"""
Server-rendered HTML page routes.

These routes render Jinja2 templates for humans browsing the site
(dashboard, editor, public post pages, search). All data mutation
still happens through the JSON API in `app/routers/posts.py`,
`categories.py`, `tags.py`, and `ai.py` -- the pages themselves are
thin shells that load static assets and call that API from
JavaScript (see `app/static/js/`).
"""
from __future__ import annotations

import math

from fastapi import APIRouter, Depends, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app import crud
from app.config import BASE_DIR, get_settings
from app.database import get_db
from app.utils.markdown_utils import estimate_reading_time, render_markdown

router = APIRouter(tags=["pages"])
templates = Jinja2Templates(directory=str(BASE_DIR / "app" / "templates"))
templates.env.filters["render_markdown"] = render_markdown
templates.env.filters["reading_time"] = estimate_reading_time


def _base_context(request: Request) -> dict:
    settings = get_settings()
    return {"request": request, "app_name": settings.app_name}


@router.get("/", response_class=HTMLResponse)
def home(
    request: Request,
    page: int = Query(default=1, ge=1),
    category: str | None = Query(default=None),
    tag: str | None = Query(default=None),
    db: Session = Depends(get_db),
) -> HTMLResponse:
    """Public homepage: a paginated list of published posts."""
    settings = get_settings()
    posts, total = crud.list_posts(
        db,
        page=page,
        per_page=settings.posts_per_page,
        published_only=True,
        category_slug=category,
        tag_slug=tag,
    )
    pages = max(1, math.ceil(total / settings.posts_per_page))
    categories = crud.list_categories(db)
    tags = crud.list_tags(db)
    context = {
        **_base_context(request),
        "posts": posts,
        "page": page,
        "pages": pages,
        "total": total,
        "categories": categories,
        "tags": tags,
        "active_category": category,
        "active_tag": tag,
    }
    return templates.TemplateResponse(request, "posts_list.html", context)


@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request) -> HTMLResponse:
    """Author dashboard: manage all posts (published and drafts)."""
    return templates.TemplateResponse(request, "dashboard.html", _base_context(request))


@router.get("/editor", response_class=HTMLResponse)
def editor_new(request: Request) -> HTMLResponse:
    """Post editor for creating a brand new post."""
    context = {**_base_context(request), "post_id": None}
    return templates.TemplateResponse(request, "editor.html", context)


@router.get("/editor/{post_id}", response_class=HTMLResponse)
def editor_edit(request: Request, post_id: int) -> HTMLResponse:
    """Post editor for editing an existing post."""
    context = {**_base_context(request), "post_id": post_id}
    return templates.TemplateResponse(request, "editor.html", context)


@router.get("/search", response_class=HTMLResponse)
def search_page(request: Request, q: str | None = Query(default=None)) -> HTMLResponse:
    """Search results page. Actual searching happens client-side via the API."""
    context = {**_base_context(request), "query": q or ""}
    return templates.TemplateResponse(request, "search.html", context)


@router.get("/post/{slug}", response_class=HTMLResponse)
def view_post(request: Request, slug: str, db: Session = Depends(get_db)) -> HTMLResponse:
    """Public single-post page, rendered from Markdown to HTML."""
    post = crud.get_post_by_slug(db, slug)
    if post is None or not post.is_published:
        context = {**_base_context(request)}
        return templates.TemplateResponse(request, "404.html", context, status_code=404)

    previous_post, next_post = crud.get_adjacent_posts(db, post)
    context = {
        **_base_context(request),
        "post": post,
        "previous_post": previous_post,
        "next_post": next_post,
    }
    return templates.TemplateResponse(request, "post.html", context)
