"""
Exceptions of the llm package. pipeline/cli.py catches them and shows the message.

Owner: Finn
"""


class ConfigError(Exception):
    "A required setting is missing, e.g. the API key in .env. Raised by llm/client.py."


class LlmError(Exception):
    "The call to the LLM failed, e.g. wrong key, no internet, no credit. Raised by llm/client.py."
