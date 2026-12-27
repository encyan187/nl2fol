"""
pipeline/segment.py: split the input text into sections at its headings.

Owner: Simon · Stage (d)

A section is the unit the LLM sees (one translate call per section), so a list
stays together with the sentence that introduces it.

Open decisions:
    DECIDE: how headings are recognized. data/example_procurement.txt marks them with #,
            but real files do not: there a heading is a numbered line ("4.2 Exemptions")
            or just a short line. Recognize these too, or add the # before the run?
    DECIDE: do sub-headings (e.g. ##) also start a new section, or only top-level ones?
"""


def split_sections(text: str) -> list[str]:
    """Split the text into sections, in order (section number = position + 1).

    TODO:
    - every heading line (see is_heading) starts a new section; the heading
      stays at the top of its section
    - text before the first heading is its own section; a text without
      headings is one section
    - strip whitespace; drop sections that are empty or only a heading
    """
    pass


def is_heading(line: str) -> bool:
    """True if a line is a heading.

    TODO: after the DECIDE above.
    """
    pass
