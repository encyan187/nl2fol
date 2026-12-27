"""
pipeline/cli.py: the command-line interface (the user interface of the project).

Owner: Person C · Stage (d)

Usage:  python -m nl2fol data/input.txt

Open decisions:
    DECIDE: also an interactive mode (type one sentence, see formula + checks)?
"""

import argparse


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Read the command line.

    TODO: one positional argument, the input file; --help comes from argparse.
    """
    pass


def main(argv: list[str] | None = None) -> None:
    """CLI entry point.

    TODO:
    - parse_args; load .env (python-dotenv)
    - read the input file (UTF-8)
    - vocabulary.load_vocabulary(config.VOCABULARY_PATH), prompting.load_prompt(config.PROMPT_PATH)
    - run.run_pipeline(text, vocabulary, prompt, client.call_llm)
    - report.print_summary(result), report.write_json(result, config.OUTPUT_DIR)
    - a missing input file, VocabularyError (logic/errors.py), ConfigError or
      LlmError (llm/errors.py): clear message, exit code 1
    OPTIONAL: if extras/apply_rules.py is built, call it here and print the decisions
              (the only place where the core uses extras/).
    """
    pass
