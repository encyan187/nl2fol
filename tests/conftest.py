"""
Shared test fixtures, available in every test file.

Owner: shared
- Tests use a small fixed vocabulary, not knowledge/vocabulary.toml (that file changes).
- Tests never call the real API: they use fake_llm instead of llm/client.call_llm.
"""

import pytest

from nl2fol.logic.models import Vocabulary


@pytest.fixture
def sample_vocabulary():
    """A small logic.models.Vocabulary for all tests."""
    return Vocabulary(
        functions={
            "value": "contract value in EUR",
            "remainingMonths": "remaining contract term in months",
        },
        predicates={"AutoRenewal": "the contract renews automatically"},
        conclusions={
            "MustReview": "the contract must be reviewed",
            "DataError": "the contract data is wrong",
        },
        numeric_conclusions={
            "quotationsRequired": "number of suppliers that must be asked for a quotation",
        },
        axioms=["forall x. (value(x) >= 0)"],
    )


@pytest.fixture
def fake_llm():
    """A factory for fake LLM calls (same type as llm/models.LlmCall).

    make(answers) returns a fake call. It returns the prepared answers one by one
    and records the messages of every call in call.requests, so tests can check
    what was sent back on a retry.
    """

    def make(answers):
        def call(messages):
            number = len(call.requests)
            assert number < len(answers), (
                f"unexpected LLM call number {number + 1}: only {len(answers)} answers prepared"
            )
            call.requests.append(list(messages))  # a copy: the retry loop extends the same list
            return answers[number]

        call.requests = []
        return call

    return make
