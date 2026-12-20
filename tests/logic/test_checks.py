"""
Tests for logic/checks.py. Owner: Person A.

Each test is an outline: the docstring says what to check.
TODO: implement the tests, then remove the skip line below.
"""

import pytest

pytestmark = pytest.mark.skip(reason="TODO: not implemented yet")


def test_valid_rule_has_no_errors():
    """A rule that only uses known symbols correctly gives an empty error list."""
    pass


def test_unknown_symbol_rejected():
    """A symbol not in the vocabulary gives an error that lists the allowed symbols."""
    pass


def test_conclusion_in_premise_rejected():
    """A conclusion used inside a premise gives an error (rules must not chain)."""
    pass


def test_predicate_as_conclusion_rejected():
    """A predicate on the right side gives an error."""
    pass


def test_function_and_predicate_mixed_up():
    """'value(x)' as an atom, or 'AutoRenewal(x) > 3', gives an error."""
    pass
