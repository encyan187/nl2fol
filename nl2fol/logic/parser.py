"""
logic/parser.py: parse rule and axiom strings with the grammar in grammar.lark.

Owner: Max · Stage (b)

lark's tree is the AST: no own AST classes. Error messages are sent back to
the LLM, so they must say what is wrong and how to fix it.
"""

from lark import Lark, Tree

from nl2fol.logic.models import ParsedRule


def get_parser() -> Lark:
    """Build the lark parser from grammar.lark once and reuse it.

    TODO: load grammar.lark from this folder with start symbols "rule" and "axiom";
    cache the parser (e.g. functools.cache).
    """
    pass


def parse_rule(formula: str) -> ParsedRule:
    """Parse a rule string into a ParsedRule.

    TODO:
    - parse with start="rule" (this also enforces the rule shape)
    - split the tree into the parts of models.ParsedRule: premise, conclusion and
      negated, or for a numeric conclusion operator and number
    - for the condition `true`, premise is the tree of `true`; it contains no symbols
    - on a lark error raise FolError (logic/errors.py) with the position and what was expected,
      e.g. "unexpected '=>' at position 23, use '->'"
    - for a "!" before a numeric conclusion, say: write < 3 instead of ! >= 3
    - for a function without a number or a predicate with one, say how each is used
    - for 7,500 or 7500.50, say: write whole numbers without separators, e.g. 7500
    """
    pass


def parse_axiom(formula: str) -> Tree:
    """Parse an axiom "forall x. (premise)" and return the premise tree.

    TODO: like parse_rule, with start="axiom"; raise FolError on errors.
    `true` is not allowed in an axiom.
    """
    pass
