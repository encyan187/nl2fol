"""
llm/models.py: data classes of the llm package. Only data, no logic.

Owner: Finn

Where each class is created:
    ItemType, Item  -->    llm/validate.py (to validate the Item type the LLM returns)

    SectionResult   -->    llm/translate.py (used by pipeline/)

    LlmCall            the type of llm/client.call_llm
"""

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Callable

from nl2fol.logic.models import Rule

LlmCall = Callable[[list[dict]], str]


class ItemType(StrEnum):
    "Kinds of items the LLM may return."

    RULE = "RULE"
    UNSUPPORTED = "UNSUPPORTED"


@dataclass
class Item:
    "One entry of the LLM answer for a section."

    type: ItemType
    quote: str                   # text from the section
    formula: str | None = None   # RULE only
    reason: str | None = None    # UNSUPPORTED only: why the vocabulary cannot express it


@dataclass
class SectionResult:
    "Result of translating one section."

    number: int                                            # starting at 1
    text: str                                              # incl. its heading
    rules: list[Rule] = field(default_factory=list)        # empty if the section failed
    unsupported: list[Item] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)        # last errors; not empty = failed
    attempts: int = 0                                      # number of LLM calls needed
