"""
Exceptions raised when required setting is missing, e.g. the API key in .env.

Owner: Finn
"""


class ConfigError(Exception):
    """A required setting is missing, e.g. the API key in .env. Raised by llm/client.py.

    pipeline/cli.py catches it and tells the user what to set.
    """
