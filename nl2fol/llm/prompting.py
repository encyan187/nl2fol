"""
llm/prompting.py: build the messages sent to the LLM.

Owner: Person B · Stage (c)

The prompt text itself (instructions + few-shot examples) lives in knowledge/prompt.md.
"""

from pathlib import Path

from nl2fol.logic.models import Vocabulary


def load_prompt(path: Path) -> str:
    """Read prompt.md.

    TODO: remove the comment block at the top (notes for us, not for the LLM).
    """
    pass


def vocabulary_text(vocabulary: Vocabulary) -> str:
    """Write the vocabulary as text for the prompt.

    TODO: one line per symbol (name, kind, meaning), grouped as functions,
    predicates and conclusions; then the axioms.
    """
    pass


def build_messages(section: str, vocabulary: Vocabulary, prompt: str) -> list[dict]:
    """Chat messages for the first attempt on one section.

    TODO:
    - system: the prompt with vocabulary_text(vocabulary) put in at {vocabulary}
      (str.replace, not str.format: the prompt contains JSON braces)
    - user: the section text (including its heading)
    """
    pass


def retry_message(errors: list[str]) -> dict:
    """The user message sent after a failed attempt.

    TODO: list all errors of the attempt and remind the LLM: if a sentence cannot
    be expressed with the vocabulary, mark it UNSUPPORTED.
    """
    pass
