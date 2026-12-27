"""
logic/vocabulary.py: load and check the vocabulary (knowledge/vocabulary.toml).

Owner: Max · Stage (b)
"""

from pathlib import Path

from nl2fol.logic.models import Vocabulary


def load_vocabulary(path: Path) -> Vocabulary:
    """Read vocabulary.toml into a Vocabulary, then call validate_vocabulary.

    TODO:
    - read the file with tomllib: axioms, [functions], [predicates], [conclusions],
      [numeric_conclusions]
    - raise VocabularyError (logic/errors.py) if a section is missing; an empty one is
      fine ([numeric_conclusions] is empty until we agree on its symbols)
    """
    pass


def validate_vocabulary(vocabulary: Vocabulary) -> None:
    """Raise VocabularyError (logic/errors.py) if the vocabulary is wrong.

    TODO:
    - casing: functions and numeric conclusions lowercase, predicates and
      conclusions uppercase
    - no name is used twice, also not as a function and a numeric conclusion
    - no symbol is called "true" (reserved for the condition of a rule)
    - every axiom parses (parser.parse_axiom) and uses only functions and
      predicates (checks.check_symbols)
    """
    pass
