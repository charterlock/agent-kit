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

[`tdd-microcycle.graph`](tdd-microcycle.graph) — `tdd-microcycle@1`: three phases (`red`, `green`, `refactor`), one gate and one write boundary per phase, a single exit, a `test-design` suspension. The three phases are executed by an agent (`agent: true`); `red` writes the fingerprint of the files in `${test-path}` in `.agentkit/tdd/${scenario}.sha256`, and `green` as well as `refactor` check that this fingerprint is unchanged in addition to their write boundary (`git status --porcelain`); `red` also checks that `${src-path}` has not moved since the last `green`/`refactor` (`.agentkit/tdd/src.sha256`), which `green` and `refactor` rewrite after their gate. The red test can therefore be neither rewritten nor weakened, and subsequent cycles can restart from an already modified `${src-path}`. The call node of the `feature-to-docs` graph uses it; a review-fix graph calls it once per finding.

## What the contract does not prove

The call does not make the subgraph more honest. If the `red` gate is weak, the call inherits the weakness. The external proof remains replaying the test on the code from before the fix — a CI command, not a property of the format.
