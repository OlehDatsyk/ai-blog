"""
Pydantic schemas used for request validation and response serialization.

Keeping these separate from the SQLAlchemy models (see `app/models.py`)
follows the standard FastAPI pattern: ORM models describe the database,
schemas describe the API contract.
"""
from __future__ import annotations

import datetime as dt

from pydantic import BaseModel, ConfigDict, Field


# ---------------------------------------------------------------------------
# Category
# ---------------------------------------------------------------------------
class CategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=255)


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=255)


class CategoryRead(CategoryBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str


# ---------------------------------------------------------------------------
# Tag
# ---------------------------------------------------------------------------
class TagBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)


class TagCreate(TagBase):
    pass


class TagRead(TagBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str


# ---------------------------------------------------------------------------
# Post
# ---------------------------------------------------------------------------
class PostBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    content_markdown: str = Field(default="")
    excerpt: str | None = Field(default=None, max_length=500)
    seo_title: str | None = Field(default=None, max_length=200)
    seo_description: str | None = Field(default=None, max_length=300)
    cover_image_url: str | None = Field(default=None, max_length=500)
    category_id: int | None = None


class PostCreate(PostBase):
    tag_names: list[str] = Field(default_factory=list)
    is_published: bool = False


class PostUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    content_markdown: str | None = None
    excerpt: str | None = Field(default=None, max_length=500)
    seo_title: str | None = Field(default=None, max_length=200)
    seo_description: str | None = Field(default=None, max_length=300)
    cover_image_url: str | None = Field(default=None, max_length=500)
    category_id: int | None = None
    tag_names: list[str] | None = None
    is_published: bool | None = None


class PostRead(PostBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str
    is_published: bool
    category: CategoryRead | None = None
    tags: list[TagRead] = Field(default_factory=list)
    created_at: dt.datetime
    updated_at: dt.datetime
    published_at: dt.datetime | None = None


class PostSummary(BaseModel):
    """A lighter-weight representation used for list views."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    slug: str
    excerpt: str | None = None
    is_published: bool
    cover_image_url: str | None = None
    category: CategoryRead | None = None
    tags: list[TagRead] = Field(default_factory=list)
    created_at: dt.datetime
    updated_at: dt.datetime


class PaginatedPosts(BaseModel):
    items: list[PostSummary]
    total: int
    page: int
    pages: int
    per_page: int


# ---------------------------------------------------------------------------
# AI
# ---------------------------------------------------------------------------
class GenerateArticleRequest(BaseModel):
    topic: str = Field(..., min_length=3, max_length=300)
    tone: str = Field(default="informative", max_length=50)
    length: str = Field(default="medium", pattern="^(short|medium|long)$")
    keywords: list[str] = Field(default_factory=list)


class GenerateArticleResponse(BaseModel):
    title: str
    content_markdown: str
    excerpt: str


class ImproveWritingRequest(BaseModel):
    content_markdown: str = Field(..., min_length=1)
    instructions: str | None = Field(
        default=None,
        description="Optional extra guidance, e.g. 'make it more concise'.",
    )


class ImproveWritingResponse(BaseModel):
    content_markdown: str


class GrammarCorrectionRequest(BaseModel):
    content_markdown: str = Field(..., min_length=1)


class GrammarCorrectionResponse(BaseModel):
    content_markdown: str
    corrections_summary: str


class SeoOptimizeRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    content_markdown: str = Field(..., min_length=1)


class SeoOptimizeResponse(BaseModel):
    seo_title: str
    seo_description: str
    suggested_keywords: list[str] = Field(default_factory=list)


class GenerateTitlesRequest(BaseModel):
    content_markdown: str = Field(..., min_length=1)
    count: int = Field(default=5, ge=1, le=10)


class GenerateTitlesResponse(BaseModel):
    titles: list[str]


class GenerateSummaryRequest(BaseModel):
    content_markdown: str = Field(..., min_length=1)
    max_words: int = Field(default=60, ge=10, le=200)


class GenerateSummaryResponse(BaseModel):
    summary: str


class GenerateTagsRequest(BaseModel):
    content_markdown: str = Field(..., min_length=1)
    max_tags: int = Field(default=6, ge=1, le=15)


class GenerateTagsResponse(BaseModel):
    tags: list[str]
