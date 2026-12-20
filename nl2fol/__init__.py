"""
nl2fol: natural language to first-order logic (CMKE group project).

Packages (one owner each; each keeps its data classes in its own models.py):
    logic/     vocabulary, grammar, parser, checks, Z3       Person A
    llm/       API client, prompt, validation, retry loop   Person B
    pipeline/  section split, run, report, CLI              Person C
    extras/    optional: apply rules, gold-set evaluation

Imports only go one way:   logic  ←  llm  ←  pipeline
logic/ imports nothing from llm/ or pipeline/; llm/ imports nothing from pipeline/.
extras/ may import from all of them; the core does not import extras/
(only exception, if we build it: pipeline/cli.py calls extras/apply_rules.py).

Shared by everyone: config.py (paths, limits, .env names).
Entry point: __main__.py, so the tool runs with  python -m nl2fol data/input.txt
"""
