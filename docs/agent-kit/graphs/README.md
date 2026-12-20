# Subgraph registry

A reusable subgraph is a **versioned contract**, not an example to copy. The registry lives here: one `.graph` file per subgraph, resolved by `uses: name@version`. The design note — state of the art, discarded options, limits — is in [`design.md`](design.md).

## Why a registry

A flat graph forces a method to be copied into every path. The copy drifts: a gate fixed in one place remains wrong in the other. The registry provides a single definition, a version, and an input/output contract.

The distinction is BPMN's:

- **embedded subprocess**: same identity, same scope, no result of its own. Useful for grouping.
- **call activity**: separate instance, own state, version, own gates. Useful for reuse.

A subgraph that has its own lifecycle, its own suspension and its own gates is a **call**.

## The contract

```text
node s3
  does: have tdd-worker execute S3
  uses: tdd-microcycle@1
  with: scenario=S3, test-command=`pytest -q -k S3`, test-path=tests/, src-path=src/
  out: s3-proof
  max: 2
  max-depth: 2
  pass: s4
  fail: suspend:dev-stuck
```

| Field | Role | Rejected if |
|---|---|---|
| `uses` | `name@version` of the subgraph | version missing, subgraph not found |
| `with` | the inputs declared by the subgraph | missing or unknown input |
| `out` | binds the subgraph outputs | unbound output |
| `max` | bounds retries of the call | unbounded loop |
| `max-depth` | bounds call depth | outside 1..8, or smaller than the actual depth |
| `pass` / `fail` | the edges after success or failure | non-existent target |

A call node **carries neither `check`, nor `gate`, nor `sees`**: the gate is the subgraph's. A second gate on the call node can contradict the first.

A called subgraph:

- declares an integer `version`;
- declares its `inputs` and `outputs`;
- has **exactly one `stop`**;
- has **at least one executable gate**;
- does not call itself: call cycles are rejected.

The host executing the call prefixes the child's suspensions (`s3.test-design`), maps its failure to the parent's `fail` edge, and keeps its history as evidence. The kit ships the contract; it does not ship the executor.

For a TDD implementation, one call = one scenario or finding; no catch-all `red` node that writes all tests before a global `implement` (batch test-first).

## The shipped subgraph

[`tdd-microcycle.graph`](tdd-microcycle.graph) — `tdd-microcycle@1`: three phases (`red`, `green`, `refactor`), one gate and one write boundary per phase, a single exit, a `test-design` suspension. The three phases are executed by an agent (`agent: true`); each phase `check` is limited to the project's `${test-command}` (`AssertionError` in `red`, success in `green`/`refactor`). The cycle lock is enforced by the host executing the graph (the executor implementing this contract, K-005): it captures a baseline snapshot at the start of the call (excluding its own state directory and ignored files), enforces `${test-path}` as the only write area for `red` and freezes the test files after `red`, then restricts `green`/`refactor` to `${src-path}` while refusing any test change; `test-path`/`src-path` accept files, directories or simple globs (`*`, `?`, `**`) separated by `;` (for example colocated Jest tests `**/*.test.*; **/*.spec.*`). Prior changes (including structural nodes) are part of the new baseline, and a subsequent cycle restarts from the current worktree. The shipped graph contains no Git command and no `.agentkit` state. The call node of the `feature-to-docs` graph uses it; a review-fix graph calls it once per finding.

[`tdd-cycle.graph`](tdd-cycle.graph) — `tdd-cycle@1`: the full TDD cycle (`red`, `green`,
`refactor`) run by a **single agent node in a single call and session**. Inputs are
`scenario`, `test-command`, `test-path`, `src-path`; outputs are `proof`, `files`. One
`agent: true` node carries `check: \`${test-command}\``, `gate: auto`, `max: 2`, exits on
`stop:done` and suspends on `cycle-refused` (`owner: dev`, `resume: cycle`). The agent runs
`${test-command}` exactly as declared — no pipe, redirection, or chaining (for example no
`2>&1 | tail`); a wrapped command is refused as an altered test command. The host
enforces the contract outside the agent session: baseline snapshot at call start, observed
activity trace (files touched and shell commands with their results, including that the red
assertion was produced by the configured `${test-command}`), no test change after the first
red, independent final replay of `${test-command}`, test lock only on acceptance, and an
explicit persistent proof for every verdict (refused cycles follow the `fail` path without a
test lock). The strict three-phase `tdd-microcycle@1` remains available and distinct: a
calling graph chooses `uses: tdd-cycle@1` for one call per scenario, or
`uses: tdd-microcycle@1` when it wants one gate per phase. The shipped graph contains no Git
command and no `.agentkit` state.

## What the contract does not prove

The call does not make the subgraph more honest. If the `red` gate is weak, the call inherits the weakness. The external proof remains replaying the test on the code from before the fix — a CI command, not a property of the format.
