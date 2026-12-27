"""
Build the messages sent to the LLM.

Owner: Finn

The prompt text itself (instructions + few-shot examples) is in knowledge/prompt.md.
Everything in that file is sent to the LLM.
"""


def load_prompt(path):
    "Read the prompt text from prompt.md."

    return path.read_text(encoding="utf-8")


def vocabulary_text(vocabulary):
    "Write the vocabulary as text: one line per symbol with its meaning, then the axioms."

    groups = {
        "Functions (a number, only left of the arrow)": vocabulary.functions,
        "Predicates (true or false, only left of the arrow)": vocabulary.predicates,
        "Conclusions (only right of the arrow)": vocabulary.conclusions,
    }
    lines = []

    for title, symbols in groups.items():
        lines.append(f"{title}:")

        for name, meaning in symbols.items():
            lines.append(f"- {name}(x): {meaning}")

        lines.append("")

    lines.append("Always true (background knowledge, do not return these as rules):")

    for axiom in vocabulary.axioms:
        lines.append(f"- {axiom}")

    return "\n".join(lines)


def build_messages(section, vocabulary, prompt):
    "The messages for the first attempt: the prompt with the vocabulary, then the section."

    # replace instead of format: the prompt contains JSON braces
    instructions = prompt.replace("{vocabulary}", vocabulary_text(vocabulary))

    return [
        {"role": "system", "content": instructions},
        {"role": "user", "content": section},
    ]


def retry_message(errors):
    "The message sent after a failed attempt: all errors and what to do about them."

    lines = ["Your answer has these errors:"]

    for error in errors:
        lines.append(f"- {error}")

    lines.append("")
    lines.append("Correct every error in this list.")
    lines.append("The formula must still mean the same as the quote.")
    lines.append("Do not use a symbol that only roughly fits: if the vocabulary cannot express")
    lines.append("the rule, mark it as UNSUPPORTED.")
    lines.append("Leave the correct items unchanged and send the complete JSON again.")

    return {"role": "user", "content": "\n".join(lines)}
