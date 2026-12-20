# Dockerfile: REQUIRED by the course (5 points deducted without it).
# Owner: Person C · Stage (d)
#
# TODO:
# - base image: Python 3.11 (slim)
# - copy requirements.txt and install it
# - copy nl2fol/, knowledge/ and data/ (.dockerignore keeps .env out of the image)
# - entry point: python -m nl2fol, default argument data/input.txt
#
# Planned usage (document it in README.md):
#   docker build -t nl2fol .
#   docker run --env-file .env nl2fol data/input.txt
#
# DECIDE: how the JSON output gets to the host (mount output/ with -v)
# DECIDE: how to run a different input file (mount it with -v)
# DECIDE: the LLM cache (config.CACHE_DIR = .cache/ next to nl2fol/). Every
#         docker run starts with an EMPTY cache: it then needs the API key, costs
#         money, and the answers may differ from our local run. Options:
#         - mount it: -v "$PWD/.cache:<project folder in the image>/.cache"
#         - copy it into the image (then .dockerignore must not exclude .cache/)
#         Decide together with the graders question in docs/BRIEFING.md.
