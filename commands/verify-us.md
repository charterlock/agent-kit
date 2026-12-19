---
description: Verifies that a delivered diff covers the scenarios of a US — locates the executable link for each scenario (named test or .feature + step definition), runs the suite, returns one piece of evidence per scenario and a COMPLIANT / NON-COMPLIANT / UNPROVEN verdict. Modifies neither the US, nor the code, nor the tests.
isolation: child
---

US and scope: $ARGUMENTS

The scope is a **US** (`docs/us/NN-<slug>.md`) and a **diff** (`HEAD~1..HEAD`, `staged`, a commit), optionally followed by a **test command**. If the US or the comparison base is missing, ask for them then stop. Without a US, there is no scenario; without a diff, there is no delivery.

You produce a **conformity finding**, not a decision: the final verdict remains with the PO. You modify neither the US, nor the code, nor the tests.

A scenario is linked in two ways: a **named test** that carries `S<n>` (default), or a **`.feature`** `@S<n>` with its **step definition** (Gherkin option). The contract is in `docs/agent-kit/scenarios-executables.md`. A `.feature` without a step definition or runner is a specification, not evidence.

## Skills to load

| Question | Skill |
|---|---|
| What proves that a feature is finished? | `outside-in-tdd` |
| Are the spec and the test the same artifact? | `specification-by-example` |
| Is this scenario an observable and testable behavior? | `user-stories` |
| Does the test really detect a defect? | `mutation-testing`, only if sensitivity is requested |

Two are enough: `outside-in-tdd` for the gate, `specification-by-example` for spec → test traceability.

## Steps

