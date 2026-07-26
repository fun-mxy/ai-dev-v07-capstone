"""Dedicated test module for the ``word_count`` package (REQ-004 / AC-007).

Covers the acceptance criteria for ``word_count(text)`` plus boundary cases.
Imports only from the ``word_count`` package itself, never from ``slugify``
(REQ-003 / AC-006).
"""

from word_count import word_count


def test_two_words():
    # AC-004
    assert word_count("hello world") == 2


def test_empty_string_returns_zero():
    # AC-005 (first half)
    assert word_count("") == 0


def test_all_whitespace_returns_zero():
    # AC-005 (second half)
    assert word_count("   ") == 0


def test_leading_and_trailing_whitespace():
    assert word_count("  hello   world  ") == 2


def test_tabs_and_newlines_are_separators():
    assert word_count("hello\tworld\nfoo") == 3


def test_single_word():
    assert word_count("hello") == 1


def test_matches_len_split_invariant():
    # AC-006 corollary: behavior pinned to len(text.split()) for all inputs.
    for text in ["", "   ", "a b c", "one", "  x  y  ", "\t\n  \t"]:
        assert word_count(text) == len(text.split())
