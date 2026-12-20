"""
pipeline/report.py: show and save a PipelineResult.

Owner: Person C · Stage (d)

Open decisions:
    DECIDE: one result.json or rules.json + report.json; output folder (config.OUTPUT_DIR)
            (in Docker this folder must be mounted to be visible on the host)
    DECIDE: wording for conflicts if exceptions are reported as
            "conflict (possibly an intended exception)"
    DECIDE: add run info to the JSON (input file, model name) so results can be traced?
"""

from pathlib import Path

from nl2fol.pipeline.models import PipelineResult


def to_dict(result: PipelineResult) -> dict:
    """Convert the result to plain, JSON-ready data (no lark trees).

    TODO:
    - rules: id, section, quote, formula
    - report: unsupported, failed sections (with errors), dead rules,
      conflicts (rule ids + example), unknown
    """
    pass


def write_json(result: PipelineResult, out_dir: Path) -> None:
    """Write to_dict(result) as JSON into out_dir.

    TODO: create out_dir if needed; file name(s): see the DECIDE above.
    """
    pass


def print_summary(result: PipelineResult) -> None:
    """Print a readable summary in the terminal (this is what the live demo shows).

    TODO, in this order: every rule (id, quote, formula); unsupported passages with
    their reason; failed sections with their errors; dead rules; conflicts with
    their example; unknown checks; one line with the counts.
    """
    pass
