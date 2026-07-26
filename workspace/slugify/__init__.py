"""Standalone slugify package.

Exposes :func:`slugify`, a pure function that lowercases text, strips
non-alphanumeric characters, and joins the resulting words with single
hyphens. The package depends only on the standard library and imports no
other feature package (AC-006).
"""

from .slugify import slugify

__all__ = ["slugify"]
