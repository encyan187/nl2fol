"""
config.py: all settings and paths in one place, so there are no magic numbers in the code.

Owner: shared (change only after telling the others).
Every package may import it; it imports nothing from the project.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# knowledge base and data
VOCABULARY_PATH = PROJECT_ROOT / "knowledge" / "vocabulary.toml"
PROMPT_PATH = PROJECT_ROOT / "knowledge" / "prompt.md"

# runtime folders
CACHE_DIR = PROJECT_ROOT / ".cache"
OUTPUT_DIR = PROJECT_ROOT / "output"  # DECIDE: folder and file names (see pipeline/report.py)

# limits
MAX_RETRIES = 2          # DECIDE: final value; retries per section (llm/translate.py)
HTTP_MAX_RETRIES = 5     # DECIDE: final value; SDK retries for HTTP 429/5xx (llm/client.py)
Z3_TIMEOUT_MS = 5000     # DECIDE: final value; per Z3 check (logic/solver.py)

# names of the settings in .env (see .env.example)
ENV_API_KEY = "LLM_API_KEY"
ENV_BASE_URL = "LLM_BASE_URL"
ENV_MODEL = "LLM_MODEL"
ENV_CACHE = "LLM_CACHE"    # "on" or "off"; "on" if it is missing
