"""
Tests for the retry loop in llm/translate.py. Owner: Person B.

The real API is NEVER called here: every test uses the fake_llm fixture (conftest.py).
Each test is an outline: the docstring says what to check.
TODO: implement the tests, then remove the skip line below.
"""

import pytest

pytestmark = pytest.mark.skip(reason="TODO: not implemented yet")


def test_valid_answer_first_try():
    """A valid answer is accepted with attempts == 1."""
    pass


def test_invalid_then_valid():
    """First answer has a bad formula, second is fine: accepted, attempts == 2,
    and the second request contains the error message."""
    pass


def test_gives_up_after_max_retries():
    """Always invalid: the section fails, keeps its last errors,
    attempts == config.MAX_RETRIES + 1."""
    pass


def test_one_bad_item_retries_whole_section():
    """Two good items and one bad item: the whole section is retried."""
    pass


def test_unsupported_item_accepted():
    """An UNSUPPORTED item with quote and reason is accepted and not turned into a rule."""
    pass


def test_empty_items_accepted():
    """{"items": []} (no rules in the section) is accepted."""
    pass


def test_rule_ids():
    """Rules of section 3 get the ids S3-1, S3-2, ..."""
    pass
