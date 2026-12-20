"""
pipeline/models.py: data classes of the pipeline package. Only data, no logic.

Owner: Person C
"""

from dataclasses import dataclass

from nl2fol.llm.models import SectionResult
from nl2fol.logic.models import CheckResult


@dataclass
class PipelineResult:
    """Everything one run produces. Created by pipeline/run.py."""

    sections: list[SectionResult]       # one per section (from llm/translate.py)
    checks: CheckResult                 # dead rules, conflicts, unknown (from logic/solver.py)
