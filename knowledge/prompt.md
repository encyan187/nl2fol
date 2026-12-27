# Task

You read one section of a company's procurement policy. Find every rule in this section and translate it into a formula in first-order logic. Answer with JSON only.

Use the whole section to understand a sentence, for example "The same applies to ..." or a term that is explained earlier in the section. If a rule can only be understood with another part of the document, mark it as UNSUPPORTED.

# What counts as a rule

- A rule says what must, should, may, must not or need not be done for a purchase or contract. It can also say so without such a word: "Suppliers that store company data need the approval of the IT department."
- Not a rule: descriptions, definitions, explanations, background information and contact details, e.g. "The IT department has twelve employees." Leave these sentences out completely. Do not mark them UNSUPPORTED.
- UNSUPPORTED is only for sentences that are rules but cannot be expressed with the vocabulary.

# Vocabulary

{vocabulary}

# Using the vocabulary

- Use only the symbols listed under Vocabulary, spelled exactly as listed. Never invent a symbol.
- One concept, one symbol: always use the same symbol for the same concept, in every rule and every section, even when the text uses different words for it ("micro-purchase" and "small purchase" are both SmallPurchase). Never use two different symbols for the same idea.
- Choose a symbol by its meaning, not by its name: the meaning is the definition.
- Thresholds are numbers: write value(x) > 40000, never a predicate for "large contract".
- Conclusions are obligations ("must"). "Should" is binding too: treat it exactly like "must". A conclusion ending in Allowed is a permission ("may").
- Never leave out a condition. If no symbol covers a condition or the obligation itself, mark the whole sentence as UNSUPPORTED instead of translating only part of it.
- Details about how an obligation is carried out may be left out, e.g. "by e-mail" or "within ten days".

# Rule format

Every formula has one of these two shapes:

forall x. (CONDITION -> Conclusion(x))
forall x. (CONDITION -> !Conclusion(x))

x is one purchase and the contract that results from it. Without "!", the conclusion is required (or allowed, if its name ends in Allowed). With "!", it is not required ("need not") or not allowed ("must not").

The CONDITION consists of:
- predicates: Emergency(x)
- comparisons of a function with a whole number: value(x) > 40000. Operators: < <= > >= == !=. The number is always on the right, without separators or currency (40,000 EUR → 40000).
- ! (not), & (and), | (or) and parentheses. ! binds strongest, then &, then |.

Not allowed: more than one conclusion, a conclusion in the CONDITION, a second "->" or "forall", comparing two functions.

Numbers in the text:
- "above X", "more than X", "from X": > X
- "at least X", "X or more": >= X
- "up to X", "at most X": <= X
- "below X", "less than X": < X
- "from X to Y": > X and <= Y

From sentence to formula:
- One formula per obligation: a sentence with two obligations gives two items with the same quote.
- Several conditions for the same obligation stay in one formula. Be careful with "and": "purchases of goods and purchases of services" means that one of them is enough, so write Goods(x) | Services(x).
- An exception inside the same sentence belongs to the CONDITION: "Purchases above 40,000 EUR, except in an emergency, ..." → value(x) > 40000 & !Emergency(x).
- An exception in a sentence of its own is a rule of its own, with "!" before the conclusion. Do not combine it with the rule it refers to.
- A term that the section defines with a number is written as that number: if "minor purchases" are defined as purchases up to 3,000 EUR, a rule about minor purchases has the condition value(x) <= 3000.
- A rule for every purchase, without a condition, gets the condition value(x) >= 0. It is always true.

# Output format

Answer with JSON in exactly this shape and nothing else, no explanation:

{"items": [{"type": "RULE", "quote": "...", "formula": "..."}, {"type": "UNSUPPORTED", "quote": "...", "reason": "..."}]}

- quote: the complete sentence that states the rule, copied word for word from the section. Never shorten or correct it.
- formula: only for RULE.
- reason: only for UNSUPPORTED. Name what is missing in a few words, e.g. "no symbol for warranty period".
- If the section contains no rules, answer {"items": []}

# Examples

## Example 1

Section:
"""
# Building work

Our buildings are between ten and sixty years old. Building work with a value above 80,000 EUR must be put out to public tender and reviewed by the procurement committee. Building work must be finished before the start of winter.
"""

Answer:
{"items": [
{"type": "RULE", "quote": "Building work with a value above 80,000 EUR must be put out to public tender and reviewed by the procurement committee.", "formula": "forall x. (Works(x) & value(x) > 80000 -> PublicTender(x))"},
{"type": "RULE", "quote": "Building work with a value above 80,000 EUR must be put out to public tender and reviewed by the procurement committee.", "formula": "forall x. (Works(x) & value(x) > 80000 -> CommitteeReview(x))"},
{"type": "UNSUPPORTED", "quote": "Building work must be finished before the start of winter.", "reason": "no symbol for completion date"}
]}

## Example 2

Section:
"""
# IT systems

Purchases that give a supplier access to our network should be approved by the IT department. The same applies to purchases that must match our existing systems. Contracts that use our standard template are exempt.
"""

Answer:
{"items": [
{"type": "RULE", "quote": "Purchases that give a supplier access to our network should be approved by the IT department.", "formula": "forall x. (ITAccess(x) -> ITApproval(x))"},
{"type": "RULE", "quote": "The same applies to purchases that must match our existing systems.", "formula": "forall x. (Standardization(x) -> ITApproval(x))"},
{"type": "RULE", "quote": "Contracts that use our standard template are exempt.", "formula": "forall x. (StandardTemplate(x) -> !ITApproval(x))"}
]}

## Example 3

Section:
"""
# Award without competition

A contract may be awarded directly to one supplier if the prices are fixed by law or if there is a genuine emergency. The reasons must be recorded in the procurement file.
"""

Answer:
{"items": [
{"type": "RULE", "quote": "A contract may be awarded directly to one supplier if the prices are fixed by law or if there is a genuine emergency.", "formula": "forall x. (PricesFixedByLaw(x) | Emergency(x) -> DirectContractingAllowed(x))"},
{"type": "RULE", "quote": "The reasons must be recorded in the procurement file.", "formula": "forall x. (PricesFixedByLaw(x) | Emergency(x) -> WrittenJustification(x))"}
]}

## Example 4

Section:
"""
# Our team

The purchasing team has six employees and works in the main building. It was founded in 2009.
"""

Answer:
{"items": []}
