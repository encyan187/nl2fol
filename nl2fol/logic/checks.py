"""
logic/checks.py: check that a formula uses the vocabulary correctly.

Owner: Max · Stage (b)

Every error is a short sentence the LLM can act on (it is sent back on retry).
"""

from lark import Tree

from nl2fol.logic.models import ParsedRule, Vocabulary


def collect_symbols(tree: Tree) -> list[str]:
    """List the names of all symbols in a premise tree.

    TODO: the names of predicates like AutoRenewal(x) and of functions in comparisons
    like value(x) > 5. The condition `true` has no symbols.
    """
    pass


def check_symbols(tree: Tree, vocabulary: Vocabulary) -> list[str]:
    """Check the symbols of a premise or axiom. Return the errors (empty = fine).

    TODO:
    - unknown symbol: error that lists the allowed symbols
    - a conclusion or numeric conclusion inside a premise (not allowed: rules must
      not chain)
    A function without a number or a predicate with one never gets here: the parser
    rejects it.
    """
    pass


def check_vocabulary(parsed: ParsedRule, vocabulary: Vocabulary) -> list[str]:
    """Check a whole rule against the vocabulary. Return the errors (empty = fine).

    TODO:
    - check_symbols(parsed.premise, vocabulary)
    - without operator and number, the right side must be in vocabulary.conclusions,
      with them in vocabulary.numeric_conclusions (not a predicate, a function or an
      unknown name)
    """
    pass
