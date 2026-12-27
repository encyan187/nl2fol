"""
extras/evaluate.py: MAYBE (optional). Gold-set evaluation.

Owner: Max (reuses logic/solver.py) · after stage (d)

Compares the pipeline output with data/gold.json, a hand-written list of the
expected items per section. gold.json must be written BEFORE anyone looks
at LLM output, otherwise the evaluation is biased.
If built, its data classes (e.g. GoldItem) go into extras/models.py.

Reports:
- rules found, missed and extra (per section and in total)
- formulas correct: same conclusion and polarity (numeric conclusions: same operator
  and number), premises equivalent under the axioms
  (Z3: axioms & not(premise_gold <-> premise_out) is unsat)
- planted conflicts and dead rules found
- retries needed and failed sections

Open decisions:
    DECIDE: do we build this at all?
    DECIDE: format of data/gold.json
    DECIDE: how an output rule is matched to a gold rule (by quote? by conclusion?)
    DECIDE: how it is run (e.g. python -m nl2fol.extras.evaluate)
    DECIDE: comparisons? (e.g. with vs. without retry loop, two models)
"""

from pathlib import Path

from nl2fol.logic.models import Rule, Vocabulary
from nl2fol.pipeline.models import PipelineResult


def load_gold(path: Path) -> dict:
    """Read gold.json.

    TODO
    """
    pass


def equivalent(rule_out: Rule, gold_formula: str, vocabulary: Vocabulary) -> str:
    """Compare one output rule with one gold formula. Returns "yes", "no" or "unknown".

    TODO: same conclusion and polarity (numeric conclusions: same operator and number),
    and premises equivalent under the axioms (Z3).
    """
    pass


def evaluate(result: PipelineResult, gold: dict, vocabulary: Vocabulary) -> dict:
    """Compute all numbers listed in the module docstring.

    TODO: match output rules to gold rules; count found/missed/extra; check equivalence;
    count planted conflicts and dead rules found; retries; failed sections.
    """
    pass


def main() -> None:
    """Run the pipeline (or read its JSON output), evaluate, print a small table.

    TODO
    """
    pass


if __name__ == "__main__":
    main()
