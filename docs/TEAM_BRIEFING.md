# NL → FOL: Team Briefing

For the three of us who write the code. The full spec is in [BRIEFING.md](BRIEFING.md); every code file also starts with a short description of what it does.

BRIEFING.md is written as instructions for an AI coding assistant ("ask me", "wait for my go-ahead", "I check each formula"). Read "I" and "me" there as "we". If you give it to your own AI assistant, they mean you.

> **Important for Max:** the grammar has two special kinds of rules (decided on 27 December): `true` as a condition, and a number in the conclusion. The stubs in `nl2fol/logic/` and `tests/logic/` contain both. **If your `grammar.lark` doesn't mention `true`, you have an old version: get the current one first.** See "Max (logic)" in section 6; the exact rules are at the top of [BRIEFING.md](BRIEFING.md) and in its section GRAMMAR.

## 1. What we build

A command-line tool that reads a company policy written in English prose, finds the sentences that are rules, has an LLM translate them into first-order logic, checks every formula in our own code, finds conflicts between the rules with the Z3 solver, and writes everything to JSON.

Domain: procurement policies, i.e. which procurement method applies and which contracts need a review or approval. Our main input is the policy of the fictional company "Nordwind Logistik GmbH".

```
"Contracts above 50,000 EUR that renew automatically must be reviewed by the legal department."
→ forall x. (value(x) > 50000 & AutoRenewal(x) -> LegalReview(x))
```

## 2. Key ideas

- **Section by section.** The text is split at its headings, and each section goes to the LLM as one unit. A list stays together with the sentence that introduces it, and a retry only repeats one section.
- **One fixed vocabulary for the whole domain.** The LLM may only use the symbols in `knowledge/vocabulary.toml` (in logic this is called the signature): a draft with 39 procurement symbols (e.g. `value`, `AutoRenewal`, `LegalReview`), reused for every input text. The same concept always gets the same symbol, otherwise Z3 can't compare the rules. A sentence the vocabulary can't express is marked UNSUPPORTED, never forced into a formula.
- **The LLM proposes, code decides.** Our parser, our checks and Z3 judge every formula. Invalid answers go back to the LLM with the error messages (a few retries).
- **Quote check.** Every formula comes with a verbatim quote from the text; code checks that the quote really is there.
- **One rule shape.** `forall x. (condition -> conclusion)`. The condition is a premise such as `value(x) > 50000`, or `true` for a rule that always applies. The conclusion is `LegalReview(x)`, `!LegalReview(x)` or a number such as `quotationsRequired(x) >= 3`. Every symbol takes one contract.
- **Z3 checks.** Dead rules (can never apply) and conflicts (same conclusion symbol, both can apply to the same contract, but the two conclusions exclude each other), with a concrete example. Conflicts are reported, never fixed.
- **Knowledge base** = vocabulary + axioms + prompt + examples, all in `knowledge/`. The extracted rules are the output.

## 3. Interface

```bash
python -m nl2fol data/input.txt
```

Prints every rule, the unsupported passages, failed sections, dead rules, conflicts and counts, and writes the JSON. The same command runs in Docker. It is documented in `README.md` (the course requires a documented interface; a CLI counts).

## 4. Scope

- **Required:** the pipeline, the CLI, tests, README, Docker (5 points deducted without it).
- **It has to work with real policies**, not only with our own texts. So we never solve a problem by rewriting the input text, and a run with a real policy is part of the project.
- **Optional, only if we agree:**
  - apply the rules to example contracts (`extras/apply_rules.py`)
  - maybe a gold-set evaluation (`extras/evaluate.py`)
  - *proposed:* a reader that turns a `.docx` and/or PDF file into a text file (`extras/read_document.py`, no stub yet)
- **Not in scope:** web UI, extra CLI options.

**Order:** first we get the whole pipeline working with our own `data/input.txt`, then with a real policy. The reader comes last, if there is time left.

**Real policy.** Without the reader, we copy its text into a `.txt` file by hand; the words stay as they are. How its headings are recognized is still open (section 9). Two candidates:

