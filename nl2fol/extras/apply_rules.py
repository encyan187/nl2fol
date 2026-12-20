"""
extras/apply_rules.py: OPTIONAL, to be done. Only after the team agrees.

Owner: Person C · after stage (d)

Applies the extracted rules to a few example contracts (data/contracts.json)
and shows which conclusions each contract gets, e.g. "C-102: LegalReview (rule S3-1)".
This turns "policy text → rules" into "policy text → rules → decisions".
If built, its data classes (e.g. Contract, Decision) go into extras/models.py.

Open decisions:
    DECIDE: do we build this at all?
    DECIDE: format of data/contracts.json
    DECIDE: evaluate premises in plain Python or with Z3 (reuse logic/solver.to_z3)
    DECIDE: how it is triggered without a second CLI argument
            (e.g. automatically when data/contracts.json exists)
    DECIDE: what happens if a contract lacks a value a rule needs
"""

from pathlib import Path

from nl2fol.logic.models import Rule, Vocabulary


def load_contracts(path: Path, vocabulary: Vocabulary) -> list[dict]:
    """Read contracts.json.

    TODO: every value must belong to a known function or predicate of the vocabulary.
    """
    pass


def premise_holds(rule: Rule, contract: dict) -> bool:
    """True if the rule's premise is true for this contract.

    TODO
    """
    pass


def apply_rules(rules: list[Rule], contracts: list[dict]) -> list[dict]:
    """For every contract: conclusions that hold, conclusions denied (!C), ids of the rules used.

    TODO: flag a contract that gets both C and !C (a conflict that actually happens).
    """
    pass


def print_decisions(decisions: list[dict]) -> None:
    """Print one line per contract, as part of the CLI summary.

    TODO
    """
    pass
