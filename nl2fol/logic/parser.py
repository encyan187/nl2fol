"""
logic/parser.py: parse rule and axiom strings with the grammar in grammar.lark.

Owner: Person A · Stage (b)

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
    - split the tree into premise, conclusion name and negated
    - on a lark error raise FolError (logic/errors.py) with the position and what was expected,
      e.g. "unexpected '=>' at position 23, use '->'"
    """
    pass


def parse_axiom(formula: str) -> Tree:
    """Parse an axiom "forall x. (premise)" and return the premise tree.

    TODO: like parse_rule, with start="axiom"; raise FolError on errors.
    """
    pass
