"""Implementation module for the standalone ``word_count`` package.

Exposes ``word_count(text)``, which returns the number of whitespace-
separated words in the input text. Pure-function, no third-party deps, and
does not import from the sibling ``slugify`` package (REQ-002, REQ-003).
"""


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in ``text``.

    ``str.split()`` with no arguments splits on runs of any whitespace and
    discards leading/trailing empty tokens, so empty input and all-whitespace
    input both yield ``0``. This satisfies AC-004 (``"hello world"`` -> 2)
    and AC-005 (``""`` -> 0, ``"   "`` -> 0).
    """
    return len(text.split())
