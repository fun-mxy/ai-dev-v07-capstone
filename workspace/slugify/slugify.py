"""Implementation of :func:`slugify`.

Behavior (REQ-001 / DES-001):
  * lowercase the input text,
  * strip non-alphanumeric characters (collapsing each run into a single
    separator), and
  * join the resulting words with single hyphens.

The regex operates over the ASCII alphabet (``a-z0-9`` after lowercasing)
so behavior is deterministic for any input, including non-ASCII text
(see the design risk note for FEATURE-001). Edge cases: empty input, or
input with no alphanumeric characters, yields an empty string; leading,
trailing, and consecutive separators collapse cleanly.
"""

from __future__ import annotations

import re

__all__ = ["slugify"]

# A run of one or more characters that are not lowercase ASCII letters or
# digits. Applied after ``str.lower()`` so uppercase input is normalized
# before this pattern is evaluated.
_NON_ALPHANUMERIC = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    """Return a slug for *text*.

    The text is lowercased, every run of non-alphanumeric characters is
    replaced with a single hyphen, and leading/trailing hyphens are
    stripped. The result contains only lowercase alphanumeric characters
    and single hyphens.

    Examples:
        >>> slugify("Hello World")
        'hello-world'
        >>> slugify("HELLO")
        'hello'
        >>> slugify("Hello, World!")
        'hello-world'
    """
    lowered = text.lower()
    hyphenated = _NON_ALPHANUMERIC.sub("-", lowered)
    return hyphenated.strip("-")
