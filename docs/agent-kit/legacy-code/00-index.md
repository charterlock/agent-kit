# Legacy Code — reading map

Working reference for agents that must **modify existing code without tests**: understand what is at risk, put a net in place, break a dependency, write the missing test, then change.

**Source**: Michael C. Feathers, *Working Effectively with Legacy Code*, Prentice Hall, 2004. **458-page** PDF, extractable text. The numbers cited (`p. 18`) refer to the **printed page**; **the printed page is the PDF page minus 23** (PDF 26 = p. 3). Printed pagination is present in the running headers.

**Book's thesis**: "To me, legacy code is simply code without tests" (p. xvi). It is not a definition by age, author or ugliness: it is a definition by what is missing in order to change without fear. The corollary is uncomfortable — clean, well-structured code remains legacy if it has no tests (p. xvi).

## What this kit contains

| File | Chapters | Content | Pages |
|---|---|---|---|
| `01-changing-software.md` | 1-2 | The four reasons to change, what changes and what is preserved, Edit and Pray vs Cover and Modify, what a unit test is, the Legacy Code Change Algorithm | 3-20 |
| `02-sensing-separation-seams.md` | 3-4 | Sensing and separation, fake objects, definition of a seam, enabling point, preprocessing, link and object seams | 21-44 |
| `03-sprout-wrap-safe-editing.md` | 6, 23 | Sprout Method/Class, Wrap Method/Class, hyperaware editing, single-goal editing, Preserve Signatures, Lean on the Compiler | 57-76, 309-318 |
| `04-getting-into-harness.md` | 9-10 | Seven cases of a class impossible to instantiate, three cases of a method impossible to execute, and the way out for each | 105-150 |
| `05-effects-and-characterization.md` | 11-13 | Effect sketches, effect propagation, interception points, pinch points, characterization tests, targeted testing | 151-196 |
| `06-dependency-breaking-catalog.md` | 25 | The 24 catalog techniques, classified by problem, with their mechanism, their enabling point and their risk | 325-414 |
| `07-quick-reference.md` | 1-25 | Synthesis written by the kit, **not a chapter**: questions before touching, Sprout/Wrap choice, editing without a net, catalog at a glance, refusals, checklist, limits. Loaded on demand by the `legacy-code` skill | — |

## The chapters not distilled, and why

The book has 24 chapters. This slice covers twelve, plus the catalog. The others are not lost: they are **outside the operational scope** of this skill, and here is the reason for each.

| Chapters | Pages | Why they are not here |
|---|---|---|
| 5. Tools | 45-54 | 2004 tooling: IDEs, JUnit, FIT, refactoring tools per language. Everything has changed; the principles are in `01` and `03`. |
| 7. It Takes Forever to Make a Change | 77-86 | Build lag time, breaking compilation dependencies. Useful but very tied to the C++ builds of the time. |
| 8. How Do I Add a Feature? | 87-104 | TDD and *programming by difference*. Referred to `tdd-by-example` and `outside-in-tdd`, which cover the cycle better than this chapter. |
| 14-15. Libraries, API calls | 197-208 | Two short chapters: thin wrapper around a third-party API, *Skin and Wrap the API*. Summarized in `04` (§ 11). |
| 16-18. Understanding, structuring, tests | 209-214, 215-226, 227-230 | Notes, sketching, naked CRC, conversation scrutiny, organizing tests. These are discovery techniques, not safe change. |
| 19. My Project Is Not Object Oriented | 231-244 | Procedural to object, C case. Overlaps the `06` catalog for languages without objects. |
| 20-22. Big classes, monster methods | 245-308 | Extract Class, 500-line methods, manual refactoring. Referred to `refactoring`, which owns the mechanics. |
| 24. We Feel Overwhelmed | 319-322 | Motivation chapter. Nothing operational, and the tone does not survive a digest. |
| Appendix. Refactoring | 415-420 | Step-by-step `Extract Method`, already covered by `refactoring`. |
| Glossary | 421 | Short definitions, repeated here where useful. |

## Where to look for what

