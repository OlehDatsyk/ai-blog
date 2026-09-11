"""API routes for managing tags."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/api/tags", tags=["tags"])


@router.get("", response_model=list[schemas.TagRead])
def list_tags(db: Session = Depends(get_db)) -> list[schemas.TagRead]:
    """Return all tags, alphabetically ordered."""
    return crud.list_tags(db)


@router.post("", response_model=schemas.TagRead, status_code=status.HTTP_201_CREATED)
def create_tag(payload: schemas.TagCreate, db: Session = Depends(get_db)) -> schemas.TagRead:
    """Create a tag (or return the existing one if the name already exists)."""
    return crud.get_or_create_tag(db, payload.name)


@router.get("/{tag_id}", response_model=schemas.TagRead)
def get_tag(tag_id: int, db: Session = Depends(get_db)) -> schemas.TagRead:
    """Fetch a single tag by its numeric ID."""
    tag = crud.get_tag(db, tag_id)
    if tag is None:
        raise HTTPException(status_code=404, detail="Tag not found")
    return tag


@router.delete("/{tag_id}", status_code=status.HTTP_204_NO_CONTENT, response_model=None)
def delete_tag(tag_id: int, db: Session = Depends(get_db)) -> None:
    """Delete a tag and remove it from any posts."""
    tag = crud.get_tag(db, tag_id)
    if tag is None:
        raise HTTPException(status_code=404, detail="Tag not found")
    crud.delete_tag(db, tag)
