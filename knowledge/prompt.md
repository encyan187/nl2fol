<!--
knowledge/prompt.md: system prompt + few-shot examples for the LLM.
Owner: Person B · Stage (c)

This comment block is for us: nl2fol/llm/prompting.py removes it and puts the
vocabulary in at the {vocabulary} placeholder.

DECIDE: final wording
DECIDE: number of few-shot examples (they should cover a rule, a negated rule,
        a sentence that is not a rule, and an UNSUPPORTED sentence)
DECIDE: how exceptions ("... are exempt") are handled; this changes the instructions
DECIDE: how "should" is read. Proposed: binding, it counts as "must"; the wording
        below already says so
-->

# Task

TODO: explain the task: read one section of a procurement policy, find the sentences that are rules, translate each into first-order logic. The whole section is context (e.g. "The same applies to ...", or a term defined earlier in the section), but each quote is the sentence that states the rule.

# What counts as a rule

Draft wording (TODO: final wording):
- A rule says what must, should, may, must not or need not be done for a purchase or contract. It can also say so without such a word: "Suppliers that store company data need the approval of the IT department."
- Not a rule: descriptions, definitions, explanations, background information and contact details, e.g. "The IT department has twelve employees." Leave these sentences out completely. Do not mark them UNSUPPORTED.
- UNSUPPORTED is only for sentences that are rules but cannot be expressed with the vocabulary.

# Vocabulary

{vocabulary}

# Using the vocabulary

Draft wording (TODO: final wording):
- Use only the symbols listed under Vocabulary, spelled exactly as listed. Never invent a symbol.
- One concept, one symbol: always use the same symbol for the same concept, in every rule and every section, even when the text uses different words for it ("micro-purchase" and "small purchase" are both SmallPurchase). Never use two different symbols for the same idea.
- Choose a symbol by its meaning, not by its name: the meaning is the definition.
- Thresholds are numbers: write value(x) > 100000, never a predicate for "large contract".
- Conclusions are obligations ("must"). "Should" is binding too: treat it exactly like "must". A conclusion ending in Allowed is a permission ("may").
- Do not drop details: if a sentence contains a condition or an obligation that no symbol covers, mark the whole sentence UNSUPPORTED instead of translating only part of it.

# Rule format

TODO: the rule shape, the allowed syntax, a few valid formulas. Only symbols from the vocabulary. Numbers as plain whole numbers (50,000 EUR → 50000), always on the right side of a comparison.

# Output format

TODO: JSON only, exactly this shape:
{"items": [{"type": "RULE", "quote": "...", "formula": "..."}, {"type": "UNSUPPORTED", "quote": "...", "reason": "..."}]}
- the quote is copied verbatim from the section
- sentences that are not rules are left out; no rules → {"items": []}
- a rule that cannot be expressed with the vocabulary → UNSUPPORTED; never invent symbols
- the reason names the missing concept in a few words, e.g. "no symbol for warranty period"

# Examples

TODO: few-shot examples (section → expected JSON).
