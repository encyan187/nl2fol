"""
llm/client.py: one call to an OpenAI-compatible chat API, with a disk cache.

Owner: Person B · Stage (b)

- openai SDK with a configurable base URL: any OpenAI-compatible provider works
- temperature 0
- HTTP 429 / 5xx are retried by the SDK itself (config.HTTP_MAX_RETRIES)
- disk cache in config.CACHE_DIR: the same request is never sent twice. The cache,
  not temperature 0, is what makes runs reproducible.
- settings come from .env (names in config.py, see .env.example)
- never called in tests: tests pass a fake LlmCall instead

Open decisions:
    DECIDE: provider and model
    DECIDE: ask the API for JSON output (response_format), if the provider supports it?
"""

from openai import OpenAI


def call_llm(messages: list[dict]) -> str:
    """Send one chat request and return the answer text. Has the type llm/models.LlmCall.

    messages: [{"role": "system" | "user" | "assistant", "content": "..."}, ...]

    TODO:
    - read the model name from the environment (config.ENV_MODEL)
    - key = cache_key(model, messages); return load_cached(key) if there is an answer
    - otherwise: make_client(), request with temperature 0, save_cached(key, answer)
    """
    pass


def make_client() -> OpenAI:
    """Create the client from the settings in .env.

    TODO: API key and base URL from the environment, max_retries=config.HTTP_MAX_RETRIES;
    raise ConfigError (llm/errors.py) if the key or the model name is missing.
    """
    pass


def cache_key(model: str, messages: list[dict]) -> str:
    """Stable hash (e.g. sha256) of model + messages, used as the cache file name.

    TODO: json.dumps(..., sort_keys=True) so equal requests give equal keys.
    """
    pass


def load_cached(key: str) -> str | None:
    """Return the cached answer for key, or None.

    TODO: read <CACHE_DIR>/<key>.json if it exists.
    """
    pass


def save_cached(key: str, answer: str) -> None:
    """Store the answer for key.

    TODO: write <CACHE_DIR>/<key>.json (create the folder if needed).
    """
    pass
