# Clean Code — reading map

Working reference for agents that **write or review code at the unit level**: names, functions, comments, formatting, classes, tests, error handling, concurrency. Architecture and boundaries between components belong to `docs/agent-kit/clean-architecture/`; the mechanics of transformations belong to `docs/agent-kit/refactoring/`.

**Source**: Robert C. Martin, *Clean Code: A Handbook of Agile Software Craftsmanship*, Prentice Hall, 2008. PDF of **462 pages**, extractable text.

**Pagination**: the PDF does not display a continuous printed folio, but each body page carries its number. The correspondence is **printed page = PDF page − 31** (printed page 1 is PDF page 32). Front matter pages use Roman numerals. All references (`p. 34`) refer to the **printed page**, never to the PDF page.

## What this kit contains

| File | Chapters | Content | Pages |
|---|---|---|---|
| `01-clean-code.md` | 1 | Why code does not disappear, cost of mess, definitions of clean code, Boy Scout Rule | 1-16 |
| `02-names-and-functions.md` | 2-3 | Naming, small functions, level of abstraction, arguments, side effects, exceptions | 17-52 |
| `03-comments-and-formatting.md` | 4-5 | Good and bad comments, vertical and horizontal formatting, team rules | 53-92 |
| `04-objects-errors-boundaries.md` | 6-8 | Objects vs data structures, Demeter, exceptions, `null`, third-party boundaries | 93-120 |
| `05-tests-and-classes.md` | 9-10 | Three laws of TDD, F.I.R.S.T., clean tests, small classes, cohesion, SRP | 121-152 |
| `06-systems-emergence-concurrency.md` | 11-13 | Construction vs use, DI, AOP, emergent design, concurrency | 153-192 |
| `07-case-studies.md` | 14-16 | `Args`, JUnit, `SerialDate`: three successive refinements | 193-284 |
| `08-smells-and-heuristics.md` | 17 | Complete catalog of the 66 smells and heuristics (C, E, F, G, J, N, T) | 285-316 |
| `09-appendices.md` | A-C, epilogue | Advanced concurrency, `SerialDate` listing, cross-reference table, professionalism | 317-412 |
| `10-quick-reference.md` | 2-17 | Summary written by the kit, **not a chapter**: tables of names, comments, tests and classes, checklist, refusals and limits. Loaded on demand by the `clean-code` skill | — |

## The chapters and what they settle

| Ch. | Title | Question it answers | Page |
|---|---|---|---|
| 1 | Clean Code | Why does mess cost more than bugs? | 1 |
| 2 | Meaningful Names | What must a name say, and to whom? | 17 |
| 3 | Functions | When does a function do too much? | 31 |
| 4 | Comments | When is a comment an admission of failure? | 53 |
| 5 | Formatting | Is style a personal or a team matter? | 75 |
| 6 | Objects and Data Structures | Should one expose data or behavior? | 93 |
| 7 | Error Handling | Where to place error handling without drowning the normal flow? | 103 |
| 8 | Boundaries | How to isolate third-party code and code that does not exist yet? | 113 |
| 9 | Unit Tests | Why are dirty tests worse than no tests? | 121 |
| 10 | Classes | What is a "small" class? | 135 |
| 11 | Systems | Where to build the system, and where to use it? | 153 |
| 12 | Emergence | Which four rules suffice to make a good design emerge? | 171 |
| 13 | Concurrency | Why is concurrency a separate topic, and so difficult? | 177 |
| 14 | Successive Refinement | How to refine a dirty program, step by step? | 193 |
| 15 | JUnit Internals | What does reviewing quality code reveal? | 251 |
| 16 | Refactoring SerialDate | How to clean an existing library without rewriting it? | 267 |
| 17 | Smells and Heuristics | What does a catalog of review signals look like? | 285 |
| A | Concurrency II | How to reason about execution paths and deadlock? | 317 |
| B | `org.jfree.date.SerialDate` | What does the complete listing of a revised class look like? | 349 |
| C | Cross References of Heuristics | Where is each heuristic demonstrated in the book? | 409 |
| — | Epilogue | What remains when the techniques are forgotten? | 411 |

### Signed chapters

Martin does not write alone. Attributed chapters change tone and method; one must know this before generalizing a rule.

| Ch. | Author | Page |
|---|---|---|
| 2 | Tim Ottinger | 17 |
| 7 | Michael Feathers | 103 |
| 8 | James Grenning | 113 |
| 10 | Robert C. Martin, with Jeff Langr | 135 |
| 11 | Kevin Dean Wampler | 153 |
| 12 | Jeff Langr | 171 |
| 13 | Brett L. Schuchert | 177 |
| A | Brett L. Schuchert | 317 |

## Where to look for what

