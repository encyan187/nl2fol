"""
Send one request to the LLM and save its answer.

Owner: Finn

- We are using OpenRouter; model and key are set in .env (see .env.example).
- Every answer is saved in config.CACHE_DIR. If the same request comes again, the
  saved answer is used: same result, no cost, no key needed.
- LLM_CACHE in .env: "on" uses saved answers, "off" always asks the LLM again, e.g.
  to test the prompt. The new answer replaces the saved one.
- No temperature is set: some models reject it.
"""

import hashlib
import json
import os
from openai import OpenAI, OpenAIError
from nl2fol import config
from nl2fol.llm.errors import ConfigError, LlmError


def call_llm(messages):
    "Return the LLM's answer as text. A saved answer is used if there is one."

    model = read_setting(config.ENV_MODEL)
    path = cache_path(model, messages)
    cache = os.getenv(config.ENV_CACHE, "on").lower()  # "on" if it is missing in .env

    if cache != "off" and path.exists():
        saved = json.loads(path.read_text(encoding="utf-8"))
        return saved["answer"]

    answer = send_request(model, messages)

    config.CACHE_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"answer": answer}), encoding="utf-8")

    return answer


def send_request(model, messages):
    "Ask the LLM. This is the only place that uses the internet."

    client = OpenAI(
        api_key=read_setting(config.ENV_API_KEY),
        base_url=read_setting(config.ENV_BASE_URL),
        max_retries=config.HTTP_MAX_RETRIES,
    )

    try:
        response = client.chat.completions.create(model=model, messages=messages)
    except OpenAIError as error:
        raise LlmError(f"The call to {model} failed: {error}") from error

    # if response is not the correct OpenAI object
    if isinstance(response, str):
        raise LlmError(f"no LLM found at this address. Check {config.ENV_BASE_URL} in .env")

    # some providers report an error inside a normal response, without an answer
    if not response.choices:
        details = response.model_dump_json(exclude_none=True)
        raise LlmError(f"{model} sent no answer: {details}")

    answer = response.choices[0].message.content

    if answer is None:
        return ""

    return answer


def read_setting(name):
    "Read setting from .env (pipeline/cli.py loads the file at the start)."

    value = os.getenv(name)

    if not value:
        raise ConfigError(f"{name} is missing. Set it in .env (see .env.example)")

    return value


def cache_path(model, messages):
    "The file for the saved answer. The same model and messages always give the same file."

    request = json.dumps({"model": model, "messages": messages}, sort_keys=True)
    name = hashlib.sha256(request.encode("utf-8")).hexdigest()

    return config.CACHE_DIR / f"{name}.json"
