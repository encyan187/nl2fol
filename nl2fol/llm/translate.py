"""
llm/translate.py: translate one section, retrying with error messages.

Owner: Person B · Stage (c)

Flow: build_messages → llm_call → parse_response + validate_items
      → errors? send them back and call again (at most config.MAX_RETRIES retries)
      → accepted only if ALL items pass, otherwise the section fails

llm_call is a parameter, so tests pass a fake and never call the real API.
"""

from nl2fol.llm.models import Item, LlmCall, SectionResult
from nl2fol.logic.models import Rule, Vocabulary


def translate_section(number: int, section: str, vocabulary: Vocabulary,
                      prompt: str, llm_call: LlmCall) -> SectionResult:
    """Translate one section (including its heading).

    TODO:
    - attempt 1: prompting.build_messages, then llm_call
    - validate.parse_response + validate.validate_items
    - errors and retries left: append the answer (role "assistant") and
      prompting.retry_message(errors), then call again
    - all items pass: build_rules(...), keep the UNSUPPORTED items
    - out of retries: a failed SectionResult with the last errors
    - always record the number of attempts
    """
    pass


def build_rules(items: list[Item], number: int) -> list[Rule]:
    """Turn the accepted RULE items of section `number` into Rule objects.

    TODO: ids "S<number>-<k>" (e.g. S3-1); parsed with parser.parse_rule.
    """
    pass
