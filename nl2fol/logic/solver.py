"""
logic/solver.py: consistency checks across all rules with Z3.

Owner: Max · Stage (d)

Idea: one generic contract replaces x. Because every symbol is unary and every
formula has one variable, this is sound and all checks are quantifier-free.
In practice: every function and every numeric conclusion becomes one number
variable, every predicate one Bool variable.

Checks:
- dead rule: condition + axioms is unsatisfiable (the rule can never fire). A rule
  with the condition `true` is never dead.
- conflict: same conclusion symbol, both conditions + axioms are satisfiable
  together, but the two conclusions exclude each other; reported with a concrete
  example. Dead rules are skipped.
    LegalReview(x)              and  !LegalReview(x)               exclude each other
    quotationsRequired(x) >= 3  and  quotationsRequired(x) <= 2    exclude each other
    quotationsRequired(x) >= 3  and  quotationsRequired(x) >= 5    fit together
- unknown: Z3 hit the timeout (config.Z3_TIMEOUT_MS; should not happen here)
The whole rule set is not checked at once: it can be satisfiable although two rules
conflict, and the pair check finds every contradiction anyway. Conflicts are only
reported, never fixed.

Open decision:
    DECIDE (Max): how to handle exceptions such as "framework agreements are exempt".
            For Z3 they are conflicts like all others. Options: BRIEFING.md, OPEN DESIGN
            QUESTION: EXCEPTIONS. Build find_conflicts as described below: it finds
            the same pairs in every case.

Numbers (decided): functions are Real, because a value can be 5000.50. Numeric
conclusions are Int, because they count things: with Real, "> 2" and "< 3" would be
no conflict, because 2.5 fits both.
"""

import z3
from lark import Tree

from nl2fol.logic.models import CheckResult, Conflict, ParsedRule, Rule, Vocabulary

Variables = dict[str, z3.ExprRef]  # symbol name -> Z3 variable


def make_variables(vocabulary: Vocabulary) -> Variables:
    """Create one Z3 variable per function, predicate and numeric conclusion.

    TODO: functions → z3.Real, numeric conclusions → z3.Int,
    predicates → z3.Bool. Normal conclusions need no variable.
    """
    pass


def to_z3(tree: Tree, variables: Variables) -> z3.BoolRef:
    """Translate a lark premise tree into a Z3 formula.

    TODO: handle |, &, !, predicate atoms and comparisons (< <= > >= == !=);
    the condition `true` becomes z3.BoolVal(True).
    """
    pass


def axioms_to_z3(vocabulary: Vocabulary, variables: Variables) -> z3.BoolRef:
    """All axioms as one Z3 formula (their conjunction).

    TODO: parser.parse_axiom for each axiom, then to_z3; combine with z3.And.
    """
    pass


def solve(formula: z3.BoolRef) -> tuple[str, dict | None]:
    """Run Z3 on one formula with config.Z3_TIMEOUT_MS.

    Returns ("sat", example), ("unsat", None) or ("unknown", None).
    TODO: the example maps each variable of the model to a plain Python value (int,
    float or bool), because it ends up in the JSON. z3 needs a different call for each
    kind: as_long() for Int, as_fraction() for Real, z3.is_true() for Bool.
    """
    pass


def find_dead_rules(rules: list[Rule], axioms: z3.BoolRef,
                    variables: Variables) -> tuple[list[str], list[str]]:
    """Return (ids of dead rules, unknown checks).

    TODO: a rule is dead if solve(axioms & premise) is "unsat".
    """
    pass


def exclude_each_other(a: ParsedRule, b: ParsedRule, variables: Variables) -> bool:
    """True if both rules have the same conclusion symbol, but both conclusions cannot
    hold together.

    TODO:
    - different conclusion symbols: False
    - normal conclusions: one is negated, the other is not
    - numeric conclusions: solve(limit of a & limit of b) is "unsat"
    """
    pass


def find_conflicts(rules: list[Rule], dead: list[str], axioms: z3.BoolRef,
                   variables: Variables) -> tuple[list[Conflict], list[str]]:
    """Return (conflicts, unknown checks).

    TODO: every pair, neither dead, whose conclusions exclude_each_other:
    solve(axioms & premise_a & premise_b) is "sat" → Conflict with the example.
    """
    pass


def check_rules(rules: list[Rule], vocabulary: Vocabulary) -> CheckResult:
    """Run all checks and return a CheckResult.

    TODO: make_variables, axioms_to_z3, find_dead_rules, find_conflicts.
    """
    pass
