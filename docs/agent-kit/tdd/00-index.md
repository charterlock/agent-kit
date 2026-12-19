# TDD — reading map

Working reference for agents that write code driven by tests.

**Source**: Kent Beck, *Test-Driven Development: By Example*, revision manuscript dated March 8, 2002 ("Copyright © 2002 Kent Beck, All Rights Reserved 3/8/02"). The file used has **137 pages** and presents itself as an unfinished manuscript: notes to reviewers, the author's to-do lists, placeholders ("Help!!!", "Add a picture here", "Replace these with the real numbers"), announced but absent sections, and duplicated words introduced by digitization (`public public`, `int int`, `return return`).

**Reading consequences, never to forget**:

1. The page numbers cited (`p. 43`) refer to **this** file, not to the Addison-Wesley edition. In the bound edition, pagination differs: rely on **chapter titles**.
2. The file's internal headers ("2 of 132", "3 of 133") are inconsistent with each other: do not use them as reference.
3. Some sections are **absent or truncated**. They are flagged in this kit by `[illegible text]` or "missing content". Never fill a gap by deduction: the printed book may contain the text, this manuscript does not.
4. Beck himself flags errors and dead ends. They are kept: they are method data, not scum to clean up.

## What this kit contains

| File | Content | Main pages |
|---|---|---|
| `01-rules-and-rhythm.md` | Fear, the two rules, red/green/refactor, the two cycles, dependency/duplication, the three strategies, step size, cost | 9-30, 42-43, 68, 73-75 |
| `02-money-example.md` | The Money example end to end: what each test reveals, dead ends, the design trajectory | 15-72 |
| `03-xunit-example.md` | The xUnit example: the qualities required of a test, bootstrap, fixture, `TestResult`, `TestSuite` | 76-94 |
| `04-patterns.md` | Catalog: test patterns, strategies, process, techniques, xUnit, design patterns, refactorings | 95-128 |
| `05-mastering-and-limits.md` | Beck's open questions, measured cost, influence diagrams, acknowledged limits | 129-137 |
| `06-glossary.md` | English → French glossary, with the page where the term is defined | — |

The corresponding operational kit is the `tdd-by-example` skill.

## The structure of the book

| Part | Content | Pages | What it is for |
|---|---|---|---|
| Preface and introduction | Fear, Story Time (WyCash) | 9-14 | Understand **why** tiny steps: fear, not rigor |
| I — Money Example | A multi-currency model driven by tests | 15-75 | See the method at work, including its mistakes |
| II — xUnit Example | A test framework written with itself | 76-94 | See the method on logic, exceptions and composition |
| III — Patterns | TDD's "greatest hits" | 95-128 | Have vocabulary to choose the next step |
| Mastering TDD | Questions without answers | 129-134 | Know what the method does not settle |
| Appendices | Glossary, influence diagrams | 135-137 | Vocabulary and systemic modeling tool |

## Where to look for what

| Concrete question | File |
|---|---|
| "Which test do I start with?" | `01` (§ step size), `04` (§ Starter Test, One Step Test) |
| "My test is too big, what should I do?" | `04` (§ Child Test) |
| "I don't know how to implement: fake, obvious or triangulate?" | `01` (§ three strategies), `04` (§ Implementation Strategies) |
| "When am I allowed to write code without a test?" | `01` (§ hard rules and their exceptions) |
| "My test depends on a database, a service, a clock" | `04` (§ Mock Object, Self Shunt, Crash Test Dummy) |
| "How to verify an **order** of calls?" | `04` (§ Log String) |
| "Is this test still useful?" | `01` (§ deleting a test), `04` (§ Regression Test) |
| "How to refactor without breaking?" | `04` (§ Reconcile Differences, Isolate Change, Migrate Data, Method Object) |
| "Why is my design still lopsided?" | `05` (§ what TDD does not promise) |
| "How many tests for this function?" | `05` (§ MTBF, six-test triangle) |

## Three reading paths

**Agent that must write new behavior** — `01` in full, then `04` § Implementation Strategies and § test patterns. The Money example (`02`) to read once to see the rhythm.

**Agent taking over poorly tested code** — `04` § Child Test, § Regression Test, § Refactorings; `01` § "writing the tests you should have had".

**Agent reviewing a test suite** — `03` (the eleven qualities of a test), `04` § Isolated Test, Fixture, Assertion, Test Data; `05` § how many tests.

## The five ideas the book repeats

1. **Two rules suffice**: no production code without a failing test, and eliminate duplication (p. 9, p. 14).
2. **Duplication is a symptom, dependency is the problem**: "If dependency is the problem, duplication is the symptom" (p. 20).
3. **There is no right step size**: "There is no right step size, now and forever"; "TDD is a steering process—a little this way, a little that way" (p. 43).
4. **Green is a state, not a reward**: refactoring is possible only on a green bar; a broken test makes the state of the program **visible**, not less finished (p. 116).
5. **Design remains imperfect and you ship**: "there is no such thing as perfect understanding. We still have to ship" (p. 70).

## What the book does not provide

- **No design recipe.** "There is no formula for flashes of design insight" (p. 52). TDD prepares intuition and allows applying it quickly; it does not produce it.
- **No answer on the right step size.** Beck gives questions and tuning signals, not a number (p. 129).
- **No coverage of security or concurrency.** "Security software and concurrency […] are two topics where TDD has no obvious application" (p. 11). A non-deterministic test gives **negative information** (p. 76).
- **No method for application-level tests.** The chapter `Can you drive development with application-level tests?` (p. 133) poses three difficulties — fixturing, user responsibility, cycle length — without a general solution.
- **No exhaustive catalog of patterns.** The book accepts giving only "greatest hits" and refers elsewhere for refactoring and design patterns (p. 95).
- **No glossary definition in this file**: page 135 stops at the list of terms.

An agent applying this book must therefore **choose and justify its step size**, not run a procedure. When it cannot write a concrete, deterministic, automated test, it must say so: TDD does not apply (p. 11).
