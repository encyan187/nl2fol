"""
logic/models.py: data classes of the logic package. Only data, no logic.

Owner: Person A

Vocabulary and Rule are also used by llm/ and pipeline/ (imports only go
logic ← llm ← pipeline), so tell the others before changing them.

Where each class is created:
    Vocabulary             logic/vocabulary.py (from knowledge/vocabulary.toml)
    ParsedRule             logic/parser.py
    Rule                   llm/translate.py (B creates rules; the class lives here
                           because a rule is a logic concept)
    Conflict, CheckResult  logic/solver.py
"""

from dataclasses import dataclass, field

from lark import Tree


@dataclass
class Vocabulary:
    """The fixed vocabulary. Every symbol takes one Contract."""

    functions: dict[str, str]    # name -> meaning; Contract -> number, e.g. value
    predicates: dict[str, str]   # name -> meaning; Contract -> bool, premises only
    conclusions: dict[str, str]  # name -> meaning; Contract -> bool, right side only
    axioms: list[str]            # e.g. "forall x. (value(x) >= 0)"


@dataclass
class ParsedRule:
    """A rule split into its parts."""

    premise: Tree     # lark tree of the premise
    conclusion: str   # name of the conclusion
    negated: bool     # True for "-> !Conclusion(x)"


@dataclass
class Rule:
    """A validated rule."""

    id: str           # "S<section>-<k>", e.g. "S3-1"
    section: int      # section number, starting at 1
    quote: str
    formula: str      # the original formula string
    parsed: ParsedRule


@dataclass
class Conflict:
    """Two rules with the same conclusion and opposite polarity that can both apply."""

    positive_rule: str   # id of the rule with Conclusion(x)
    negative_rule: str   # id of the rule with !Conclusion(x)
    example: dict        # values from the Z3 model, e.g. {"value": 60000, "AutoRenewal": True}


@dataclass
class CheckResult:
    """All findings of the Z3 checks."""

    dead: list[str] = field(default_factory=list)            # rule ids
    conflicts: list[Conflict] = field(default_factory=list)
    unknown: list[str] = field(default_factory=list)         # checks that timed out