| Concrete question | File | Page |
|---|---|---|
| "Why has this code become impossible to modify?" | `01` | 3-6 |
| "What is clean code, fundamentally?" | `01` | 7-12 |
| "What name to give this variable, class, function?" | `02` | 17-30 |
| "Is this function too long? How many arguments?" | `02` | 31-52 |
| "Is this comment useful or harmful?" | `03` | 53-74 |
| "How to format a file, a class, a line?" | `03` | 75-92 |
| "Data or objects? Why is `getB().getC()` suspicious?" | `04` | 93-102 |
| "Exception, error code, `null`: what to return?" | `04` | 103-112 |
| "How to isolate a third-party API or code not yet written?" | `04` | 113-120 |
| "What are the three laws of TDD?" | `05` | 121-133 |
| "Is this class too big? How to split it?" | `05` | 135-152 |
| "Where to put `main`, factories, dependency injection?" | `06` | 153-170 |
| "What are the four rules of simple design?" | `06` | 171-176 |
| "How to write and test concurrent code?" | `06`, `09` | 177-192, 317-348 |
| "How to refine dirty code without rewriting it?" | `07` | 193-284 |
| "What is the name of this smell? What does the rule say?" | `08` | 285-316 |
| "Where is this heuristic explained?" | `09` | 409-410 |

## Four reading paths

**Agent writing new code** — `02` (names and functions), `03` (comments and formatting), `04` (objects and errors), `05` (classes), then `06` ch. 12 (emergence). Finish with `08` as a review grid.

**Agent reviewing or refactoring existing code** — `08` first, to name the symptom; then the chapter of `01` to `06` that addresses it; then `07` for the refinement method. The mechanics of transformations are in `docs/agent-kit/refactoring/`.

**Agent diagnosing an unknown repository** — `01` (cost and attitude), `08` (catalog), `05` (tests), then `09` appendix C to find the demonstration of a heuristic.

**Agent working on concurrency** — `06` ch. 13 for principles, `09` appendix A for execution paths, locking and deadlock. Do not stop at chapter 13: it explicitly announces that the appendix contains the technical treatment.

## What the book repeats

1. **Code is the details of the requirements**: "code represents the details of the requirements" (p. 2). Models and DSLs do not eliminate it; they move it.
2. **LeBlanc's law**: "Later equals never" (p. 4). Deferred cleanup has no date.
3. **Cleanliness is a matter of care and reader**: code is read ten times more than it is written (p. 13-14); the Boy Scout Rule asks to leave the module cleaner than you found it (p. 14).
4. **Small units, a single level of abstraction**: short functions (p. 34), small classes (p. 136), one thing per function (p. 35), descending a single level (p. 37, 304).
5. **Duplication is the main enemy**: DRY (p. 48), duplication as Fowler's smell no. 1 (p. 289), and rule of emergence (p. 173).
6. **Tests make change possible**: "Tests enable the -ilities" (p. 124); without tests, no safe refactoring.
7. **Errors are part of the design**: exceptions rather than codes (p. 46, 104), context in the exception (p. 107), no `null` returned or passed (p. 110-111).
8. **Concurrency is not free**: it adds execution paths, deadlocks and non-reproducible failures (p. 178-180); it requires dedicated principles and tests.

## What the book does not provide

- **No empirical measurement.** The thresholds (size of functions, classes, files, line width) come from the author's experience and seven observed projects (p. 76), not from a controlled study. The book concedes this for figure 5-1.
- **No large-scale migration method.** Chapter 16 cleans a medium-sized library; nothing on a monolith, a database or a published API.
- **No operational definition of "clean enough".** Each case study stops by the author's decision, not by reaching a threshold.
- **Rules that sometimes contradict each other**: "one assert per test" vs "single concept per test" (p. 130-132); preferring polymorphism to `switch` (p. 37-39, 299) while acknowledging legitimate `switch` statements; comments are both useful (p. 55-59) and an admission (p. 54).
- **Dated code.** Java 5, JUnit 3/4, log4j 1.x, EJB2, proxy-based AOP: the examples illustrate reasoning, they are not meant to be copied. Listings have sometimes lost their braces or indentation in extraction.
- **Nothing on security, measured performance, distributed systems, data consistency.** Concurrency is treated at the thread and lock level, not the distributed transaction level.
- **An acknowledged prescriptive tone.** Martin speaks of professional misconduct and pride; the book does not claim to be neutral, and some statements come from conviction.

## Provenance

PDF of 462 pages, extractable text, without a continuous printed folio. Figures are images and do not appear in the extraction: the digests flag this and describe only what the prose says about them. Code listings are sometimes degraded (misplaced braces, lost indentation, cut lines); each file flags the cases encountered.

No full text is reproduced. Quotes are short, attributed and paginated. The source remains outside the repository.
