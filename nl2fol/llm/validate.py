"""
llm/validate.py: judge one LLM answer ("the LLM proposes, code decides").

Owner: Person B · Stage (c)

Checks, in order: JSON shape → formula syntax and rule shape (logic/parser.py)
→ vocabulary (logic/checks.py) → quote. All errors of one answer are collected,
each starting with the item number, so the LLM can fix them in one retry.
"""

from nl2fol.llm.models import Item
from nl2fol.logic.models import Vocabulary


def parse_response(answer: str) -> tuple[list[Item], list[str]]:
    """Read the answer as JSON {"items": [...]}. Return (items, errors).

    TODO:
    - remove a ```json code fence around the answer if the LLM adds one
    - an error if the answer is not valid JSON, has no "items" list, an item has an
      unknown type or no quote, a RULE has no formula, or an UNSUPPORTED has no reason
    """
    pass


def normalize(text: str) -> str:
    """Normalize text for the quote check.

    TODO: collapse whitespace to single spaces, curly quotes → straight quotes,
    en/em dashes → "-", strip.
    """
    pass


def check_quote(quote: str, section: str) -> list[str]:
    """The quote must appear verbatim in the section (both normalized).

    TODO: otherwise return an error like "quote not found in the section: '...'".
    """
    pass


def validate_items(items: list[Item], section: str, vocabulary: Vocabulary) -> list[str]:
    """Check all items. Return every error found (empty list = all fine).

    TODO, per item:
    - RULE: parser.parse_rule (catch FolError from logic/errors.py),
      checks.check_vocabulary, check_quote
    - UNSUPPORTED: check_quote
    """
    pass
