"""
llm/models.py: data classes of the llm package. Only data, no logic.

Owner: Person B

Where each class is created:
    ItemType, Item     llm/validate.py (one entry of the LLM answer)
    SectionResult      llm/translate.py (used by pipeline/)
    LlmCall            the type of llm/client.call_llm; tests pass a fake of the same type

Open decisions:
    DECIDE: Pydantic for Item (validation messages for free) or a dataclass
"""

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Callable

from nl2fol.logic.models import Rule

LlmCall = Callable[[list[dict]], str]
"""Any function that takes chat messages and returns the answer text:
llm/client.call_llm in a real run, a fake in tests."""


class ItemType(StrEnum):
    """Kinds of items the LLM may return."""

    RULE = "RULE"
    UNSUPPORTED = "UNSUPPORTED"


@dataclass
class Item:
    """One entry of the LLM answer for a section."""

    type: ItemType
    quote: str                   # verbatim text from the section
    formula: str | None = None   # RULE only
    reason: str | None = None    # UNSUPPORTED only: why the vocabulary cannot express it


@dataclass
class SectionResult:
    """Result of translating one section."""

    number: int                                            # starting at 1
    text: str                                              # incl. its heading
    rules: list[Rule] = field(default_factory=list)        # empty if the section failed
    unsupported: list[Item] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)        # last errors; not empty = failed
    attempts: int = 0                                      # number of LLM calls needed
