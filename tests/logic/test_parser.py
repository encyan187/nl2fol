"""
Tests for logic/parser.py. Owner: Max.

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


def test_function_and_predicate_mixed_up():
    """'value(x)' without a number, or 'AutoRenewal(x) > 3', raises FolError."""
    pass


def test_axiom_parses():
    """'forall x. (value(x) >= 0)' parses with parse_axiom."""
    pass


def test_true_condition_parses():
    """'forall x. (true -> MustReview(x))' parses; operator and number are None."""
    pass


def test_true_only_as_whole_condition():
    """'true & AutoRenewal(x) -> MustReview(x)', '-> true' and the axiom 'forall x. (true)'
    raise FolError."""
    pass


def test_numeric_conclusion_parses():
    """'AutoRenewal(x) -> quotationsRequired(x) >= 3' gives conclusion quotationsRequired,
    operator '>=' and number 3; negated is False."""
    pass


def test_wrong_numeric_conclusion_rejected():
    """'-> !quotationsRequired(x) >= 3', '-> quotationsRequired(x) != 3', a missing number and
    '-> MustReview(x) >= 3' raise FolError."""
    pass


# DECIDE: only proposed, see grammar.lark.
def test_forms_outside_the_grammar_rejected():
    """'value(x) > 7,500', 'value(x) > 7500.50', 'value(x) > termMonths(x)' and
    '50000 < value(x)' raise FolError."""
    pass
