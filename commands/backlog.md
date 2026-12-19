---
description: Turns a feature, a description or a specification file into a candidate backlog — capabilities, epic placeholders and detailed user stories for the next cycle only, in docs/us/. Do not code anything, do not decide anything.
---

Feature or spec: $ARGUMENTS

If the input above is empty, ask for the target feature **and the horizon** — how much of it goes into the next cycle — then stop. Without a horizon, you do not know what to slice, and you will slice everything.

Load `user-stories` before writing, and `story-slicing` for slicing. You produce a **candidate backlog**, not a commitment: every line remains to be validated by the PO.

## Steps

1. **Read the input.** A path → read the whole file. A description → take it as is, without filling gaps by inference. What is not written becomes a question, never a rule.
2. **Extract capabilities.** A capability is a goal that a role achieves, observable from the outside. The following are not capabilities: technical requirements (performance, security, format), interface decisions, rules without an actor. List them under "Out of backlog". Each capability receives a stable identifier `C1`, `C2`…: it is never renumbered.
3. **Judge the size, without slicing.** A capability that fits in 3 to 8 concrete scenarios is a story — kit threshold, not Cohn's. Beyond that, it is an epic: a placeholder, not a malformed story (Cohn p. 23-24). Never estimate in days or points — size is relative to the team (p. 23). A capability may also remain an epic for another reason, even in the next cycle: its rules are not given. Size is not the only reason not to slice — slicing without the rules produces invented slices.
4. **Place each capability on a horizon**: `next cycle` or `later`. If the horizon was not given, everything is `later` and you write no US.
5. **Write a file only for the stories in the next cycle.** An epic has no file: an index line and a goal sentence suffice. Do not overwrite an existing file: report it.
6. **Slice only what goes into the next cycle** and exceeds 8 scenarios: by operation or by data boundary (Cohn p. 25). Never by layer. An epic outside the next cycle is not sliced (Patton p. 240), it waits.
7. **Write `docs/us/00-index.md`**: a table ID / capability / level / horizon / stage / verdict (column `Stage`: see below), the "Out of backlog" section, the cross-cutting questions, and the `## Execution` block (see below). If the index already exists (created by `/setup`), keep its `## Execution` block as is and write the rest around it. Each story has its `docs/us/NN-<slug>.md` file, NN on two digits, lowercase slug without accents.
8. **Produce the report.**

## Template for a US

```text
# US-NN — <short title>

As a <role>, I want <capability>, so that <benefit>.

**Capability**: C<n> — <capability label>
**Impact**: I<n> — <supported impact, or `untracked` if the US does not come from a card>
**Source**: <feature, spec file, section>
**Validated by**: <to be written by the PO: their name and the date, YYYY-MM-DD>

## Scenarios

### S1 — <title>
Given <concrete context>
When <action>
Then <observable result>

## Assumptions
H1 — ...

## Open questions
Q1 — ...

## Out of scope
- ...

## Readiness
| Criterion | Yes / No |
|---|---|
| Role, capability and benefit in one sentence | |
| Closed: a goal achieved, not an activity | |
| Testable: the observation that proves completion is named | |
| Small: goes through the flow in a few days | |
| Error cases and limits written | |
| Out of scope written | |
| The PO has validated in this file | |

**Verdict**: `NOT READY` as long as the last line is not `Yes`.
```

## `Stage` column of the index

`Stage` names **the next command in the flow** for that US. Closed vocabulary: `/refine-us`, `tdd-pair`, `/verify-us`, `/sync-docs`, `delivered`, and `—` for an epic or a `later` capability. You write `/refine-us` for each written US; you never advance it, and you keep the value of a line already present.

It is a **view**: the `Verdict` and the `## Implementation` section of the US file are authoritative. If the index and the file diverge, the file wins and the discrepancy is reported. Each subsequent command says, in its "Next step", which value to write; the PO or the dev changes it.

## Execution block of the index