| Concrete question | File | Page |
|---|---|---|
| "Is this code legacy?" | `00` | xvi |
| "What are the risks of changing this?" | `01` | 7-8 |
| "How do I know I haven't broken anything?" | `01`, `05` | 10-14, 185-196 |
| "Where do I start a modification?" | `01` | 18-20 |
| "I can't instantiate this class in a test" | `02`, `04` | 21-25, 105-136 |
| "I can't execute this method in a test" | `04` | 137-150 |
| "Where is the seam I can exploit?" | `02` | 29-44 |
| "What is an enabling point?" | `02` | 36 |
| "I have to deliver today, I don't have time" | `03` | 57-76 |
| "How do I add tested code into an untested method?" | `03` | 59-75 |
| "What tests should I write when I don't know what to test?" | `05` | 185-196 |
| "Which methods should I test?" | `05` | 151-171 |
| "Several classes change together, should I put them all under test?" | `05` | 173-184 |
| "How do I break this specific dependency?" | `06` | 325-414 |
| "How do I make a change without breaking anything at all?" | `03` | 309-318 |

## Four reading paths

**Agent that must deliver a fix within the hour** — `03` (Sprout/Wrap, Preserve Signatures, Lean on the Compiler) then `06` (the technique matching the blocking dependency). This is the emergency path: it adds tested code, it does not claim to save the existing code.

**Agent that must put a net in place before touching anything** — `01` (the five-step algorithm), `05` (effects, characterization), then `04` if the class resists. This is the clean path.

**Agent that reviews legacy code** — `01` (the definition, the three questions), `05` (§ 5-7: pinch points and characterization), `02` (§ 3-4: seams and enabling points). It does not refactor: it names what is missing.

**Agent that must choose a technique** — `06` alone. The catalog is self-contained, with a selection guide at the top.

## What the book repeats

1. **Without a test, you do not know that you preserved behavior.** "Preserving existing behavior is one of the largest challenges in software development" (p. 7). The whole book is an answer to that sentence.
2. **You need three things, not one**: know what you are changing, know that you changed it correctly, know that you broke nothing else (p. 8). An agent that answers only the first question is improvising.
3. **A local test beats a system test.** "Do you want your feedback in a minute or overnight?" (p. 11). A test that takes a night is no use for changing.
4. **A dependency is most often what prevents testing** (p. 16). Breaking a dependency is not a design sin: it is an incision, and the scar closes when the tests are in place (p. 18).
5. **There is a seam wherever behavior can change without editing that place** (p. 31). Finding the seam is finding the enabling point — the place where you decide which implementation runs (p. 36).
6. **Change happens in small proven steps.** "Programming is the art of doing one thing at a time" (p. 312). A diff that does three things cannot be read.
7. **The catalog techniques do not make the design better** (p. 325). They make the code testable. Design comes later, with tests.

## What the book does not give

- **No migration strategy.** The book addresses local change, not exiting a system. Nothing on the strangler pattern, feature flags, coexistence of two systems.
- **No metric.** No target coverage, no threshold, no dashboard. Feathers reasons in minutes of feedback, not percentages.
- **No reusable code.** The examples are Java, C++ and C# from 2004, with APIs that no longer exist. They illustrate reasoning; they are not copied.
- **No answer on end-to-end tests.** The book recommends local tests and leaves system tests to others. The trade-off is explicit (p. 14), not resolved.
- **No method for understanding a domain.** Understanding the code is treated as a prerequisite (ch. 16-17), not as a guided skill.
- **No guarantee.** Feathers repeats that the catalog techniques are refactorings **done without tests**: "This doesn't mean that they are completely safe" (p. 325).

## Provenance

458-page PDF, extractable text, printed pagination present in the headers. **Printed page = PDF page − 23**, checked against ten markers: p. 3 (ch. 1), 21 (ch. 3), 29 (ch. 4), 57 (ch. 6), 105 (ch. 9), 137 (ch. 10), 151 (ch. 11), 185 (ch. 13), 309 (ch. 23), 325 (ch. 25) — all consistent.

Two peculiarities of the file: page 318 is blank in the edition ("This page intentionally left blank"), and the cover bears a scanned ex-libris ("From the Library of Brian Watterson") removed during extraction. No text gaps detected in the distilled chapters.

The file kept is the 3.3 MB version: two other repositories host the same book, with different bytes but text identical to the character (see `README.md`, § "Source repositories explored").
