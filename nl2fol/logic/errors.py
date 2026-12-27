"""
logic/errors.py: exceptions raised by the logic package.

Owner: Max
"""


class FolError(Exception):
    """A formula is not valid (syntax or rule shape). Raised by logic/parser.py.

    llm/validate.py catches it and sends the message back to the LLM, so the
    message must say what is wrong and how to fix it.
    """


class VocabularyError(Exception):
    """knowledge/vocabulary.toml is wrong (missing section, wrong casing, duplicate or
    reserved name, bad axiom). Raised by logic/vocabulary.py.

    This is our mistake, not the LLM's: pipeline/cli.py stops with a clear message.
    """
