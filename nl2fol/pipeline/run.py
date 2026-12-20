"""
pipeline/run.py: run all steps on one input text. No printing, no files.

Owner: Person C · Stage (d)

Kept free of input/output so tests and extras/evaluate.py can call it directly.
"""

from nl2fol.llm.models import LlmCall, SectionResult
from nl2fol.logic.models import Rule, Vocabulary
from nl2fol.pipeline.models import PipelineResult


def run_pipeline(text: str, vocabulary: Vocabulary, prompt: str, llm_call: LlmCall) -> PipelineResult:
    """Run the whole pipeline.

    TODO:
    - segment.split_sections(text)
    - translate.translate_section(...) for every section (pass llm_call through)
    - solver.check_rules(collect_rules(...), vocabulary)
    - return a PipelineResult
    """
    pass


def collect_rules(sections: list[SectionResult]) -> list[Rule]:
    """All rules of all accepted sections, in order.

    TODO
    """
    pass
