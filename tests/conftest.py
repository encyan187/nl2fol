"""
Shared test fixtures, available in every test file.

Owner: shared
- Tests use a small fixed vocabulary, not knowledge/vocabulary.toml (that file changes).
- Tests never call the real API: they use fake_llm instead of llm/client.call_llm.
"""

import pytest


@pytest.fixture
def sample_vocabulary():
    """A small logic.models.Vocabulary for all tests.

    TODO: functions value, remainingMonths; predicate AutoRenewal;
    conclusions MustReview, DataError; axiom "forall x. (value(x) >= 0)".
    """
    pass


@pytest.fixture
def fake_llm():
    """A factory for fake LLM calls (same type as llm/models.LlmCall).

    TODO: return a function make(answers: list[str]) that returns a fake call.
    The fake returns the scripted answers one by one and records the messages it
    received, so tests can check what was sent back on a retry.
    """
    pass
