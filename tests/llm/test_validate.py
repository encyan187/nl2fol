"""
Tests for llm/validate.py. Owner: Person B.

Each test is an outline: the docstring says what to check.
TODO: implement the tests, then remove the skip line below.
"""

import pytest

pytestmark = pytest.mark.skip(reason="TODO: not implemented yet")


def test_valid_answer_parses():
    """A correct {"items": [...]} answer gives items and no errors."""
    pass


def test_invalid_json_gives_error():
    """An answer that is not JSON gives an error, no items."""
    pass


def test_missing_fields_give_errors():
    """A RULE without formula or an UNSUPPORTED without reason gives an error naming the item."""
    pass


def test_quote_found_after_normalizing():
    """Curly quotes, dashes and line breaks in the section do not break the quote check."""
    pass


def test_quote_not_found():
    """A quote that is not in the section gives an error."""
    pass


def test_errors_of_all_items_collected():
    """Two bad items give two errors, each starting with its item number."""
    pass
