"""API routes for managing categories."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/api/categories", tags=["categories"])


@router.get("", response_model=list[schemas.CategoryRead])
def list_categories(db: Session = Depends(get_db)) -> list[schemas.CategoryRead]:
    """Return all categories, alphabetically ordered."""
    return crud.list_categories(db)


@router.post("", response_model=schemas.CategoryRead, status_code=status.HTTP_201_CREATED)
def create_category(
    payload: schemas.CategoryCreate, db: Session = Depends(get_db)
) -> schemas.CategoryRead:
    """Create a new category."""
    return crud.create_category(db, payload)


@router.get("/{category_id}", response_model=schemas.CategoryRead)
def get_category(category_id: int, db: Session = Depends(get_db)) -> schemas.CategoryRead:
    """Fetch a single category by its numeric ID."""
    category = crud.get_category(db, category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


@router.patch("/{category_id}", response_model=schemas.CategoryRead)
def update_category(
    category_id: int, payload: schemas.CategoryUpdate, db: Session = Depends(get_db)
) -> schemas.CategoryRead:
    """Update a category's name and/or description."""
    category = crud.get_category(db, category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return crud.update_category(db, category, payload)


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT, response_model=None)
def delete_category(category_id: int, db: Session = Depends(get_db)) -> None:
    """Delete a category. Posts referencing it will have their category unset."""
    category = crud.get_category(db, category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    crud.delete_category(db, category)
