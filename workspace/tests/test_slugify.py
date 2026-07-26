"""Tests for the standalone ``slugify`` package.

These tests assert the acceptance criteria AC-001 / AC-002 / AC-003 for
``slugify(text)`` plus boundary cases (empty input, all-separator input,
consecutive separators, leading/trailing separators, digit handling).
The module imports only from ``slugify`` and no other feature package
(AC-006).
"""

from slugify import slugify


def test_ac001_basic_two_words() -> None:
    assert slugify("Hello World") == "hello-world"


def test_ac002_lowercases_all_characters() -> None:
    assert slugify("HELLO") == "hello"


def test_ac003_strips_non_alphanumeric() -> None:
    assert slugify("Hello, World!") == "hello-world"


def test_collapses_consecutive_separators() -> None:
    assert slugify("Hello   World") == "hello-world"
    assert slugify("Hello,,..World") == "hello-world"


def test_strips_leading_and_trailing_separators() -> None:
    assert slugify("  Hello  ") == "hello"
    assert slugify("!!Hello!!") == "hello"


def test_preserves_digits() -> None:
    assert slugify("Item 42") == "item-42"


def test_empty_string_returns_empty() -> None:
    assert slugify("") == ""


def test_only_non_alphanumeric_returns_empty() -> None:
    assert slugify("!!!") == ""
    assert slugify("   ") == ""
