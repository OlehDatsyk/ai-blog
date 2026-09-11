"""API routes for managing blog posts."""
from __future__ import annotations

import math

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.config import get_settings
from app.database import get_db

router = APIRouter(prefix="/api/posts", tags=["posts"])


@router.get("", response_model=schemas.PaginatedPosts)
def list_posts(
    page: int = Query(default=1, ge=1),
    per_page: int | None = Query(default=None, ge=1, le=50),
    published_only: bool = Query(default=True),
    category: str | None = Query(default=None, description="Filter by category slug"),
    tag: str | None = Query(default=None, description="Filter by tag slug"),
    q: str | None = Query(default=None, description="Full-text search query"),
    db: Session = Depends(get_db),
) -> schemas.PaginatedPosts:
    """List posts with pagination, filtering, and search.

    - `published_only=false` includes drafts (used by the dashboard).
    - `category` and `tag` filter by slug.
    - `q` performs a simple search across title, excerpt, and content.
    """
    settings = get_settings()
    effective_per_page = per_page or settings.posts_per_page

    posts, total = crud.list_posts(
        db,
        page=page,
        per_page=effective_per_page,
        published_only=published_only,
        category_slug=category,
        tag_slug=tag,
        search=q,
    )
    pages = max(1, math.ceil(total / effective_per_page))
    return schemas.PaginatedPosts(
        items=posts, total=total, page=page, pages=pages, per_page=effective_per_page
    )


@router.post("", response_model=schemas.PostRead, status_code=status.HTTP_201_CREATED)
def create_post(payload: schemas.PostCreate, db: Session = Depends(get_db)) -> schemas.PostRead:
    """Create a new post (as a draft unless `is_published` is true)."""
    return crud.create_post(db, payload)


@router.get("/{post_id}", response_model=schemas.PostRead)
def get_post(post_id: int, db: Session = Depends(get_db)) -> schemas.PostRead:
    """Fetch a single post by its numeric ID (includes drafts)."""
    post = crud.get_post(db, post_id)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@router.get("/slug/{slug}", response_model=schemas.PostRead)
def get_post_by_slug(slug: str, db: Session = Depends(get_db)) -> schemas.PostRead:
    """Fetch a single post by its URL slug."""
    post = crud.get_post_by_slug(db, slug)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@router.patch("/{post_id}", response_model=schemas.PostRead)
def update_post(
    post_id: int, payload: schemas.PostUpdate, db: Session = Depends(get_db)
) -> schemas.PostRead:
    """Partially update a post."""
    post = crud.get_post(db, post_id)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return crud.update_post(db, post, payload)


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT, response_model=None)
def delete_post(post_id: int, db: Session = Depends(get_db)) -> None:
    """Permanently delete a post."""
    post = crud.get_post(db, post_id)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    crud.delete_post(db, post)
