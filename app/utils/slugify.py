"""
Slug generation utilities.

Slugs are URL-safe identifiers derived from human-readable strings,
e.g. "Hello, World!" -> "hello-world". Used for post, category, and
tag URLs.
"""
from __future__ import annotations

import re
import unicodedata

_SLUG_INVALID_CHARS = re.compile(r"[^a-z0-9]+")


def slugify(value: str) -> str:
    """Convert an arbitrary string into a URL-safe slug.

    Steps:
        1. Normalize unicode characters to their closest ASCII form.
        2. Lowercase everything.
        3. Replace any run of non-alphanumeric characters with a single hyphen.
        4. Strip leading/trailing hyphens.

    Example:
        >>> slugify("Café & Code: A Love Story!")
        'cafe-code-a-love-story'
    """
    normalized = unicodedata.normalize("NFKD", value)
    ascii_only = normalized.encode("ascii", "ignore").decode("ascii")
    lowered = ascii_only.lower()
    slug = _SLUG_INVALID_CHARS.sub("-", lowered).strip("-")
    return slug or "post"


def unique_slug(base_slug: str, existing_slugs: set[str]) -> str:
    """Append a numeric suffix to `base_slug` until it is unique.

    Example:
        unique_slug("my-post", {"my-post"}) -> "my-post-2"
    """
    if base_slug not in existing_slugs:
        return base_slug

    counter = 2
    candidate = f"{base_slug}-{counter}"
    while candidate in existing_slugs:
        counter += 1
        candidate = f"{base_slug}-{counter}"
    return candidate
