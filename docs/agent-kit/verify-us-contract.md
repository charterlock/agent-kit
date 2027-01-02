# `verify-us` deterministic contract — what the runner proves and what stays human

This document splits the `/verify-us` command into two parts: the subset that the runner
(next milestone, M2) can prove **deterministically** from filesystem, test output and
checksums, and the limits that remain **non-machine** and stay with the kit command, code
review and the human. The underlying scenario contract — two artifacts, the named-test
and `feature + step` links, the resolution order and the drift rule — is defined in
[scenarios-executables.md](scenarios-executables.md); the command itself is `/verify-us`.

## 1. Deterministic subset (machine, M2)

For each scenario `S<n>` declared in the Ready ticket (the canonical ticket produced by
`/refine-us`), the runner computes the following facts mechanically and records them as
evidence:

1. **Executable link exists.** Every `S<n>` has at least one **named test** carrying `S<n>`
   in its test name, located inside `test-path`. An `S<n>` found only in `docs/`, in a
   `.feature` without a step definition, or outside `test-path` is not a link. The link
   evidence is the `file:line` of the named test. The deterministic subset covers the
   default `named test` link only: a `.feature` `@S<n>` with its step definition
   (`feature + step`, valid under [scenarios-executables.md](scenarios-executables.md)) is
   outside the M2 deterministic subset and delegated to the `/verify-us` command, review
   and human; the runner reports it as unverified with that limitation, never as a
   machine pass.
2. **Green on the final tree.** The test is executed on the final tree with `test-command`
   and is green (exit 0, test passed); a skipped, xfail or disabled test is not green.
3. **Red first on the base.** When the comparison base is a commit, the runner replays the
   scenario's test in a **throwaway worktree** of the base with only the final test files
   copied from the diff (no production code). The result is per scenario:
   - **yes** — the test fails with an assertion failure or a missing behavior (function,
     endpoint, module not found): it was genuinely red on the base;
   - **no** — the test is already green on the base: the behavior pre-existed or the test is
     insensitive, so the scenario is **UNPROVEN**;
   - **not verified** — the replay could not run for an **environment** reason (missing
     dependency, broken environment, `staged` base, no per-scenario filter). A `not
     verified` is written in the limits and never counts as yes or no; it does not by itself
     turn a compliant scenario into a failure.
   The worktree is always removed, even on failure.
4. **Acceptance tests unchanged since approval.** The runner recomputes the
   **acceptance-test checksum** using the canonical serialization — files of `test-path`
   that carry the ticket's `S<n>` links, sorted by their relative POSIX path (UTF-8), each
   file contributing `path\0content\0` (relative path, a NUL byte, raw file content and a
   trailing NUL byte, no other separator or header), SHA-256 hex prefixed
   `sha256:<64 lowercase hex>` — and compares it with the approved checksum recorded in
   the run alongside the ticket fingerprint when the ticket was validated READY. Any file
   added, removed or modified in that set changes the checksum and fails the check,
   invalidating the evidence: the test was edited after approval, so the run must be
   re-validated by the PO. The checksum is reported alongside the evidence.

"Deterministic" means these checks depend only on the repo tree, the recorded checksum and
the runner's own output: the same inputs produce the same facts, with no language model and
no semantic judgement.

## 2. Non-machine limits (stay with the kit command, review and human)

The following checks are intentionally **outside** the deterministic contract. They remain
the responsibility of the `/verify-us` command as executed by an agent, of code review and of
the human (PO):

- **Assertion of the concrete Then values.** The command reads the body of each named test
  and checks that the exact, observable `Then` values of the ticket are asserted (a test
  carrying `S1` that asserts nothing, or asserts something else, is `UNPROVEN`). This is a
  reading of the test code, not a mechanical proof.
- **Test sensitivity.** Whether an assertion is strong enough to catch a defect (a boundary,
  a neighboring case) is not proven by green + red; sensitivity belongs to
  `mutation-testing`.
