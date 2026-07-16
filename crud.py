"""
Database access layer (CRUD operations).

Routers call these functions instead of touching SQLAlchemy sessions
directly. This keeps query logic in one place, makes it testable in
isolation, and gives Claude Code a clear, well-documented surface to
extend when adding new features.
"""
from __future__ import annotations

import datetime as dt

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, selectinload

from app import models, schemas
from app.utils.markdown_utils import make_excerpt
from app.utils.seo import default_seo_description, default_seo_title
from app.utils.slugify import slugify, unique_slug

# ---------------------------------------------------------------------------
# Categories
# ---------------------------------------------------------------------------
def list_categories(db: Session) -> list[models.Category]:
    stmt = select(models.Category).order_by(models.Category.name)
    return list(db.scalars(stmt).all())


def get_category(db: Session, category_id: int) -> models.Category | None:
    return db.get(models.Category, category_id)


def get_category_by_slug(db: Session, slug: str) -> models.Category | None:
    stmt = select(models.Category).where(models.Category.slug == slug)
    return db.scalars(stmt).first()


def create_category(db: Session, data: schemas.CategoryCreate) -> models.Category:
    existing_slugs = {c.slug for c in list_categories(db)}
    slug = unique_slug(slugify(data.name), existing_slugs)
    category = models.Category(name=data.name, slug=slug, description=data.description)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def update_category(
    db: Session, category: models.Category, data: schemas.CategoryUpdate
) -> models.Category:
    if data.name is not None and data.name != category.name:
        existing_slugs = {c.slug for c in list_categories(db) if c.id != category.id}
        category.name = data.name
        category.slug = unique_slug(slugify(data.name), existing_slugs)
    if data.description is not None:
        category.description = data.description
    db.commit()
    db.refresh(category)
    return category


def delete_category(db: Session, category: models.Category) -> None:
    db.delete(category)
    db.commit()


# ---------------------------------------------------------------------------
# Tags
# ---------------------------------------------------------------------------
def list_tags(db: Session) -> list[models.Tag]:
    stmt = select(models.Tag).order_by(models.Tag.name)
    return list(db.scalars(stmt).all())


def get_tag(db: Session, tag_id: int) -> models.Tag | None:
    return db.get(models.Tag, tag_id)


def get_tag_by_slug(db: Session, slug: str) -> models.Tag | None:
    stmt = select(models.Tag).where(models.Tag.slug == slug)
    return db.scalars(stmt).first()


def get_or_create_tag(db: Session, name: str) -> models.Tag:
    clean_name = name.strip().lower()
    stmt = select(models.Tag).where(models.Tag.name == clean_name)
    tag = db.scalars(stmt).first()
    if tag:
        return tag
    existing_slugs = {t.slug for t in list_tags(db)}
    slug = unique_slug(slugify(clean_name), existing_slugs)
    tag = models.Tag(name=clean_name, slug=slug)
    db.add(tag)
    db.commit()
    db.refresh(tag)
    return tag


def resolve_tags(db: Session, tag_names: list[str]) -> list[models.Tag]:
    seen: dict[str, models.Tag] = {}
    for name in tag_names:
        if not name.strip():
            continue
        tag = get_or_create_tag(db, name)
        seen[tag.name] = tag
    return list(seen.values())


def delete_tag(db: Session, tag: models.Tag) -> None:
    db.delete(tag)
    db.commit()


# ---------------------------------------------------------------------------
# Posts
# ---------------------------------------------------------------------------
def _post_query():
    return select(models.Post).options(
        selectinload(models.Post.category), selectinload(models.Post.tags)
    )


def get_post(db: Session, post_id: int) -> models.Post | None:
    stmt = _post_query().where(models.Post.id == post_id)
    return db.scalars(stmt).first()


def get_post_by_slug(db: Session, slug: str) -> models.Post | None:
    stmt = _post_query().where(models.Post.slug == slug)
    return db.scalars(stmt).first()


