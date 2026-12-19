# Refactoring — reading map

Working reference for agents that must **change existing code without changing its observable behavior**.

**Source**: Martin Fowler, with Kent Beck, John Brant, William Opdyke, and Don Roberts, *Refactoring: Improving the Design of Existing Code*, Addison-Wesley, 1999. The file used is a **337-page** PDF, scanned and not paginated like the printed edition (cover page: "Another stupid release 2002J").

**Consequences for reading, never to forget**:

1. The cited page numbers (`p. 90`) refer to **this** file, not to the Addison-Wesley edition. The book's internal cross-references ("see page 61") use the printed pagination and are therefore **offset**; rely on the headings.
2. The **Java listings are degraded by OCR**: missing braces, broken concatenations, displaced fragments, duplicated lines. The prose, method names, and mechanics are readable; the code is **not copyable as is**. Unrecoverable passages are flagged `[unreadable text]`.
3. The book contains **genuine code errors** (see `01-principles.md` § errata): `setCustomer` using the field instead of the parameter (p. 143), `int` instead of `double` in the opening example (p. 20), etc. Do not reproduce them.
4. Errors, dead ends, and disagreements between authors are **kept**: they are method data. Chapter 13 (Opdyke) and chapter 14 (Roberts & Brant) explicitly contradict each other on the required degree of safety.

## What this kit contains

| File | Content | Pages |
|---|---|---|
| `01-principles.md` | Definitions, two hats, why/when to refactor, Rule of Three, indirection, limits, design, performance, history | 46-62 |
| `02-first-example.md` | The video store example, step by step: the 16 refactorings applied, the failure of inheritance, the move to State | 13-45 |
| `03-smells.md` | The 22 bad smells: definition, what they signal, related refactorings, triage table | 63-72 |
| `04-catalog-composing-moving.md` | Ch. 6-7: methods, moving responsibilities (17 refactorings) | 89-137 |
| `05-catalog-data-conditions.md` | Ch. 8-9: organizing data, conditionals (24 refactorings) | 138-219 |
| `06-catalog-calls-generalization.md` | Ch. 10-11: method calls, generalization (27 refactorings) | 220-292 |
| `07-big-refactorings-and-tools.md` | Ch. 12-15: big refactorings, industrial reality, tools, rhythm | 293-337 |
| `08-glossary.md` | English → French glossary, with the definition page | — |

The corresponding operational kit is the `refactoring` skill.

## The structure of the book

| Part | Content | Pages | What it is for |
|---|---|---|---|
| Ch. 1 | A complete example, then the principles | 13-45 | See the **rhythm** before the theory |
| Ch. 2 | Principles in Refactoring | 46-62 | Know why, when, and above all when **not** to |
| Ch. 3 | Bad Smells in Code | 63-72 | Diagnose before operating |
| Ch. 4 | Building Tests | 73-84 | Build the safety net |
| Ch. 5 | Toward a Catalog | 85-88 | Read a refactoring entry |
| Ch. 6-11 | The catalog | 89-292 | Apply a named refactoring |
| Ch. 12 | Big Refactorings | 293-310 | Run a project lasting several weeks |
| Ch. 13 | Refactoring, Reuse, and Reality (Opdyke) | 311-327 | Understand resistance and the real cost |
| Ch. 14 | Refactoring Tools (Roberts & Brant) | 328-332 | Know what a tool can and cannot guarantee |
| Ch. 15 | Putting It All Together (Beck) | 333-335 | Learn the **rhythm**, not just the notes |

## Where to look for what

| Concrete question | File |
|---|---|
| "This code smells bad: where do I start?" | `03-smells.md` (triage table) |
| "Am I allowed to refactor now?" | `01-principles.md` § when to refactor / when to refrain |
| "How do I split up this overly long method?" | `04` § Extract Method, `05` § Decompose Conditional |
| "Where should this method live?" | `04` § Move Method, `03` § Feature Envy |
| "Do I need inheritance or delegation?" | `06` § Extract Superclass / Replace Inheritance with Delegation |
| "How do I replace this `switch`?" | `05` § Replace Type Code… and Replace Conditional with Polymorphism |
| "Is this refactoring safe?" | `01` § problems, `07` § safety, skill § hard rules |
| "How long does it take?" | `07` § big refactorings, `01` § debt |
| "My colleague doesn't understand what I'm doing" | `07` § ch. 15 (duets), `01` § code review |

## Three reading paths

**Agent that must add a feature to existing code** — `01` § two hats and when to refactor, `03` to diagnose, then the entry in the relevant catalog. Read `02` once to see the real rhythm.

**Agent that must clean up a module without changing its behavior** — `01` § tests and limits, `03`, then `04` through `06` depending on the area. Finish with `07` § ch. 15 (knowing when to stop).

**Agent reviewing a refactoring proposal** — `01` § when not to refactor and § performance, `03`, `07` § safety and tools. Check that no feature has been added under the guise of refactoring.

## The five ideas the book repeats

1. **Observable behavior does not change.** "Refactoring (noun): a change made to the internal structure of software to make it easier to understand and cheaper to modify without changing its observable behavior" (p. 46). A refactoring that changes a result, a public API, or a test is no longer one.
2. **The rhythm, not the notes.** "The most important lesson from this example is the rhythm of refactoring: test, small change, test, small change, test, small change" (p. 45). And: "It is the rhythm that makes for refactoring, not the individual notes" (p. 333).
3. **Refactor first, then add.** "When you find you have to add a feature to a program, and the program's code is not structured in a convenient way to add the feature, first refactor the program to make it easy to add the feature, then add the feature" (p. 17).
4. **No dedicated slot.** "Refactoring is something you do all the time in little bursts. You don't decide to refactor, you refactor because you want to do something else" (p. 49). Corollary: "A big refactoring is a recipe for disaster" (p. 335) — except for nibbling guided by a need.
5. **Refactoring is not a guarantee.** "Refactoring is a means rather than an end" (p. 320). It replaces neither tests, nor initial design, nor performance measurement.

## What the book does not provide

- **No objective threshold for smells.** "No set of metrics rivals informed human intuition" (p. 63); readers must calibrate their own thresholds.
- **No rule for choosing between rewriting and refactoring.** "I admit that I don't really have good guidelines for it" (p. 56); the only clear sign: the code does not work.
- **No procedure for concurrency or distributed systems.** The mechanics are written for **single-process** systems; in distributed systems, "there are different refactorings for those flavors of programming, but those are topics for another book" (p. 87).
- **No guarantee of total behavior preservation.** "Total preservation of behavior is impossible to achieve" (p. 331); tools are "reasonably accurate" (p. 331), not proven.
- **No recipe for big refactorings.** "the steps aren't nearly as carefully spelled out" (p. 293); the examples are sketches, sometimes interrupted.
- **No criterion for choosing between State and Strategy.** "State and strategy are very similar, so the refactoring is the same whichever you use, and it doesn't really matter" (p. 184), despite the acknowledged hesitation in chapter 1 (p. 38-39).
- **No exhaustive catalog.** "This catalog is by no means comprehensive or watertight" (p. 85); the Gang of Four patterns are not all covered (p. 88).

An agent applying this book must therefore **name the refactoring, state why, check the test safety net, and stop** when it can no longer prove behavior preservation. If it cannot prove it, it does not refactor: it proposes, or it writes a test first.
