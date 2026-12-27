"""
Tests for logic/solver.py. Owner: Max.

Hand-written formulas, no LLM involved.
Each test is an outline: the docstring says what to check.
TODO: implement the tests, then remove the skip line below.
"""

import pytest

pytestmark = pytest.mark.skip(reason="TODO: not implemented yet")


def test_dead_rule_detected():
    """'value(x) > 10 & value(x) < 5 -> MustReview(x)' is reported as dead."""
    pass


def test_dead_because_of_axiom():
    """'value(x) < 0 -> MustReview(x)' is dead because of the axiom value(x) >= 0."""
    pass


def test_conflict_found_with_example():
    """'value(x) > 50000 -> MustReview(x)' and 'AutoRenewal(x) -> !MustReview(x)'
    conflict; the example satisfies both premises."""
    pass


def test_no_conflict_if_premises_exclude_each_other():
    """'value(x) > 50000 -> MustReview(x)' and 'value(x) < 1000 -> !MustReview(x)': no conflict."""
    pass


def test_same_polarity_is_no_conflict():
    """Two rules that both conclude MustReview(x) never conflict."""
    pass


def test_different_conclusions_no_conflict():
    """'... -> MustReview(x)' and '... -> !DataError(x)' never conflict."""
    pass


def test_dead_rules_skipped_in_conflict_check():
    """A dead rule is not part of any reported conflict."""
    pass


def test_rule_with_true_is_never_dead():
    """'true -> MustReview(x)' is not reported as dead."""
    pass


def test_conflict_with_true():
    """'true -> MustReview(x)' and 'value(x) <= 5000 -> !MustReview(x)' conflict."""
    pass


def test_numeric_conclusions_conflict():
    """'value(x) > 5000 -> quotationsRequired(x) >= 3' and
    'AutoRenewal(x) -> quotationsRequired(x) <= 2' conflict."""
    pass


def test_numeric_conclusions_that_fit_together():
    """The same two rules with '>= 3' and '>= 5': no conflict."""
    pass


def test_numeric_conclusions_are_whole_numbers():
    """The same two rules with '> 2' and '< 3' conflict: no whole number fits both."""
    pass
