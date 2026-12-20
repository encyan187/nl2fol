"""
logic/checks.py: check that a formula uses the vocabulary correctly.

Owner: Person A · Stage (b)

Every error is a short sentence the LLM can act on (it is sent back on retry).
"""

from lark import Tree

from nl2fol.logic.models import ParsedRule, Vocabulary


def collect_symbols(tree: Tree) -> list[tuple[str, str]]:
    """List every symbol in a premise tree together with how it is used.

    TODO: (name, "atom") for a predicate-style use like AutoRenewal(x),
    (name, "function") for a use inside a comparison like value(x) > 5.
    """
    pass


def check_symbols(tree: Tree, vocabulary: Vocabulary) -> list[str]:
    """Check the symbols of a premise or axiom. Return the errors (empty = fine).

    TODO:
    - unknown symbol: error that lists the allowed symbols
    - a function used as an atom, or a predicate used in a comparison
    - a conclusion inside a premise (not allowed: rules must not chain)
    """
    pass


def check_vocabulary(parsed: ParsedRule, vocabulary: Vocabulary) -> list[str]:
    """Check a whole rule against the vocabulary. Return the errors (empty = fine).

    TODO:
    - check_symbols(parsed.premise, vocabulary)
    - the right side must be a conclusion (not a predicate or an unknown name)
    """
    pass
