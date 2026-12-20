"""
logic/solver.py: consistency checks across all rules with Z3.

Owner: Person A · Stage (d)

Idea: one generic contract replaces x. Because every symbol is unary and every
formula has one variable, this is sound and all checks are quantifier-free.
In practice: every function becomes one number variable, every predicate one
Bool variable.

Checks:
- dead rule: premise + axioms is unsatisfiable (the rule can never fire)
- conflict: same conclusion, opposite polarity, and both premises + axioms are
  satisfiable together; reported with a concrete example. Dead rules are skipped.
- unknown: Z3 hit the timeout (config.Z3_TIMEOUT_MS; should not happen here)
The whole rule set is not checked at once: it is always satisfiable, so that
check would say nothing. Conflicts are only reported, never fixed.

Open decisions:
    DECIDE: numbers Int or Real (Real suggested)
    DECIDE: exceptions: report as "conflict (possibly an intended exception)",
            or fold them into the main rule via the prompt (see docs/BRIEFING.md)
"""

import z3
from lark import Tree

from nl2fol.logic.models import CheckResult, Conflict, Rule, Vocabulary

Variables = dict[str, z3.ExprRef]  # symbol name -> Z3 variable


def make_variables(vocabulary: Vocabulary) -> Variables:
    """Create one Z3 variable per function (number) and per predicate (Bool).

    TODO: functions → z3.Real (or z3.Int, see DECIDE), predicates → z3.Bool.
    """
    pass


def to_z3(tree: Tree, variables: Variables) -> z3.BoolRef:
    """Translate a lark premise tree into a Z3 formula.

    TODO: handle |, &, !, predicate atoms and comparisons (< <= > >= == !=).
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
    TODO: the example maps each variable of the model to a plain Python value.
    """
    pass


def find_dead_rules(rules: list[Rule], axioms: z3.BoolRef,
                    variables: Variables) -> tuple[list[str], list[str]]:
    """Return (ids of dead rules, unknown checks).

    TODO: a rule is dead if solve(axioms & premise) is "unsat".
    """
    pass


def find_conflicts(rules: list[Rule], dead: list[str], axioms: z3.BoolRef,
                   variables: Variables) -> tuple[list[Conflict], list[str]]:
    """Return (conflicts, unknown checks).

    TODO: every pair with the same conclusion and opposite polarity, neither dead:
    solve(axioms & premise_a & premise_b) is "sat" → Conflict with the example.
    """
    pass


def check_rules(rules: list[Rule], vocabulary: Vocabulary) -> CheckResult:
    """Run all checks and return a CheckResult.

    TODO: make_variables, axioms_to_z3, find_dead_rules, find_conflicts.
    """
    pass
