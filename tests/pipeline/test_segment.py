"""
Tests for pipeline/segment.py. Owner: Simon.

Each test is an outline: the docstring says what to check.
DECIDE first: how headings are recognized (see pipeline/segment.py).
TODO: implement the tests, then remove the skip line below.
"""

import pytest

pytestmark = pytest.mark.skip(reason="TODO: not implemented yet")


def test_splits_at_headings():
    """Two headings, each followed by text, give 2 sections, each starting with its heading."""
    pass


def test_text_before_first_heading():
    """Text before the first heading becomes its own section."""
    pass


def test_text_without_headings():
    """A text without headings gives exactly one section."""
    pass


def test_heading_without_text_dropped():
    """A heading directly followed by another heading gives no section of its own."""
    pass


def test_empty_input():
    """Empty or whitespace-only text gives an empty list."""
    pass