- [Homes England](https://www.gov.uk/government/publications/procurement-at-homes-england/homes-england-procurement-policy-accessible-version) (UK government agency, about 2,000 words): may go into our repository, because it is under the Open Government Licence. We have to name the source.
- [Northumbrian Water](https://www.nwg.co.uk/globalassets/corporate/supply-chain-pdfs/procurement-policy-apr-22.pdf) (a real company, PDF, 14 pages): we found no license, so use it only locally and don't commit it.

**Reader (proposed).** Most real policies we found are PDFs or web pages, not Word files. `.docx` is easy to read (a small trial worked without an extra library), but the tables need checking. PDF needs an extra library, and its headings aren't marked.

## 5. Project structure

```
nl2fol/                  the code
  __main__.py            main entry point: python -m nl2fol
  config.py              shared: paths, limits, .env names etc.
  logic/      → Max      the formal side
  llm/        → Finn     talking to and judging the LLM
  pipeline/   → Simon    from input file to output
  extras/                optional modules
knowledge/               vocabulary.toml, prompt.md (our knowledge base)
data/                    input.txt, example_procurement.txt (+ optional contracts.json, gold.json)
tests/                   logic/, llm/, pipeline/ (mirrors nl2fol/) + conftest.py
docs/                    BRIEFING.md, TEAM_BRIEFING.md
README.md  Dockerfile  requirements.txt  .env.example  pytest.ini
```

Three rules keep it simple:

1. **Each package has its own `models.py`** for its data classes (only data, no logic) and, where needed, an `errors.py` for its exceptions. All other modules contain functions only.
2. **Imports only go one way:** `logic ← llm ← pipeline`. `logic/` imports nothing from the other two, `llm/` may import from `logic/`, `pipeline/` from both. This prevents circular imports.
3. **Finn and Simon use the classes in `logic/models.py` too**, e.g. `Rule`, `Vocabulary` and `Conflict`. Changing them needs a heads-up to everyone.

### One run, step by step

```
pipeline/cli.py          reads the command line, loads .env, vocabulary and prompt
pipeline/run.py          runs the steps below, returns a PipelineResult
├─ pipeline/segment.py     splits the text into sections (at headings)
├─ llm/translate.py        per section: the retry loop
│  ├─ llm/prompting.py       builds the messages (prompt + vocabulary + section)
│  ├─ llm/client.py          calls the LLM (answers are cached on disk)
│  └─ llm/validate.py        checks the answer: JSON, formula, vocabulary, quote
│     ├─ logic/parser.py       formula → tree (grammar in logic/grammar.lark)
│     └─ logic/checks.py       symbols match the vocabulary
└─ logic/solver.py         Z3 over all rules: dead rules, conflicts
pipeline/report.py       prints the summary, writes the JSON
```

`logic/vocabulary.py` loads and checks the vocabulary at the start.

### Data classes and errors

| File | Contains |
| --- | --- |
| `logic/models.py` | `Vocabulary` (symbols, meanings, axioms), `ParsedRule`, `Rule`, `Conflict`, `CheckResult` |
| `logic/errors.py` | `FolError` (invalid formula → sent back to the LLM), `VocabularyError` (our vocabulary file is broken → stop) |
| `llm/models.py` | `Item` + `ItemType` (one entry of the LLM answer), `SectionResult`, `LlmCall` (type of the LLM call) |
| `llm/errors.py` | `ConfigError` (e.g. API key missing → stop with a message), `LlmError` (the LLM call failed, e.g. wrong key or no internet → stop with a message) |
| `pipeline/models.py` | `PipelineResult` (everything one run produces) |

## 6. Work split

| Person                           | Owns                                                             | Notes                                                                            |
| -------------------------------- | ---------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| **Max: Logic**                   | `nl2fol/logic/`, `tests/logic/`                                  | Can start right away with hand-written formulas; no LLM needed                   |
| **Finn: LLM**                    | `nl2fol/llm/`, `knowledge/prompt.md`, `tests/llm/`               | Tests use the fake LLM from `conftest.py`; the real API is never called in tests |
| **Simon: Pipeline and delivery** | `nl2fol/pipeline/`, `tests/pipeline/`, `README.md`, `Dockerfile` | Builds the CLI with fake data until Max and Finn are done; owns the integration test |
| optional (?)                     | `extras/apply_rules.py` → Simon, `extras/evaluate.py` → Max      | Only if we decide to build them                                                  |


Shared, changed only together: `config.py`, `knowledge/vocabulary.toml`, `data/input.txt`, `tests/conftest.py`.

**First meeting (together):**

1. Agree on the draft `knowledge/vocabulary.toml` and write `data/input.txt`.
2. Settle the "decide together" list (section 9).
3. Go through the three `models.py` files: they are the contract between us.

**Then in parallel**, each in their own package.

**At the end (together):** full run on `data/input.txt` (also in Docker) and on a real policy, check every formula against its quote by hand, write the README walkthrough, prepare the live demo.

### What to look out for

**Max (logic):**

- **Suggested order**, each step with its tests:
  1. `grammar.lark` and `parser.py`
  2. `checks.py`
  3. `vocabulary.py` (uses the parser and the checks for the axioms)
  4. `solver.py`

  Steps 1 and 2 come first because the retry loop in `llm/` calls `parse_rule` and `check_vocabulary`. Finn tests with stand-ins until they exist, so keep their names, parameters and return types as in the stubs.
- **No open decision blocks you.** Where one of your stubs says DECIDE, it also says what we propose or how to start. Build it like that; if we decide otherwise, it's a small change.
- **The grammar has two special kinds of rules** (decided):

  | | `true` as a condition | Number in the conclusion |
  | --- | --- | --- |
  | Sentence | "All contracts must be reviewed by the legal department." | "Purchases above 5,000 EUR need quotations from at least three suppliers." |
  | Formula | `forall x. (true -> LegalReview(x))` | `forall x. (value(x) > 5000 -> quotationsRequired(x) >= 3)` |
  | Why | every rule needs a condition, and this sentence has none | without the number, Z3 misses contradictions such as "at least three" and "at most two" |
  | Limits | only as the whole condition, not in axioms | no `!` in front, no `!=` |

  What this means for your files:
  - `grammar.lark`, `parser.py`: accept both.
  - `models.py`: the fields are there. `ParsedRule` has `operator` and `number` (both `None` for a normal conclusion), `Vocabulary` has `numeric_conclusions`.
  - `vocabulary.py`, `checks.py`: the section `[numeric_conclusions]` in `vocabulary.toml`. These names are lowercase and only allowed on the right side, always with a number.
  - `solver.py`: two rules are a conflict if both conditions can hold together, but the two conclusions can't. `>= 3` and `<= 2` are a conflict, `>= 3` and `>= 5` are not. Functions are Real, numeric conclusions are Int.
- **Keep the rest of the grammar small** (proposed, see section 9): whole numbers only, the number always on the right, no comparing of two functions. Reject everything else. The checks don't know units, so a looser grammar would accept nonsense like `value(x) > termMonths(x)`.
- **You decide how we handle exceptions to a rule.** "Purchases above 100,000 EUR must be put out to public tender" and "Orders under a framework agreement do not need a public tender" are a conflict for Z3, although the second one is only an exception. In real policies, the two are often in different sections. Good to know:
  - The LLM sees one section at a time, so it can't combine the two rules. The formulas don't show the difference either; only the text does.
  - Options so far: (a) report every pair as "conflict (possibly an intended exception)". (b) Your code adds a hint: if both conditions use the same symbols, it's probably a contradiction, otherwise possibly an exception. (c) The LLM marks a rule as an exception if its sentence says so ("waived", "exempt"). Other ideas are welcome.
  - Fixed: every pair is reported with both quotes, and nothing is dropped or fixed automatically. `find_conflicts` finds the same pairs in all three cases, so you can build it first and decide later.
  - Tell Finn and Simon what you decide: (c) also changes the prompt, `validate.py` and `Rule`, and the report has to fit.
- **Your error messages go back to the LLM**, so say how to fix the mistake. A likely one is a thousands separator: for `7,500`, say "write numbers without separators: 7500".

**Simon (pipeline and delivery):**

- **Always show the quote next to the formula**, also for dead rules and for both rules of a conflict, not only their ids. "Should" and "must" give the same formula (see section 9), so only the quote shows the difference.
- **A conflict can also be about numbers** ("at least three" and "at most two"), not only about `LegalReview(x)` and `!LegalReview(x)`. The report must be able to show both. `Conflict` has the fields `rule_a`, `rule_b` and `example`.
- **You don't have to wait for the LLM part.** Start with hand-made `SectionResult` objects. Once `translate_section` works, pass a fake LLM to `run_pipeline` instead of `client.call_llm`: `fake_llm([answer1, answer2])` returns the prepared answers in order, one per section plus one per retry.
- **Settle how headings are recognized before writing `segment.py`.** It is still open (section 9) and decides what the LLM sees. Real files don't mark headings with `#` like our example text.

**Everyone:**

- **Two shared fixtures are ready in `tests/conftest.py`:** `sample_vocabulary` and `fake_llm`. Use them as parameters of a test; no import needed. Tests don't use `knowledge/vocabulary.toml` or the policy texts in `data/`, because those change.
- **Passing tests mean the code works, not that the translations are right.** That needs real runs, checked by hand or against the gold set.
- **Don't use `git add .`** Editors create folders such as `.idea/` that don't belong in the repository. Add the files you changed by name.

## 7. Setup

Python 3.11 or newer (we use `tomllib` and `StrEnum`).

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then fill in the API key and model
pytest                           # tests that are only outlines are skipped
python -m nl2fol data/input.txt  # works once the code is implemented
```

## 8. Working with the stubs

- Every file starts with what it does, its owner and its stage.
- **Stages (a)–(d) are not a waiting order.** They say what must exist before a real end-to-end run works. We all start in parallel on day one, using hand-written formulas or fake data wherever another part isn't ready yet.
- `TODO` marks what to implement, `DECIDE` marks an open question. `grep -rn DECIDE .` lists all of them.
- Each test file starts with a skip line; remove it once that file's tests are real.

## 9. Open decisions

**Already decided (grammar; details in section 6 under "Max (logic)"):**

- **`true` as a condition** for rules that always apply: `forall x. (true -> LegalReview(x))`.
- **A number in the conclusion:** `forall x. (value(x) > 5000 -> quotationsRequired(x) >= 3)`. If the sentence also fits a normal conclusion, the LLM returns two rules with the same quote, here also `-> RequestForQuotation(x)`. Finn adds both to the prompt as soon as Max's parser accepts them.
- **Numbers in Z3:** functions are Real (a value can be 5000.50), numeric conclusions are Int (they count things). With Real, "more than 2" and "less than 3" suppliers would be no conflict, because 2.5 fits both.

**Already decided (LLM part; the rules for translating are in `knowledge/prompt.md`):**

- **"from 5,000 EUR"** means more than 5,000 (`value(x) > 5000`), so it does not overlap with "up to 5,000 EUR" (`value(x) <= 5000`).
- **"must not" and "need not"** both become `!Conclusion(x)`. The formula loses the difference; the stored quote keeps it.
- **"should"** is binding and counts as "must", because the UNDP text uses "should" for real rules. The formula loses the difference in strength; the stored quote keeps the wording.
- **One rule per obligation.** "Must be reviewed by the legal department and approved by the board" gives two rules with the same quote.
- **Details may be left out, conditions never.** "By e-mail" or "within ten days" only says how something is done, so it may be missing in the formula. Without a condition, the rule would apply to more contracts than the text says. If no symbol covers a condition or the obligation itself, the whole sentence is UNSUPPORTED.
- **Provider: OpenRouter.** It offers the models of many companies, so changing the model only changes `.env`.

**Decide together (first meeting):**

- **Vocabulary:** the draft in `vocabulary.toml`. *Proposed: accept it as it is and adjust it later if a text needs it.* Still open: the currency of `value`, and the first numeric conclusions (proposed: `quotationsRequired`, `pricesCompared`, `publicationDays`).
- **Input text:** the final policy text. `data/example_procurement.txt` is a shorter sample to start from; the draft vocabulary covers it.
- **Methods exclude each other:** Z3 only compares rules with the same conclusion, so two rules that require different methods for one purchase go unnoticed. Add a list of mutually exclusive conclusions?
- **Grammar details:** *Proposed: whole numbers only, the number always on the right (`value(x) > 50000`), and no comparing of two functions (`value(x) > budget(x)`), because no rule needs it so far.*
- **Headings:** how we recognize them, and whether sub-headings also start a new section. Headings decide how the text is split. Our example text marks them with `#`, but in real files a heading is a numbered line ("4.2 Exemptions") or just a short line. Either `segment.py` recognizes these too, or we add the `#` before the run (by hand or in the reader).
- **Output:** one JSON file or two; output folder; commit the output or not?
- **API keys and costs:** *Proposed: one OpenRouter account with $10 of credit that we share. Finn and Simon each get their own key with a spending limit; Max doesn't need one.*
- **Graders:** how they can run it (e.g. a separate key with a small spending limit, the LLM cache of the final run, or a key of their own). The tests run without a key either way. Note: Docker starts with an empty cache unless we mount or copy it (see `Dockerfile`).
- **Interface:** also an interactive mode (type one sentence, see its formula)?
- **Optional extras:** build the contract step? The gold set? If there is time left at the end: a `.docx` and/or PDF reader, and who writes it? (See section 4.)
- **Real policy:** which one do we use for the run at the end? (Candidates: section 4.)
- **Tools:** one code formatter for everyone (e.g. ruff)?

**The owner decides:**

- **Max:** how we handle exceptions to a rule (see section 6); Z3 timeout.
- **Finn:** model (start with `deepseek/deepseek-v4.1-flash`, then compare a few); JSON mode of the API; retry counts; prompt wording and number of examples.
- **Simon:** pinned package versions; Docker volumes for input, output and the LLM cache; run info (input file, model) in the JSON.

## 10. What the course grades and where we cover it

Implementation = 55% of the grade.

| Criterion | Where we cover it |
| --- | --- |
| Correct use of the KE method | `logic/` (FOL, Z3), `knowledge/` |
| Functionality: meaningful scenario, inputs → processing → outputs | one full run on `data/input.txt` and one on a real policy |
| Architecture and code quality | the package structure, type hints, docstrings, small functions |
| Testing and evaluation | `tests/` (unit + integration); evaluation: hand check of every formula, maybe the gold set |
| Documentation and reproducibility | `README.md` (setup, run, test, walkthrough, evaluation, limitations), Dockerfile, LLM cache |
| Documented user interface | the CLI, described in `README.md` |
| Presentation: live demo (mandatory) | the printed summary of one run |

**Weak spot:** "systematic evaluation" is graded. A hand check alone is thin, so we should decide early whether we do the gold set. A cheap extra: run the same vocabulary on both sample texts and compare how much ends up UNSUPPORTED.

## 11. Team rules

- No API keys in git; they go in `.env` only (also kept out of the Docker image).
- Change a class in a `models.py`, a function signature, the vocabulary, the rule shape or the grammar only after telling the others.
- Imports go one way: `logic ← llm ← pipeline`.
- Tests never call the real API.
- Keep the code short and readable; no features we haven't agreed on.
- Before the demo, run once on the demo machine so the LLM answers are cached and the demo doesn't depend on the network.

## 12. Dates

- **11 Jan** feedback session (email the instructor a day before) and **12 Jan** Q&A: good checkpoints to show a first full run.
- **18–26 Jan 2027:** presentations, 20 min including a mandatory live demo + 5 min discussion (order set on 12 Jan; slides due one day before).
- **31 Jan 2027, 23:55:** code submission.
