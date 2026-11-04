# When is a feature "done"? — Criterion and the loop that produces it

## The criterion (p. 41)

A feature is done when **both** conditions hold:

1. **its acceptance test is green** — in business vocabulary, end-to-end, run through the real process; and
2. **the list of remaining cases / refactorings noted along the way is empty, or explicitly abandoned** (each abandonment being a conscious decision, not an omission).

Not when the code "looks like it does" what was wanted. Not when coverage is high. Not when the unit tests pass.

Corollary: the acceptance test is what *defines* "done" — it is written before the code (p. 39-40). A feature without a red acceptance test has no definition of done at all.

The criterion applies at every scale, including slices: a slice is finished when its own acceptance test is green and its list is empty (p. 41). A split that produces slices not demonstrable end-to-end is not a split, it is a construction plan (p. 4, 34) — the *method* of splitting belongs to `story-slicing`; this skill only owns GOOS's validity criterion.

## The loop that produces it — double loop (p. 39-44)

1. **Write the acceptance test** in domain language (no table, no endpoint, no CSS selector). Watch it fail **for the right reason** — read the message; an unexpected red means a misunderstanding (p. 42).
2. **Descend from the entries**: which boundary object receives the external event first? Never start at the domain model — that inverts the order and builds useless features on the wrong feedback (p. 43).
3. **Inner loop** (`tdd-by-example`): one test, one red, smallest green, duplication removed. Where a collaborator is missing, do *budding off* — extract the interface from the client's real need (p. 59).
4. **Come back up**: re-run the acceptance test. If it progressed, continue; if it did not progress, a unit test is missing.
5. **Repeat** until the acceptance test is green.
6. **Review the tests**: the difficulty met is a design signal (p. 44) — a hard-to-write test is a design defect, refactor now, not later.
7. **Move the acceptance test into the regression suite** (p. 40). A new acceptance test is red and measures progress; a green one can only turn red again through regression. Keep the two roles separate, and keep a still-red acceptance test out of the regression suite.

The loop closes on the criterion of §"criterion": green + empty list.

## What is NOT the criterion

| Claim | Why it fails |
|---|---|
| "Coverage is high" | High coverage is not a maintainability criterion (p. 44-45); whether the assertions would catch a fault is `mutation-testing`'s question, not this skill's. |
| "All unit tests pass" | A unit test never replaces an acceptance test, nor the reverse (p. 40): one drives the design, the other pushes the project. |
| "It looks like it does what we wanted" | Intuition is not the list; the list of remaining cases decides (p. 41). |
| "The acceptance test will pass later" | Refused: green acceptance **and** empty list (p. 41). |

## If no acceptance test can exist

No deployable environment, no possible end-to-end: state it explicitly **as debt**, and name which risk remains covered by nothing (p. 32-33). Do not silently substitute unit tests for it.

## Final verdict, in the expected form

- Acceptance test: *(the business-language scenario, seen red first)*
- Descent order: *(boundary object → collaborator discovered → interface extracted)*
- Unit cycles: *(test / red / implementation / duplication removed)*
- Acceptance progression: *(what is green, what remains)*
- Design signals: *(the test that resisted, and the refactor that answered it)*
- **Verdict: accepted = acceptance green + list empty or explicitly abandoned.**
