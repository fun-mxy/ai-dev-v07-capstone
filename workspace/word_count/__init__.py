"""Standalone word_count package exposing ``word_count(text)``.

This package is intentionally self-contained: it does not import from, or
depend on, the sibling ``slugify`` package, so it can be built and tested
independently and in parallel (REQ-003 / AC-006).
"""

from .word_count import word_count

__all__ = ["word_count"]