`docs/us/00-index.md` also carries the convention that links each scenario to its test. This
block is a slot: the dev fills it, `/verify-us` reads it. Do not choose any framework on the project's behalf.

```text
## Execution

| Field | Value |
|---|---|
| Test command | `<command>` |
| Tests folder | `<path>` |
| Default link | `named-test` or `gherkin` |
| Features folder | `<path>` (if Gherkin) |
| Features runner | `<command>` (if Gherkin) |
| Per-scenario filter | `<template>` |
```

The contract for the two links is in `docs/agent-kit/scenarios-executables.md`. A US
may override the convention with a line `**Test**: <command>` if its scenario requires a different runner.

## Response format

Return exactly this:

### Capabilities

| ID | Capability | Role | Level (story / epic) | Horizon | Why this level |
|---|---|---|---|---|---|

### Proposed slices

Only for capabilities in the next cycle that exceed 8 scenarios. For each one: the slices, their acceptance test in business language, and what they leave out.

### Written US

| File | Capability | Scenarios | Verdict |
|---|---|---|---|

### Epic placeholders

| Capability | Goal sentence | Why not now |
|---|---|---|

### Out of backlog

Technical requirements, interface decisions and rules without an actor, with their source.

### Open questions

One question per line, prefixed `Q1`, `Q2`… No invented answer.

### Next step

One line per case encountered, never more than four:

- Open questions → the PO answers first; no US advances with an invented rule.
- No horizon given (everything is `later`) → the PO names what goes into the next cycle, then rerun `/backlog`.
- Backlog reviewed by the PO → `/refine-us docs/us/NN-<slug>.md`, on **one** US in the next cycle.
- `## Execution` block still placeholders → `/setup` detects it, or the dev fills it, before `tdd-pair`; `/verify-us` reads it.

End with the counters: number of capabilities, epics, written US, questions.

## Rules

- Never present an assumption as a validated criterion.
- Never invent an amount, a deadline, a role or a business rule: it is an open question.
- Do not estimate: no points, no days, no "relative size". The kit has no estimation skill.
- Do not slice an epic that is not in the next cycle: a placeholder that gets sliced becomes a construction plan.
- A capability blocked by an unknown rule remains an epic placeholder, even in the next cycle: name the question, not the slice.
- Do not treat "this is an epic" as a reproach: it is horizon information (`story-slicing`).
- Do not name a slicing technique (SPIDR…) as if it came from the kit: the principle is sourced (Cohn p. 75-76), the pattern catalogue is not.
- A written US remains `NOT READY` as long as the line "The PO has validated in this file" is not set to `Yes` **and** the `**Validated by**` line does not carry a name and a date. These two entries are the validation gesture: they belong to the PO, you never fill them in, even if you are told "it's validated".
- **Identifiers are stable**: a capability `C1` and a scenario `S1` are never renumbered, even after slicing. A new element takes the next number.
- **A scenario identifier is an executable handle**: `S1` is what the test will carry (`test_s1_…` or `@S1`). Changing it breaks the link.
- **Do not invent an impact**: if the US does not come from an impact card, write `**Impact**: untracked` — that is information, not a defect.
- **The `## Execution` block chooses no framework**: it names the command and the folder that the project already uses, or leaves the placeholder. The dev fills it.
- Write only in `docs/us/`. Do not code anything, do not test anything.

---

**Provenance**: the epic as a story that is too large and as a placeholder, and its two forms COMPOUND / COMPLEX, come from Cohn (p. 6, 14, 23-25); slicing by operation or by data boundary too (p. 25); the `slice the cake` principle as well (p. 75-76). Just-in-time and the verticality of a slice come from Patton, `docs/agent-kit/user-story-mapping/` (p. 240, 134-136). Capability extraction itself has no source in the kit. The identifiers `C1`, `I1`, `US-NN` and `S1…Sn`, and the stability rule, are **kit conventions**: they make the chain US → scenario → link → test verifiable by `/verify-us`.
