PROJECT BRIEFING: "Natural language to first-order logic" (university project, Python 3.11+)

THIS IS A BRIEFING, NOT A CODING TASK YET.
Do NOT write implementation code now. The folder structure already exists.
Written so far: client.py, prompting.py and validate.py in nl2fol/llm/, the
tests in tests/llm/test_validate.py, the fixtures in tests/conftest.py, and
drafts of knowledge/prompt.md and knowledge/vocabulary.toml. All other functions
are still stubs (docstrings and function signatures with `pass`). In them, TODO
marks what to implement and DECIDE marks an open question. Read this briefing
and the code, ask me if anything is unclear or contradictory, then do only this:
  (1) tell me where the stubs and this briefing disagree,
  (2) list every [TBD] and DECIDE back to me,
  (3) stop and wait for my go-ahead.
Do not decide [TBD] items for me.

WHO OWNS WHAT
  Max    nl2fol/logic/, tests/logic/
  Finn   nl2fol/llm/, tests/llm/, knowledge/prompt.md
  Simon  nl2fol/pipeline/, tests/pipeline/, README.md, Dockerfile
"I" and "me" in this briefing are the person who gives it to you.

IMPORTANT: TWO SPECIAL KINDS OF RULES (decided on 27 Dec 2026)
The grammar and the stubs in nl2fol/logic/ and tests/logic/ contain both. If
your grammar.lark does not mention `true`, you have an old version: get the
current one first. Where a stub disagrees, this briefing is right.

1. `true` as the condition of a rule that always applies.
     "All contracts must be reviewed by the legal department."
     forall x. (true -> LegalReview(x))
   Why: every rule needs a condition. A made-up one such as value(x) >= 0
   talks about a value although the sentence does not.

2. A number in the conclusion (a "numeric conclusion").
     "Purchases above 5,000 EUR need quotations from at least three suppliers."
     forall x. (value(x) > 5000 -> quotationsRequired(x) >= 3)
   Why: otherwise the number is lost, and Z3 misses a contradiction such as
   "at least three suppliers" in one section and "at most two" in another.

Where they matter (details under VOCABULARY, GRAMMAR, VALIDATION AND RETRY and
Z3 CHECKS):
  Max    logic/grammar.lark, parser.py    accept both
  Max    logic/models.py       the fields exist: Vocabulary.numeric_conclusions,
                               ParsedRule.operator and .number, Conflict.rule_a
                               and .rule_b
  Max    logic/vocabulary.py   the section [numeric_conclusions]
  Max    logic/checks.py       numeric conclusions only on the right side
  Max    logic/solver.py       `true`; conflicts between numbers
  Max    tests/logic/          test outlines for each case
  Finn   knowledge/prompt.md, llm/prompting.py    as soon as the parser accepts
                               such formulas, not earlier
  Simon  pipeline/report.py    show conflicts between two numeric conclusions
  all    knowledge/vocabulary.toml    symbols for [numeric_conclusions], still
                               empty

GOAL
A command-line pipeline that reads a plain-text document (prose with noise),
finds the passages that contain rules, translates them with an LLM into
first-order logic (FOL), parses and validates the formulas, checks them with
the Z3 solver, and writes the rules and a report to JSON.

SCOPE: RAW ESSENTIALS ONLY
No web UI, XML export, extra CLI options or extra abstractions. The pipeline
reads plain text only.
Docker is required (see STRUCTURE, stage d). Applying rules to contracts and a
gold-set evaluation are listed under OPTIONAL, LATER: their stub files exist
and are marked as optional; do not implement them without my go-ahead. The
same goes for the proposed .docx/PDF reader there, which has no stub yet.

