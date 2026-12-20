"""
Tests for logic/parser.py. Owner: Person A.

Each test is an outline: the docstring says what to check.
TODO: implement the tests, then remove the skip line below.
"""

import pytest

pytestmark = pytest.mark.skip(reason="TODO: not implemented yet")


def test_valid_rule_parses():
    """forall x. (value(x) > 50000 & AutoRenewal(x) -> MustReview(x)) parses;
    conclusion is MustReview, negated is False."""
    pass


def test_negated_conclusion():
    """'-> !MustReview(x)' gives negated = True."""
    pass


def test_precedence():
    """'A(x) | B(x) & C(x)' is read as 'A(x) | (B(x) & C(x))'."""
    pass


def test_syntax_error_has_helpful_message():
    """'=>' instead of '->' raises FolError whose message says what is wrong and where."""
    pass


def test_wrong_rule_shape_rejected():
    """No quantifier, a nested '->' or two conclusions raise FolError."""
    pass


def test_axiom_parses():
    """'forall x. (value(x) >= 0)' parses with parse_axiom."""
    pass


# DECIDE first, then add tests: decimals, comparing two functions, number on the left side.
