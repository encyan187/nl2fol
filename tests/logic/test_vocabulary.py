"""
Tests for logic/vocabulary.py. Owner: Person A.

Each test is an outline: the docstring says what to check.
TODO: implement the tests, then remove the skip line below.
"""

import pytest

pytestmark = pytest.mark.skip(reason="TODO: not implemented yet")


def test_loads_valid_file():
    """A valid vocabulary.toml (written to tmp_path) loads into a Vocabulary."""
    pass


def test_rejects_wrong_casing():
    """A lowercase predicate or an uppercase function raises VocabularyError."""
    pass


def test_rejects_duplicate_name():
    """The same name in two sections raises VocabularyError."""
    pass


def test_rejects_axiom_with_conclusion():
    """An axiom that uses a conclusion raises VocabularyError."""
    pass