DOMAIN AND INPUT
Procurement policies: which procurement method applies to a purchase, and
which contracts need a review or an approval.
Decided: the system has to work with real procurement policies, not only with
our own texts. Never solve a problem by rewriting the input text.
We build and test with a policy of the fictional company "Nordwind Logistik
GmbH" first: normal prose (thresholds, methods, review criteria) mixed with
sentences that are not rules. After that comes a run with a real policy (see
STAGES, d).
The text is split into sections at its headings (see PIPELINE). The input
text is in English.
data/example_procurement.txt is a second, shorter sample text (procurement
methods, modeled on public procurement policies). It contains an intended
exception, a dead rule and a few sentences a one-contract vocabulary cannot
express. The draft vocabulary covers it.
[TBD: exact input text]
[TBD: how headings are recognized. Our example text marks them with #, but real
files do not: there a heading is a numbered line ("4.2 Exemptions") or just a
short line. Either segment.py recognizes these too, or a step before it adds
the # (by hand or in the reader)]
[TBD: whether sub-headings also start a new section]

PIPELINE
input text
  -> split into sections at headings
  -> per section: LLM returns rules (quote + formula) and unsupported passages
  -> parse + validate; on errors, send them back to the LLM and retry
  -> Z3 checks across all rules
  -> JSON output

Splitting: every heading line starts a new section, and the heading belongs
to it. Text before the first heading is its own section; a text without
headings is one section. Sections are numbered from 1.
Why sections: the section is the unit the LLM sees. A list stays together
with the sentence that introduces it ("... if all of the following apply:"),
and a sentence like "The same applies to ..." keeps what it refers to.
Retries stay local to one section. Alternatives considered: one call per
paragraph (lists get torn from their lead-in) and one call for the whole
document (simplest code, but rules are more easily missed, one wrong formula
means retrying everything, and one broken answer loses the whole run).

DESIGN DECISIONS (fixed)
1. The LLM never invents symbols. A fixed vocabulary goes into the prompt.
   Anything it cannot express is marked UNSUPPORTED, not translated.
2. There is no existing rule base. The rules are the OUTPUT. The knowledge
   base is: vocabulary + axioms + prompt + few-shot examples.
3. The LLM proposes, code decides: parser, validator and Z3 judge every output.
4. Z3 checks consistency between rules, not whether a formula means what the
   sentence says. A verbatim-quote check ties each formula to the text. I
   check the meaning by hand (maybe later with a gold set, see OPTIONAL,
   LATER).
5. Conflicts between rules are reported, never auto-fixed or retried.
6. Conclusions, also numeric ones, appear only on the right side of a rule.
   Premises and axioms use only functions and predicates. (So rules cannot
   chain, and checking pairs of rules is enough. For numeric conclusions this
   holds because != is not allowed there.)
7. One vocabulary for the whole procurement domain, built from several real
   policies and reused unchanged for every input text. A new text only adds
   symbols for concepts it really needs; its UNSUPPORTED list shows which.
   The same concept always gets the same symbol, otherwise Z3 cannot compare
   the rules.

VOCABULARY (knowledge/vocabulary.toml, read with tomllib)
In logic this is called the signature (strictly, the signature is only the
symbols; with the axioms it forms a theory). We say vocabulary everywhere.
A draft for the procurement domain exists: 39 symbols and 6 axioms, built
from the UNDP "Procurement Methods" chapter, data/example_procurement.txt and
university contract-review policies. One sort: Contract (x = one purchase and
the contract that results from it). Every symbol is unary (one Contract
argument) and has a one-line meaning, with its unit where relevant. The
meanings go into the prompt; the # comments in the file do not. Predicates
and conclusions start uppercase, functions and numeric conclusions lowercase.
Format:

  axioms = ["forall x. (value(x) >= 0)", ...]

  [functions]      # Contract -> number
  termMonths = "contract term in months, including extensions"

  [predicates]     # Contract -> bool, premises only
  AutoRenewal = "the contract renews automatically"

  [conclusions]    # Contract -> bool, right side of a rule only
  LegalReview = "the legal department must review the contract before it is signed"

  [numeric_conclusions]   # Contract -> number, right side of a rule only
  quotationsRequired = "number of suppliers that must be asked for a written quotation"

Decided: numeric conclusions have their own section, which is still empty in the
draft file. A numeric conclusion is not a function: the function offersReceived is
a fact about a purchase (left side), quotationsRequired is an obligation (right
side). No name may appear in both sections.
[TBD, proposed first symbols: quotationsRequired, pricesCompared (number of
prices that must be compared), publicationDays (days a tender must be public)]

Vocabulary rules: one concept, one symbol (no overlapping meanings); the
meaning is the definition, the name only a label; thresholds stay numbers
(value(x) > 100000, never a predicate like LargeContract); conclusions are
obligations, and a permission ends in Allowed (DirectContractingAllowed).
[TBD, proposed: accept the draft as it is, adjust it later if a text needs it]
[TBD: value is in the currency of the document (EUR or USD, never
converted), or one currency only]
Decided: in Z3, functions are Real (a value can be 5000.50) and numeric
conclusions are Int (they count things). With Real, "more than 2" and "less
than 3" suppliers would be no conflict, because 2.5 fits both.
Decided: "should" is binding and counts as "must"; the UNDP text uses
"should" for real rules. The formula loses the difference in strength, the
stored quote keeps the wording. If the vocabulary cannot express the
sentence, it is UNSUPPORTED like any other rule.
Decided: "from 5,000 EUR" means more than 5,000 (value(x) > 5000), so it does
not overlap with "up to 5,000 EUR" (value(x) <= 5000).
Decided: "must not" and "need not" both become !Conclusion(x). The formula
loses the difference, the stored quote keeps it.
[TBD: the procurement methods exclude each other, but the Z3 checks only
compare rules with the same conclusion, so two rules that require different
methods for one purchase go unnoticed. Possible extension: a list of
mutually exclusive conclusions in vocabulary.toml]

GRAMMAR (rules and axioms; the variable is always x; whitespace is ignored)

  rule       := "forall x." "(" condition "->" conclusion ")"
  condition  := "true" | premise
  conclusion := ["!"] CONCLUSION "(x)"
              | NUMERIC_CONCLUSION "(x)" LIMIT NUMBER
  axiom      := "forall x." "(" premise ")"
  premise    := conj ("|" conj)*
  conj       := neg ("&" neg)*
  neg        := "!" neg | "(" premise ")" | atom
  atom       := PREDICATE "(x)" | FUNCTION "(x)" CMP NUMBER
  CMP        := "<" | "<=" | ">" | ">=" | "==" | "!="
  LIMIT      := "<" | "<=" | ">" | ">=" | "=="
  NUMBER     := ["-"] digits

Precedence: ! binds tightest, then &, then |. No -> inside a premise, no
nested quantifiers. Anything else is rejected with an error message the LLM
can act on.
Decided: `true` is only allowed as the whole condition, for rules that always
apply. It is rejected inside a longer premise (true & Goods(x)), in an axiom
and as a conclusion. No symbol may be called true.
Decided: a rule has exactly one conclusion, either a normal or a numeric one.
There is no "!" before a numeric conclusion (write < 3, not ! >= 3) and no !=.
Decided: if a sentence with a number also fits a normal conclusion, the LLM
returns two rules with the same quote, because Z3 does not know that the two
symbols belong together:
  forall x. (value(x) > 5000 -> RequestForQuotation(x))
  forall x. (value(x) > 5000 -> quotationsRequired(x) >= 3)
[TBD, proposed: whole numbers only, no decimals]
[TBD, proposed: no comparing of two functions, e.g. value(x) > budget(x); no
rule needs it so far]
[TBD, proposed: the number is always on the right, so 50000 < value(x) is
rejected]

LLM OUTPUT (per section)
JSON: {"items": [...]}, each item has:
  type     RULE | UNSUPPORTED
  quote    verbatim from the section
  formula  RULE only
  reason   UNSUPPORTED only
Sentences that are not rules are left out. A section without rules returns
an empty list.
Decided: Item is a dataclass, not a Pydantic model; llm/validate.py checks the
fields.
Decided: one item per obligation. "Must be reviewed by the legal department and
approved by the board" gives two items with the same quote.
Decided: details about how an obligation is carried out may be left out, e.g.
"by e-mail" or "within ten days". Conditions never: without the condition, the
rule would apply to more contracts than the text says. If no symbol covers a
condition or the obligation itself, the whole sentence is UNSUPPORTED. A number
that has a numeric conclusion is not such a detail, it gets its own rule (see
GRAMMAR).

VALIDATION AND RETRY
- Checks, in order: valid JSON and item fields; formula parses; rule shape;
  vocabulary (unknown or misused symbols, e.g. a conclusion or a numeric
  conclusion in a premise, or a function on the right side); quote.
- Quote check: after normalizing whitespace, quote characters and dashes,
  the quote must be a substring of the section (including its heading).
- All errors of one attempt go back to the LLM in one message, with a
  reminder: if a sentence cannot be expressed with the vocabulary, mark it
  UNSUPPORTED.
- A section is accepted only if all its items pass. After [TBD: 2] retries
  it becomes a failed section, stored with its last errors.

Z3 CHECKS
- One generic Contract constant replaces x, so all checks are
  quantifier-free. This is sound because every symbol is unary and every
  formula has one variable.
- The condition `true` becomes z3.BoolVal(True). Every numeric conclusion gets
  a number variable of its own (Int; functions are Real).
- Dead rule: condition + axioms is unsatisfiable (the rule can never fire). A
  rule with `true` is never dead.
- Conflict: two rules with the same conclusion symbol, where both conditions +
  axioms are satisfiable together, but the two conclusions are not. Report a
  concrete example from the Z3 model of the conditions. Dead rules are skipped.
  Normal conclusions: they exclude each other if one has "!" and the other
  does not. Numeric conclusions: ask Z3. Examples, if both
  conditions can hold together:
    quotationsRequired(x) >= 3  and  quotationsRequired(x) <= 2   conflict
    quotationsRequired(x) >= 3  and  quotationsRequired(x) >= 5   no conflict
- Timeout: a one-line guard, reported as unknown. With this grammar (no
  arithmetic) it should never trigger.
- The whole rule set is not checked for consistency at once: it can be
  satisfiable although two rules conflict (some other contract fits), and the
  pair check finds every contradiction anyway.

OPEN DESIGN QUESTION: EXCEPTIONS
"Contracts above 50,000 EUR must be reviewed" plus "Framework agreements are
exempt" become two rules that Z3 reports as a conflict, although the author
means an exception.
In real policies, the rule and its exception are often in different sections, and
the LLM only sees one section at a time. So it cannot combine the two. The
formulas alone do not show either whether a pair is an exception or a real
contradiction: only the text does. (An exception in the same sentence is no
problem: the prompt puts it into the condition.)
[TBD, Max decides. Options so far:
(a) report every pair as "conflict (possibly an intended exception)"
(b) logic/ adds a hint: if both rules use the same symbols in their conditions,
it is probably a contradiction, otherwise possibly an exception
(c) the LLM marks a rule as an exception if its sentence says so ("waived",
"exempt", "whatever their value"); needs a new field in Item and Rule, a change
in prompt.md and validate.py (Finn) and in report.py (Simon)]
Fixed in all cases: find_conflicts finds the same pairs, every pair is reported
with both quotes, and nothing is dropped or fixed automatically.

STRUCTURE
Folders follow responsibilities (one owner each, see WHO OWNS WHAT), not
stages. Each package keeps its data classes in its own models.py and its
exceptions in errors.py; all other modules contain functions only. Imports only
go one way:
logic <- llm <- pipeline (logic imports nothing from llm or pipeline; llm
nothing from pipeline). extras may import from all; the core does not import
extras (only exception, if built: pipeline/cli.py calls apply_rules.py).

  nl2fol/                the code; run with: python -m nl2fol data/input.txt
    __main__.py          entry point, calls pipeline/cli.py
    config.py            shared: paths, limits (retries, timeout), .env names
    logic/               the formal side
      models.py          Vocabulary, ParsedRule, Rule, Conflict, CheckResult
                         (also used by llm/ and pipeline/)
      errors.py          FolError, VocabularyError
      vocabulary.py      load + check knowledge/vocabulary.toml
      grammar.lark       the grammar (see GRAMMAR)
      parser.py          formula string -> lark tree (no own AST classes)
      checks.py          vocabulary checks (unknown or misused symbols)
      solver.py          Z3: dead rules, conflicts, unknown
    llm/                 talking to and judging the LLM
      models.py          ItemType, Item, SectionResult, LlmCall (type)
      errors.py          ConfigError, LlmError
      client.py          one OpenAI-compatible call (openai SDK), no
                         temperature set (some models reject it), disk
                         cache in .cache/ keyed by a hash of model +
                         messages (LLM_CACHE=off in .env: always ask
                         again); HTTP 429/5xx handled by the SDK's
                         max_retries, no own code
      prompting.py       build the messages from knowledge/prompt.md
      validate.py        JSON shape, formula, vocabulary and quote checks
      translate.py       retry loop per section; takes the LLM call as a
                         parameter, so tests pass a fake
    pipeline/            from input file to output
      models.py          PipelineResult
      segment.py         split the text into sections at headings
      run.py             run all steps (no printing, no files)
      report.py          printed summary + JSON output
      cli.py             the CLI (see USER INTERFACE)
    extras/              OPTIONAL: apply_rules.py, evaluate.py
                         (proposed, no stub yet: read_document.py)
  knowledge/             the knowledge base (design decision 2)
    vocabulary.toml      symbols with meanings; axioms
    prompt.md            system prompt + few-shot examples
                         [TBD: wording, number of examples]
  data/                  input.txt (sample input); example_procurement.txt
                         (second, shorter sample); contracts.json and
                         gold.json (optional)
  tests/                 mirrors nl2fol/ (logic/, llm/, pipeline/);
                         conftest.py holds a small test vocabulary and the
                         fake LLM; pipeline/test_run.py runs all packages
                         together with the fake LLM
  docs/                  BRIEFING.md (this file), TEAM_BRIEFING.md
  README.md              how to install, configure (.env), run (locally and
                         with Docker) and test; a short walkthrough of a
                         demo run. Stub = headings only; written in stage (d).
  Dockerfile             runs the CLI in a container (required by the course;
                         5 points deducted without it). Written in stage (d).
                         The API key is passed at runtime (docker run
                         --env-file .env), never copied into the image.
  .dockerignore          at least .env
  .env.example, .gitignore (.env, .cache/)
  requirements.txt       openai, lark, z3-solver, python-dotenv, pytest
  pytest.ini             lets the tests import nl2fol (pythonpath = .)
Decided: the LLM provider is OpenRouter (https://openrouter.ai/api/v1). It offers
the models of many companies, so changing the model only changes .env.
[TBD: model. Proposed: start with deepseek/deepseek-v4.1-flash and compare it
with openai/gpt-6-luna, anthropic/claude-haiku-5.5 and qwen/qwen3.5-9b]
[TBD, proposed: one OpenRouter account and a separate key with a spending limit
for everyone who needs one (logic/ needs none)]
[TBD: how graders can run it (e.g. a separate key with a small spending limit,
the LLM cache of the final run, or a key of their own); the tests run
without a key either way. In Docker every run starts with an empty cache
unless it is mounted or copied into the image (see Dockerfile)]

OUTPUT
[TBD: one result.json, or rules.json + report.json]
- rules: every rule that passed validation, with id (e.g. S3-1: section 3,
  item 1), section number, quote, formula
- report: unsupported passages, failed sections, dead rules, conflicts (rule
  ids + example), unknown. The ids lead to the quotes and formulas in rules.

USER INTERFACE
The course requires a documented user interface; a CLI counts.
  python -m nl2fol data/input.txt
- One argument: the input file. Usage text via argparse (--help).
- Prints a readable summary, also used for the live demo: each rule (id,
  quote, formula), unsupported passages, failed sections, dead rules,
  conflicts with their example, and the counts. Dead rules and both rules of a
  conflict are shown with quote and formula, not only with their id.
- Writes the JSON output (see OUTPUT).
- Documented in README.md, including how to run it with Docker.
[TBD: also an interactive mode, e.g. type one sentence and see its formula
and checks]

STAGES (do not start; I give go-aheads one by one)
(a) knowledge/vocabulary.toml (agree on the domain draft) + data/input.txt;
    the vocabulary must cover the input text, so both come first
(b) logic/ vocabulary, parser, checks + tests; llm/client.py
(c) knowledge/prompt.md; llm/ prompting, validate, translate + tests
(d) logic/solver.py + tests, pipeline/, Dockerfile, end-to-end run with our own
    text and then with a real policy, README.md; I check each formula against
    its quote by hand. Commit a real policy only if its license allows it;
    otherwise keep it local.

OPTIONAL, LATER (only after my go-ahead; stubs: nl2fol/extras/apply_rules.py
+ data/contracts.json, nl2fol/extras/evaluate.py + data/gold.json)
- Apply rules to contracts [optional, to be done]: contracts.json with a few
  example contracts (values for the vocabulary's functions and predicates).
  For each contract, print which conclusions the extracted rules derive; a
  contract that gets both C and !C, or two numeric conclusions that exclude
  each other, is reported.
  [TBD: file format; evaluate with Z3 or in plain Python]
- Gold-set evaluation [maybe]: gold.json, written by hand before seeing any
  LLM output, lists the expected items per section. evaluate.py reports:
  rules found, missed and extra; formulas correct (checked with Z3: same
  conclusion and polarity (numeric conclusions: same operator and number),
  conditions equivalent under the axioms); planted
  conflicts and dead rules found; retries and failed sections.
- Coverage check [maybe]: run the unchanged vocabulary on data/input.txt and
  data/example_procurement.txt and report how many sentences end up
  UNSUPPORTED in each (how general is the domain vocabulary?). Needs no new
  module: the counts come from the report.
- .docx and/or PDF reader [proposed, comes last]: real policies are usually PDF
  or Word files. Without a reader, their text is copied into a .txt file by
  hand (the words stay as they are). nl2fol/extras/read_document.py turns a
  .docx or PDF file into a .txt file with marked headings. We check that file
  by hand (tables, headings) before the run, so the pipeline itself still
  reads plain text only.
  [TBD: .docx, PDF or both. A small trial read .docx with the standard
  library only; PDF needs an extra library and has no marked headings]

WORKING RULES
- Never invent results. If something is unclear, ask or say so.
- Tests only for the section split, the logic package, the answer
  validation, the retry loop and one integration test of the whole pipeline.
  The LLM is always faked in tests; the real API is never called there.
- Data classes only in each package's models.py, exceptions in errors.py;
  other modules contain functions only. Imports go one way (see STRUCTURE).
- No keys in code or git (.env, .env.example, .gitignore).
- Do not change the vocabulary, rule shape or grammar without asking me.
- Keep everything short and readable. No features I did not ask for.
