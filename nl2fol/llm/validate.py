"""
llm/validate.py: judge one LLM answer ("the LLM proposes, code decides").

Owner: Person B · Stage (c)

Two steps, both used by llm/translate.py:
1. parse_response: is the answer valid JSON with all fields?
2. validate_items: per item, formula syntax and rule shape (logic/parser.py)
   → vocabulary (logic/checks.py) → quote.
Each step collects all its errors, each starting with the item number, so the
LLM can fix them in one retry.
"""

import json
import re

from nl2fol.llm.models import Item, ItemType
from nl2fol.logic import checks, parser
from nl2fol.logic.errors import FolError
from nl2fol.logic.models import Vocabulary

CODE_FENCE = re.compile(r"```(?:json)?\s*(.*?)\s*```", re.DOTALL)

# curly quotes → straight quotes, en/em dashes → "-"
STRAIGHT_CHARACTERS = str.maketrans({
    "\u201c": '"', "\u201d": '"',
    "\u2018": "'", "\u2019": "'",
    "\u2013": "-", "\u2014": "-",
})


def parse_response(answer):
    "Read the answer as JSON {items: [...]}. Return found items and errors."

    try:
        data = json.loads(remove_code_fence(answer))
    except json.JSONDecodeError as error:
        return [], [f"the answer is not valid JSON ({error}). Answer with JSON only"]

    if not isinstance(data, dict):
        return [], ['the answer must be a JSON object: {"items": [...]}']

    entries = data.get("items")

    if not isinstance(entries, list):
        return [], ['"items" is missing or not a list: {"items": [...]}']

    items = []
    errors = []

    for number, entry in enumerate(entries, start=1):
        entry_errors = check_fields(entry)

        if entry_errors:
            for error in entry_errors:
                errors.append(f"item {number}: {error}")
        else:
            item = Item(
                type=ItemType(entry["type"]),
                quote=entry["quote"],
                formula=entry.get("formula"),
                reason=entry.get("reason"),
            )
            items.append(item)

    if errors:
        return [], errors

    return items, []


def remove_code_fence(answer):
    "Return the text inside `json...` if the whole answer is wrapped in it."

    match = CODE_FENCE.fullmatch(answer.strip())

    if match:
        return match.group(1)

    return answer


def check_fields(entry):
    "Check that one entry of items has a known type and all its fields."

    if not isinstance(entry, dict):
        return ["must be a JSON object"]

    if entry.get("type") == ItemType.RULE:
        required = ["quote", "formula"]

    elif entry.get("type") == ItemType.UNSUPPORTED:
        required = ["quote", "reason"]

    else:
        return ['"type" must be "RULE" or "UNSUPPORTED"']

    errors = []

    for name in required:
        value = entry.get(name)

        if not isinstance(value, str) or value.strip() == "":
            errors.append(f'"{name}" is missing or empty')

    return errors


def normalize(text):
    text = text.translate(STRAIGHT_CHARACTERS)
    words = text.split()
    return " ".join(words)


def check_quote(quote, section):
    "The quote must appear in the document section (both normalized)."

    if normalize(quote) in normalize(section):
        return []

    return [f"quote not found in the section: '{quote}'. Copy it word for word"]


def check_formula(formula, vocabulary):
    "Check the syntax and rule shape of a formula, then its symbols."
    try:
        parsed = parser.parse_rule(formula)
    except FolError as error:
        return [str(error)]

    return checks.check_vocabulary(parsed, vocabulary)


def validate_items(items, section, vocabulary):
    "Check all items. Return every error found (empty list = all fine)."

    errors = []

    for number, item in enumerate(items, start=1):
        item_errors = []

        if item.type == ItemType.RULE:
            item_errors.extend(check_formula(item.formula, vocabulary))

        item_errors.extend(check_quote(item.quote, section))

        for error in item_errors:
            errors.append(f"item {number}: {error}")

    return errors