def list_posts(
    db: Session,
    *,
    page: int = 1,
    per_page: int = 9,
    published_only: bool = True,
    category_slug: str | None = None,
    tag_slug: str | None = None,
    search: str | None = None,
) -> tuple[list[models.Post], int]:
    """Return a page of posts and the total matching count."""
    stmt = _post_query()

    if published_only:
        stmt = stmt.where(models.Post.is_published.is_(True))

    if category_slug:
        stmt = stmt.join(models.Category).where(models.Category.slug == category_slug)

    if tag_slug:
        stmt = stmt.join(models.Post.tags).where(models.Tag.slug == tag_slug)

    if search:
        like = f"%{search.strip()}%"
        stmt = stmt.where(
            or_(
                models.Post.title.ilike(like),
                models.Post.content_markdown.ilike(like),
                models.Post.excerpt.ilike(like),
            )
        )

    count_stmt = select(func.count()).select_from(stmt.subquery())
    total = db.scalar(count_stmt) or 0

    stmt = (
        stmt.order_by(models.Post.created_at.desc())
        .offset((page - 1) * per_page)
        .limit(per_page)
    )
    posts = list(db.scalars(stmt).unique().all())
    return posts, total


def create_post(db: Session, data: schemas.PostCreate) -> models.Post:
    existing_slugs = {p.slug for p in db.scalars(select(models.Post)).all()}
    slug = unique_slug(slugify(data.title), existing_slugs)

    excerpt = data.excerpt or make_excerpt(data.content_markdown)
    seo_title = data.seo_title or default_seo_title(data.title)
    seo_description = data.seo_description or default_seo_description(data.content_markdown)

    post = models.Post(
        title=data.title,
        slug=slug,
        content_markdown=data.content_markdown,
        excerpt=excerpt,
        seo_title=seo_title,
        seo_description=seo_description,
        cover_image_url=data.cover_image_url,
        category_id=data.category_id,
        is_published=data.is_published,
        published_at=dt.datetime.utcnow() if data.is_published else None,
    )
    post.tags = resolve_tags(db, data.tag_names)

    db.add(post)
    db.commit()
    db.refresh(post)
    return post


def update_post(db: Session, post: models.Post, data: schemas.PostUpdate) -> models.Post:
    if data.title is not None and data.title != post.title:
        existing_slugs = {
            p.slug for p in db.scalars(select(models.Post)).all() if p.id != post.id
        }
        post.title = data.title
        post.slug = unique_slug(slugify(data.title), existing_slugs)

    if data.content_markdown is not None:
        post.content_markdown = data.content_markdown
        if data.excerpt is None:
            post.excerpt = make_excerpt(data.content_markdown)

    if data.excerpt is not None:
        post.excerpt = data.excerpt
    if data.seo_title is not None:
        post.seo_title = data.seo_title
    if data.seo_description is not None:
        post.seo_description = data.seo_description
    if data.cover_image_url is not None:
        post.cover_image_url = data.cover_image_url
    if data.category_id is not None:
        post.category_id = data.category_id
    if data.tag_names is not None:
        post.tags = resolve_tags(db, data.tag_names)

    if data.is_published is not None and data.is_published != post.is_published:
        post.is_published = data.is_published
        post.published_at = dt.datetime.utcnow() if data.is_published else None

    db.commit()
    db.refresh(post)
    return post


def delete_post(db: Session, post: models.Post) -> None:
    db.delete(post)
    db.commit()


def get_adjacent_posts(
    db: Session, post: models.Post
) -> tuple[models.Post | None, models.Post | None]:
    """Return the (previous, next) published posts relative to `post`."""
    prev_stmt = (
        _post_query()
        .where(models.Post.is_published.is_(True))
        .where(models.Post.created_at < post.created_at)
        .order_by(models.Post.created_at.desc())
        .limit(1)
    )
    next_stmt = (
        _post_query()
        .where(models.Post.is_published.is_(True))
        .where(models.Post.created_at > post.created_at)
        .order_by(models.Post.created_at.asc())
        .limit(1)
    )
    previous_post = db.scalars(prev_stmt).first()
    next_post = db.scalars(next_stmt).first()
    return previous_post, next_post