- **Out-of-scope intent.** Detecting that the diff implements an item listed in `Out of
  scope`, or a behavior not named by any scenario, requires reading the diff against the
  ticket's intent; it stays with the command, the reviewer and the PO.
- **Spec ↔ test wording and PO arbitration.** Whether a drifting wording or a pre-existing
  behavior is acceptable, and the final conformity decision, remain the PO's arbitration.
  The runner reports findings; the reviewer and the human decide.

The kit prefers `UNPROVEN` to an invented conformity: absence of evidence is never
`COMPLIANT`.

## 3. Verdicts

The contract has exactly three verdicts, each supported by **per-scenario evidence**. The
deterministic runner (M2) emits a **machine verdict** on the §1 subset only: it never fills
or judges the review/human columns (`Asserts Then?`, out-of-scope, wording/PO arbitration).
A full `COMPLIANT` requires every machine check to pass **and** the review/human columns to
be `yes`; until those columns are filled the status is `UNPROVEN` pending them.
`NON-COMPLIANT` is emitted when a machine check contradicts the ticket (for example a
checksum mismatch) or when a review/human finding contradicts it.

| Verdict | Meaning |
|---|---|
| `COMPLIANT` | Every `S<n>` has a valid executable link per [scenarios-executables.md](scenarios-executables.md) — a named test in `test-path` (machine §1), or a `.feature` `@S<n>` with its step definition (`feature + step`, evaluated by `/verify-us`, review and human, outside the M2 deterministic subset) — green on the final tree, red first `yes` on the base (when verifiable), acceptance tests unchanged since approval (checksum match), the assertions match the concrete `Then` values, out-of-scope is respected, and all review/human columns are `yes`. |
| `NON-COMPLIANT` | At least one scenario or the diff contradicts the ticket: no valid link while a `.feature`/test contradicts a scenario value, an assertion contradicting a `Then` value, out-of-scope implemented, an acceptance test modified since approval (checksum mismatch), or a review/human finding of contradiction. |
| `UNPROVEN` | Evidence is missing or insufficient: no executable link, test not green, test already green on the base (red first `no`), a test that asserts nothing or not the ticket's values, `spec only`, a `feature + step` link not yet verified by the command/review, a pending review/human column, or the suite could not run. |

A scenario whose red replay is `not verified` for an environment reason keeps its verdict
based on the other checks, with the limitation recorded explicitly.

### Per-scenario evidence row

Each scenario is reported with the same columns. `Link`, `Green?`, `Red first?` and
`Checksum` are machine-filled; `Asserts Then?` and the non-machine `Limits` entries are
filled by the `/verify-us` command, review or human:

| Scenario | Link (file:line) | Green? | Red first? (yes / no / not verified) | Checksum | Asserts Then? | Limits |
|---|---|---|---|---|---|---|

- `Link (file:line)` — the named test carrying `S<n>` inside `test-path`, with its exact
  `file:line` location.
- `Green?` — green result of the test on the final tree (`yes` / `no`).
- `Red first?` — `yes`, `no` (already green on the base → `UNPROVEN`) or `not verified`
  (environment error, `staged` base or no filter; reason in Limits).
- `Checksum` — the acceptance-test checksum compared with the approved checksum (match or
  mismatch).
- `Asserts Then?` — non-machine check by the command / reviewer (`yes` / `no` / `uncertain`).
- `Limits` — any `not verified` reason, wording drift, or missing evidence.

## 4. Scope recap

The deterministic runner (M2) proves: one named test per `S<n>` in `test-path`, green on the
final tree, red first `yes` replayed on a throwaway base worktree with only the final test
files copied, and acceptance tests unchanged since approval via checksum. Everything that
requires reading intent, judging assertion values or sensitivity, deciding out-of-scope or
arbitrating the result stays with the kit `/verify-us` command, code review, and the human
(PO).
