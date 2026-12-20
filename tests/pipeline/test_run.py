"""
Integration test for pipeline/run.py: all three packages working together.
Owner: Person C.

Uses sample_vocabulary and fake_llm (conftest.py), so the real API is never called.
This is the test that shows our parts fit together before the real end-to-end run.
Each test is an outline: the docstring says what to check.
TODO: implement the tests, then remove the skip line below.
"""

import pytest

pytestmark = pytest.mark.skip(reason="TODO: not implemented yet")


def test_full_run_with_fake_llm():
    """Two sections with scripted LLM answers: the PipelineResult contains the
    expected rules (ids, quotes, formulas) and the conflict between them."""
    pass


def test_failed_section_is_reported():
    """A section whose answers stay invalid ends up as failed, with its errors;
    the other sections are still processed."""
    pass


def test_text_without_rules():
    """A text whose answers are all {"items": []} gives no rules and no Z3 findings."""
    pass
