"""
logic/models.py: data classes of the logic package. Only data, no logic.

Owner: Max

llm/ and pipeline/ use these classes too (imports only go logic ← llm ← pipeline),
so tell the others before changing them.

Where each class is created:
    Vocabulary             logic/vocabulary.py (from knowledge/vocabulary.toml)
    ParsedRule             logic/parser.py
    Rule                   llm/translate.py (Finn creates rules; the class lives here
                           because a rule is a logic concept)
    Conflict, CheckResult  logic/solver.py
"""

from dataclasses import dataclass, field

from lark import Tree


@dataclass
class Vocabulary:
    """The fixed vocabulary. Every symbol takes one Contract."""

    functions: dict[str, str]            # name -> meaning; Contract -> number, premises only
    predicates: dict[str, str]           # name -> meaning; Contract -> bool, premises only
    conclusions: dict[str, str]          # name -> meaning; Contract -> bool, right side only
    numeric_conclusions: dict[str, str]  # name -> meaning; Contract -> number, right side only
    axioms: list[str]                    # e.g. "forall x. (value(x) >= 0)"


@dataclass
class ParsedRule:
    """A rule split into its parts.

    "-> !LegalReview(x)":            conclusion "LegalReview", negated True
    "-> quotationsRequired(x) >= 3": conclusion "quotationsRequired", operator ">=", number 3
    """

    premise: Tree                # lark tree of the condition, also for `true`
    conclusion: str              # name of the conclusion or numeric conclusion
    negated: bool = False        # True for "-> !Conclusion(x)", never for a numeric conclusion
    operator: str | None = None  # numeric conclusion only: < <= > >= ==
    number: int | None = None    # numeric conclusion only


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
    """Two rules with the same conclusion symbol that can both apply, but whose
    conclusions exclude each other: LegalReview(x) and !LegalReview(x), or
    quotationsRequired(x) >= 3 and quotationsRequired(x) <= 2."""

    rule_a: str     # id of the first rule
    rule_b: str     # id of the second rule
    example: dict   # values from the Z3 model, e.g. {"value": 60000, "AutoRenewal": True}


@dataclass
class CheckResult:
    """All findings of the Z3 checks."""

    dead: list[str] = field(default_factory=list)            # rule ids
    conflicts: list[Conflict] = field(default_factory=list)
    unknown: list[str] = field(default_factory=list)         # timeouts, e.g. "conflict S1-1, S3-2"