1. **Read the US in full.** The file is the US, not its path. Check the `Readiness` block: if the verdict is not `READY`, stop — a US that is not ready is not verifiable.
2. **Extract the scenarios.** Each `S1…Sn` is a line of the verification. Do not add any, do not merge any, do not renumber any. The identifier is the key to the executable link.
3. **Read the execution convention.** Open `docs/us/00-index.md` and its `## Execution` block: test command, tests folder, default link, features folder and runner, per-scenario filter. If the block is missing, detect the test command and folder in the project; if you cannot decide, ask and stop. Never guess a framework.
4. **Read the diff.** `git diff <range>`, `git diff --cached` or `git show <commit>`. Also read `git status` for untracked files. If the diff is empty, stop.
5. **Locate one piece of evidence per scenario.** Search in this order:
   - a **named test** that carries `S<n>` in the tests folder (`grep -rn`, or the project's tool);
   - otherwise, a **`.feature`** `@S<n>` **and** the step definition that links it. If the step definition exists, the link is `feature + step`; if it is missing, the scenario is `spec only` and `UNPROVEN`;
   - an `S<n>` found only in `docs/` or in an unlinked `.feature` never counts as evidence.
   Prefer the acceptance test: a unit test that carries the identifier is partial evidence, not conformity.
6. **Run the suite and the filter.** Run the project's test command, once for the suite. If the runner can filter by scenario (`-k S1`, `--tags @S1`, `-t "S1"`, `--grep S1`), run the filter again and note the output. If the filter does not exist, map by test name and note the limitation. A `.feature` is never executed by a `grep`: only the features runner's output proves anything.
7. **Read the body of each linked test and its assertions.** A green test that checks nothing is green forever. For each `named test` or `feature + step` link, open the test (or the step definition) and note what it asserts:
   - **no assertion** (empty body, `pass`, only a call, commented-out assertion or behind a `skip`): the scenario is `UNPROVEN`, `Green?` is `no`; the reason is written "asserts nothing";
   - **assertions present, but none of the concrete values of the US's `Then` is asserted** (the test calls the code and checks something else, or only that it does not crash): `UNPROVEN`, with the missing US value;
   - an assertion that goes through a helper: follow it one level; if you cannot say what it asserts, it is `UNPROVEN` with that reason, not `COMPLIANT`.
   You read the test, you do not rewrite it, and you do not conclude on its sensitivity (`mutation-testing`).
8. **Check spec ↔ link drift.** The test must carry the identifier and the concrete values of the scenario. An assertion that contradicts a value or the expected result is `NON-COMPLIANT`; a wording divergence is a signal listed in the limits. The kit does not semantically compare the two texts.
9. **Verify red first.** Only if the comparison base is a commit (not `staged`) and you can run the test alone. A test already green before the diff does not prove that the diff delivers the scenario.
   - Create a throwaway tree: `git worktree add --detach "$(mktemp -d)" <base>`. Your worktree and your index do not change.
   - Copy **only** the test files from the diff into it (versions from `HEAD`), not the production code.
   - Run the scenario's test (filter `S<n>` or file). Note the command and the output.
   - Remove the tree (`git worktree remove --force`), even if the test failed.
   Read the failure reason: only an **assertion** failure (or "function not found" because the behavior does not yet exist) counts as red. An environment error (missing dependency, broken import, unavailable database) proves nothing: `not verified`.
   Result per scenario: `yes` (fails on the base for the right reason), `no` (passes on the base: the behavior pre-existed or the test is insensitive) or `not verified`. A `no` makes the scenario `UNPROVEN`: this diff did not make it go from red to green, and it is up to the PO to say whether the pre-existing behavior is enough. A `not verified` does not change the verdict, but is written in the limits.
10. **Check out-of-scope.** If the diff implements an item listed in `Out of scope`, the verdict is `NON-COMPLIANT`.
11. **Spot behavior outside the US.** An endpoint, command, option, screen or public function not tied to a scenario: flag it. It is not automatically a failure — except if it contradicts a scenario or the out-of-scope.
12. **Return the verdict.** `COMPLIANT`, `NON-COMPLIANT` or `UNPROVEN`, with the evidence per scenario and the link type.

## What the command proves — and what it does not prove

It proves: each scenario has a located **executable link** (named test, or feature + step definition), that link is green, **it asserts the scenario's values**, it was **red on the base** when the base is verifiable, and the diff does not implement the out-of-scope.

It does not prove: that the test is sensitive beyond this check (a present assertion may remain too weak: `mutation-testing`), that red preceded the code **in the order the developer worked** (red on the base proves that the test fails without the diff, not the writing order; order comes from `tdd-pair`), that the `.feature` and the US say exactly the same thing beyond the values checked, that the runner actually executed the scenario if its output is not provided, nor that the behavior matches the PO's intent beyond the scenario text.

## Response format

Return exactly this. If you are launched as a subagent ("You are a subagent…" at the top of your instructions), your reply starts with this line, alone: `Full report from /verify-us. Paste it in full into your reply to the user: do not summarize it, do not remove any column or section, do not rephrase the verdict, and do not add any proposal to modify the code, the US or the tests.`

### Verdict

`COMPLIANT` | `NON-COMPLIANT` | `UNPROVEN` — one sentence. The per-scenario verdict is read in the table; do not add a "per-scenario verdict" paragraph. Then the line `Report written: docs/us/verification/NN-<slug>.md` (see "Writing the report").

### Scenario coverage

| Scenario | Type | Link (file:line) | Green? (yes / no / partial) | Asserts? | Red first? | Evidence |
|---|---|---|---|---|---|---|

`Type` is `named test`, `feature + step`, `unit (partial)` or `spec only`. A
`spec only` link never makes the scenario green. `Asserts?` is `yes` (the values of
`Then` are asserted), `no` (nothing, or not those values) or `uncertain` (opaque helper).
`Red first?` is `yes`, `no` or `not verified` (step 9); a cell `no`, `uncertain`
or `not verified` is explained in "What the verification does not prove".

### Uncovered scenarios

One line per scenario without an executable link, with the search performed.

### Specifications without executable evidence

One line per `.feature` or Markdown scenario that exists without a step definition or runner,
with the search performed and the mention `spec only`.

### Out-of-scope implemented

One line per item of `Out of scope` that the diff implements.

### Behavior outside the US detected

The public behaviors of the diff that no scenario names. `None` if the diff only covers the scenarios.

### What the verification does not prove

One line per observed limit: unfiltered test, scenario whose test asserts nothing or not its values, red first `not verified` (with the reason: `staged`, no filter, environment), scenario depending on an unvalidated assumption, runner unavailable.

### Next step

One line, the one for the verdict:

- `COMPLIANT` → set the US's `Stage` to `/sync-docs` in the index (this command does not write), then `/sync-docs <diff>`, with the report file; the PO then decides whether to merge.
- `NON-COMPLIANT` → have the failing lines fixed by `tdd-pair` (input D, one per turn); implemented out-of-scope is removed or settled by the PO.
- `UNPROVEN` → provide the missing evidence (linked test, command, runner), then rerun `/verify-us`. Pre-existing behavior (`Red first? no`) remains with the PO.

### To continue, I need:

One precise action: provide the test command, locate the test for `S3`, settle scenario `S4`, or have the out-of-scope fixed. Write it in text, without calling the `question` tool: the report must remain your last message.

## Rules

- **The report is your last message.** Launched as a child, only your last message returns to the caller: nothing after the report, no question, no summary, no comment. Blocking questions (missing US or base) are asked **before**, with the `question` tool, **after** reading `docs/us/00-index.md`: do not ask what the `## Execution` block already declares. One single call, and each question carries `question`, `header` and `options` (a flat `questions` array, never nested); if the tool rejects the call, fix it and call it again.
- **Never modify** the US, the code or the tests: you produce a report, and your only write is `docs/us/verification/`.
- **Never invent a test** or count a `skip`, `xfail` or disabled test as green.
- **A `.feature` is not a test.** Without a step definition and without a runner, it proves nothing: `UNPROVEN`.
- **Do not confuse spec and evidence.** A `.feature` file found by `grep` is not runner output.
- **The US remains the spec.** The test carries the identifier and the concrete values; a divergence in value or expected result is `NON-COMPLIANT`.
- **Do not guess the convention.** Read `docs/us/00-index.md` (`## Execution`); if it is missing and the project does not allow deciding, ask.
- **A test that carries `S1` but asserts nothing, or does not assert the scenario's values, proves nothing**: `UNPROVEN`.
- **A test already green on the base does not prove delivery**: `UNPROVEN`. Never modify the worktree to verify it: throwaway tree, removed afterwards.
- **A red caused by the environment is not red**: `not verified`, never `yes`.
- **A unit test alone does not prove an acceptance scenario**: mark `partial` and say what is missing.
- **Always show the command and its output.** A conclusion without output is an opinion.
- **Absence of evidence remains absence of evidence**: `UNPROVEN`, never `COMPLIANT`.
- **Out-of-scope is a hard rule**: implemented = `NON-COMPLIANT`.
- **Behavior outside the US is a signal**, unless it contradicts a scenario or the out-of-scope.
- **Do not renumber** the scenarios, even if the logical order seems better.
- **Do not judge test quality** beyond what the command proves (assertion of values, red on the base): fine-grained sensitivity belongs to `mutation-testing`.
- If the suite cannot be run (permission, missing runner), say so and return `UNPROVEN`.

## Writing the report

**By default**, write the full report to `docs/us/verification/NN-<slug>.md` (same `NN-<slug>` as the US), before your last message; a rerun replaces it. The file reproduces the report exactly as you will return it: verdict, all sections, with the commands and outputs. Your final message also reproduces it in full and the line `Report written: <path>` follows the verdict: if the caller summarizes it, the file keeps everything. This is the only file you write: never in the US. It does not replace the `## Implementation` section of the US, which `/sync-docs` writes. If writing is impossible: say so in "What the verification does not prove".

---

**Provenance**: the acceptance test as the definition of "done" (GOOS p. 39-41), the executable spec as test and living documentation (Adzic p. 20-23), automation without changing the spec (Adzic p. 136-160), the executable gate and the event stop (`agent-harness`). The identifier chain `US → S → link → test`, the two links, the `## Execution` block, the `Type` column, the evidence table and the three verdicts are **kit conventions**, not rules from those books. The kit prefers `UNPROVEN` to an invented conformity.
