"""
Build the messages sent to the LLM.

Owner: Finn

The prompt text itself (instructions + few-shot examples) is in knowledge/prompt.md.
"""

from pathlib import Path
from nl2fol.logic.models import Vocabulary


def load_prompt(path):
    """Read prompt.md.

    TODO: remove the comment block at the top (notes for us, not for the LLM).
    """

    pass


def vocabulary_text(vocabulary):
    """Write the vocabulary as text for the prompt.

    TODO: one line per symbol (name, kind, meaning), grouped as functions,
    predicates and conclusions; then the axioms.
    """
    pass


def build_messages(section, vocabulary, prompt):
    """Chat messages for the first attempt on one section.

    TODO:
    - system: the prompt with vocabulary_text(vocabulary) put in at {vocabulary}
      (str.replace, not str.format: the prompt contains JSON braces)
    - user: the section text (including its heading)
    """
    pass


def retry_message(errors):
    """The user message sent after a failed attempt.

    TODO: list all errors of the attempt and remind the LLM: if a sentence cannot
    be expressed with the vocabulary, mark it UNSUPPORTED.
    """
    pass
