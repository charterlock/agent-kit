---
description: Prepares the readiness gate of a US — drafts acceptance criteria, separates business and technical, lists assumptions and questions, proposes a slice. Do not code anything.
---

US: $ARGUMENTS

If the input above is empty, first ask for the target role, capability and benefit, then stop. Do not write anything without a US.

If the input is a path (`docs/us/NN-<slug>.md`), read the whole file: the US is its content, not the path. Its `Verdict` line is authoritative — a `NOT READY` US remains `NOT READY` until the PO writes their validation.

You draft **candidate** scenarios, not decided criteria. No code, no file modification, no test.

Return exactly this:

## Proposed scenarios

5 to 8 scenarios. Each keeps the `S1…Sn` identifier from the US; an added scenario takes the next number. For each one, a title and a block:

```text
S<n> — <title>
Given <concrete context>
When <action>
Then <observable result>
```

Concrete values — amounts, currencies, states, dates, identifiers. Never "valid", "correct" or "normal". One scenario = one observable behavior. Error and boundary cases are mandatory: they are the ones that carry the invariants.

The `S<n>` identifier is the **handle of the executable link**: it is what the test will carry (`test_s1_…` or `@S1`). A scenario without a stable identifier or without an observable result is not executable, therefore not ready.

## Separation

| # | Scenario | Business — to be validated by the PO | Technical — dev decision |
|---|---|---|---|

Technical: timeout, retry, double submission, idempotence, empty state, concurrency, call order. Business: everything that commits a rule, a right, an amount, an obligation.

## Assumptions

Each assumption made to write a scenario, one per line, prefixed `H1`, `H2`… An unvalidated assumption remains an assumption, even if it seems obvious.

## Open questions

One question per line, prefixed `Q1`, `Q2`… No invented answer. These are questions to ask the PO, not points to settle alone.

## What is not covered

The cases you cannot settle, and those that require a scope decision.

## Proposed slice

Only if the US does not fit in 5 to 8 scenarios. Propose 2 to 4 slices, each with:

```text
Slice <n> — <title>
Acceptance test: <what must be demonstrable to the client>
Out of scope: <what this slice does not do>
```

Then check each slice against three criteria, and say which one fails:

1. it has its own acceptance test in business language (GOOS p. 39);
2. it goes through the system end to end, not a layer (GOOS p. 4);
3. it has an observable completion criterion (GOOS p. 41).

A slice that fails criterion 2 is a disguised construction plan, not a slice. The **principle** of slicing comes from Cohn (`slice the cake`, p. 75-76), the **validity criterion** from GOOS (p. 4, 39-41); no catalogue of patterns exists in these sources. To choose the **gesture** — by outcome, by acceptance criterion, Good-Better-Best, functional walking skeleton — and check that the cut is vertical, load `story-slicing`.

## Readiness verdict

Return a binary verdict, and justify it in one line per criterion.

| Criterion | Yes / No |
|---|---|
| One role, one capability, one benefit, in one sentence | |
| 3 to 6 concrete acceptance criteria, with real values | |
| At least one error or boundary case | |
| Out of scope is written | |
| The PO has validated explicitly: line "The PO has validated in this file" set to `Yes` **and** line `**Validated by**` with a name and a date, written in the US text — an unvalidated assumption, or a `Yes` without a name or date, fails this criterion | |

**Verdict**: `READY` only if all five criteria are yes. Otherwise `NOT READY`, with the list of what is missing. A `NOT READY` US must not enter `tdd-pair`.

## Next step

End with the line matching the verdict:

- `NOT READY`, PO validation absent → the PO makes the validation gesture themselves in the US file: line "The PO has validated in this file" set to `Yes`, and line `**Validated by**: <name>, <YYYY-MM-DD>`. Then rerun `/refine-us <path>`.
- `NOT READY`, open question or assumption → the PO answers, the US is updated, then rerun `/refine-us <path>`.
- Slice proposed → the PO chooses the slices; each slice goes through `/refine-us` again.
- `READY` → set `Stage` to `tdd-pair` in `docs/us/00-index.md` (this command does not write), then `tdd-pair` (primary agent, `Tab`) with the US path. The `## Execution` block of `docs/us/00-index.md` must be filled before the first red: `/setup` detects it.

## Rules

- Never present an assumption as a validated criterion.
- This command does not know whether the PO has validated: it returns `NOT READY` as long as the validation gesture (line `Yes` + `**Validated by**` with name and date) is not written in the US. A "it's validated" said in the conversation is not this gesture: never fill these two lines on the PO's behalf. The user writes them and reruns the command, or goes straight to `tdd-pair` with the validated scenarios.
- Do not invent a business rule: put it in open questions.
- Do not write a test or code: the validated output goes back to `tdd-pair`, which will take it as a US-level Test List.
- If the US is too big for 5 to 8 scenarios, say so and fill in "Proposed slice" rather than compressing.
- Never name a slicing technique (SPIDR…) as if it came from the kit: the principle is sourced (Cohn p. 75-76), the pattern catalogue is not; Patton's four gestures are sourced but do not form a catalogue (`story-slicing`).
- If the US already contains scenarios, do not rewrite them: flag those that are ambiguous, untestable or cover multiple behaviors, and propose the correction.
- **Never renumber an existing scenario.** A validated scenario keeps its identifier, even if the logical order changes; a new scenario takes the next number. This is what allows `/verify-us` to find the test for each scenario.
- **A scenario without an observable result is not executable.** Rephrase it or send it back as an open question; do not declare it ready because it "makes sense".
- **Do not choose the test framework.** The executable link is a dev decision; this command only checks that the scenario can be linked.

---

**Provenance**: the readiness criteria are sourced — INVEST (Cohn, p. 17-30), testability (p. 27), closed story (p. 76-77), the customer specifies the tests (p. 69). The `Given / When / Then` format is a kit notation, not Cohn's. The slicing principle is sourced (p. 75-76); the catalogue of patterns is not. The slicing gestures and the vertical cut come from Patton, `docs/agent-kit/user-story-mapping/` (p. 134-136, 228-232); the validity criterion of a slice comes from GOOS (p. 4, 39-41). The stability of the `S1…Sn` identifiers is a **kit convention**, not a Cohn rule: it makes coverage verifiable by `/verify-us`.

Team convention (doc startup 63): name the application use case **classes** (`Execute(input)`)
and their **mirror test files** `tests/usecases/<usecase>.test.ts` (or `_test.py`) in
`Implementation minimale par scénario`; put those mirror files (plus shared fixtures) in
`test-path`; SBE scenarios `S<n>` are `it("S<n> — Given ... When ... Then ...")` inside the
mirror files — never one file per scenario. Every repo keeps an architecture guard for
class + `execute` + mirror test.

