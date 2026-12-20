# Reusable orchestration graphs

The kit ships two graphs: **contracts**, not examples to copy. Each one names the nodes, executable gates, stops and suspensions of a path. They follow the format of the `agent-harness` skill; the source repository verifies them with `scripts/graph_check.py` (not shipped) — a graph in which a loop has no executable gate, a stop is a matter of judgment, or an open question has no decision-maker is rejected.

The TDD micro-cycle is a **versioned subgraph**: it lives in [`graphs/tdd-microcycle.graph`](graphs/tdd-microcycle.graph) and is called with `uses: tdd-microcycle@1`. The call node does not carry its own gate: the evidence is that of the subgraph's phases, and the input/output contract is checked (`with`, `out`, `max-depth`).

## 1. `feature-to-docs` — from feature to documented diff

The complete path: each step produces a proposal validated by a human (`human:PO`, `human:dev`) before the next one; the `tdd-pair` node delegates the loop to the `tdd-microcycle@1` subgraph, bounded by `max`; the `design-gate` node checks that the diff does not cross any boundary backwards before review; the `verify-us` node adds the scenario → executable link conformity gate before the documentation update.

```graph
graph: feature-to-docs
cap: deliver a feature validated by the PO, from goal to documented diff
start: impact-map

node impact-map
  does: turn the goal into an impact map
  check: none
  gate: human:PO
  sees: measures, actors, impacts, deliverables
  pass: backlog
  fail: stop:rejected

node backlog
  does: break into capabilities and US for the next cycle
  check: none
  gate: human:PO
  sees: capabilities, epic placeholders, US for the next cycle
  pass: refine-us
  fail: stop:rejected

node refine-us
  does: prepare the readiness gate
  check: none
  gate: human:PO
  sees: acceptance criteria, assumptions, READY or NOT READY verdict
  pass: tdd-pair
  fail: stop:not-ready

node tdd-pair
  does: have tdd-worker execute the TDD loop, one scenario at a time
  uses: tdd-microcycle@1
  with: scenario=<US>, test-command=`<project command>`, test-path=<tests path>, src-path=<src path>
  out: tdd-proof
  max: 3
  pass: design-gate
  fail: tdd-pair

node design-gate
  does: check that the diff does not cross any boundary backwards, relative to the baseline
  check: `<boundary-command>` and `<core-test-command>` and `test -z "$(git diff --name-only --diff-filter=ACM | grep -E '^(<domain-path>|<application-path>)/' | xargs grep -lE '<denylist>')"`
  gate: auto
  max: 2
  pass: code-reviewer
  fail: tdd-pair, suspend:boundary-decision

node code-reviewer
  does: review the diff, one catalogue at a time
  check: none
  gate: human:dev
  sees: findings ranked by severity, with file and line
  pass: verify-us
  fail: tdd-pair

node verify-us
  does: check that each US scenario has a located green test, and that the diff implements nothing out of scope
  check: `<test command>` and `grep -rn "S[0-9]" <test-path>`
  gate: human:PO
  sees: scenario → link → evidence table, COMPLIANT / NON-COMPLIANT / UNPROVEN verdict
  max: 2
  pass: sync-docs
  fail: tdd-pair

node sync-docs
  does: rewrite the docs that the diff invalidates
  check: none
  gate: human:PO
  sees: the documentation diff
  pass: stop:done
  fail: suspend:docs-conflict

stop done
  event: `<test command>` passes, `design-gate` reports no new violation, `/verify-us` returns COMPLIANT, and human:PO has merged the PR

stop rejected
  event: human:PO has rejected the goal or the backlog

stop not-ready
  event: human:PO has returned the NOT READY verdict

suspend docs-conflict
  asks: does the documentation update contradict a PO decision?
  owner: PO
  resume: sync-docs

suspend boundary-decision
  asks: is the boundary in the right place, or must we accept debt?
  owner: dev
  resume: design-gate
```

The `design-gate` gate runs on the diff, never on intent: the baseline is
captured by `tdd-pair` before the first red, and the gate compares only new
violations. The boundary command is therefore run in **delta mode** — the tool's native
mode, or a project script that compares sorted lists; the raw command is used only to
capture the baseline, otherwise the gate would fail on existing debt. A new violation
sends back to `tdd-pair` — we fix in the cycle, not in the review. Two identical failures
exhaust `max: 2` and suspend on `boundary-decision`: the question is no longer "how do we
pass" but "is the boundary in the right place". The contract for the four proofs is in
[`boundaries.md`](boundaries.md).

The `verify-us` gate looks for the `S<n>` marker in the tests folder, never in
`docs/us/` or in a `.feature` alone. If the project uses Gherkin, the second command
becomes `<runner> --tags @S<n>` and the `grep` runs on the step definitions; a `.feature`
without a step definition proves nothing. The contract for the two links is in
[`scenarios-executables.md`](scenarios-executables.md).

## 2. `tdd-microcycle` — the inner TDD loop

The micro-cycle is no longer copied into this document: it is shipped as a subgraph of the registry, in [`graphs/tdd-microcycle.graph`](graphs/tdd-microcycle.graph). Three phases (`red`, `green`, `refactor`) executed by an agent, one gate and one write boundary per phase, a single exit, a `test-design` suspension. Each phase names the skills to load: `red` loads `tdd-by-example`, `outside-in-tdd` and `clean-code`; `green` loads `tdd-by-example` and `clean-code` (relay to `clean-architecture` if a boundary or an invariant is revealed); `refactor` loads `refactoring` and `clean-code` and, if the refactor brings out concepts, patterns or boundaries, `clean-architecture` and `ddd-tactical`. The phase `check` keeps only the project's `${test-command}`. The cycle lock is enforced by the host executing the graph (K-005): a baseline snapshot is captured at the start of the call (excluding the host's state directory and ignored files), `red` may only change paths matching `${test-path}` and freezes the test files after its gate passes, `green` and `refactor` may only change paths matching `${src-path}` and cannot modify/add/delete test files (test paths take precedence when colocated with source). `test-path` and `src-path` accept exact files, directories or simple globs (`*`, `?`, `**`) separated by `;` (for example colocated Jest tests `**/*.test.*; **/*.spec.*` and `src-path: src/` or `.`). A later cycle captures a new baseline that includes earlier changes.

**TDD = several short calls, one behavior per call.** A parent graph that implements a feature chains `s1`, `s2`, `s3`…; each call starts from a scenario phrased in **Given-When-Then** (Given context, When action, Then observable result) and makes the design emerge through `red → green → refactor`. A single `red` node that writes all acceptance tests followed by a global `implement` node is not TDD: it is **batch test-first**. Gates must also prevent `green` and `refactor` from rewriting the red test (file boundary and test lock).

A parent graph calls it like this, one call per behavior:

```text
node s1
  does: have tdd-worker execute behavior 1
  uses: tdd-microcycle@1
  with: scenario=S1, test-command=`pnpm test -- src/review.test.ts -t "S1"`, test-path=src/review.test.ts, src-path=src/
  out: s1-proof
  max: 2
  pass: s2
  fail: suspend:dev-stuck

node s2
  does: have tdd-worker execute behavior 2
  uses: tdd-microcycle@1
  with: scenario=S2, test-command=`pnpm test -- src/review.test.ts -t "S2"`, test-path=src/review.test.ts, src-path=src/
  out: s2-proof
  max: 2
  pass: s3
  fail: suspend:dev-stuck
```

The call node has neither `check` nor `gate`: the gate is the subgraph's. `with` must provide all the inputs declared by the subgraph, `out` binds its outputs, `max-depth` bounds the call depth. A called subgraph declares a `version`, exactly one stop, and at least one executable gate. Call cycles are rejected: a subgraph does not call itself.

The gate commands (`pytest`, `mutmut`, `git diff`) illustrate checks; they do not come from the kit — the runner and paths depend on the project. What does not depend on the project is the inversion of the `red` gate: red is a success.

## 3. `tdd-cycle` — the TDD cycle in one call

The same TDD loop is also shipped as [`graphs/tdd-cycle.graph`](graphs/tdd-cycle.graph)
(`uses: tdd-cycle@1`) for callers that want the whole cycle in **one agent call and one
session** instead of three phase calls. It declares the same four inputs (`scenario`,
`test-command`, `test-path`, `src-path`), outputs `proof` and `files`, and contains a single
`agent: true` node `cycle` that chains `red` → `green` → `refactor` with the configured
`${test-command}` as its gate, `max: 2`, the exit `stop:done` and the suspension
`cycle-refused` (`owner: dev`, `resume: cycle`). The agent runs `${test-command}` exactly as
declared — no pipe, redirection, or chaining (for example no `2>&1 | tail`): the host checks
the configured command literally in the trace, so a wrapped command is refused as an altered
test command. `tdd-microcycle@1` stays the strict option
with one gate per phase; the two contracts are distinct and the calling graph picks one
explicitly.

A parent graph calls it like this, one call per scenario or finding:

```text
node s1
  does: have tdd-worker run the whole TDD cycle for behavior 1 in one call
  uses: tdd-cycle@1
  with: scenario=S1, test-command=`pnpm test -- src/review.test.ts -t "S1"`, test-path=src/review.test.ts, src-path=src/
  out: s1-proof
  max: 2
  pass: s2
  fail: suspend:cycle-design
```

The agent never proves its own order: the host executing `tdd-cycle@1` captures the baseline
at call start, reads the **observed activity trace** (files written/modified/deleted and
shell commands with results) and refuses the cycle with an explicit reason and persistent
proof when the test is not written before production code, when no assertion failure from
the configured `${test-command}` is observed before the first source change, when a test
changes after that red, when no success follows the implementation or the last change, when
a path outside `test-path` ∪ `src-path` changed against the baseline, when the final test is
unchanged, when the trace is absent/unreadable/malformed, or when the host's independent
replay of `${test-command}` fails. A refused cycle follows the `fail` edge and never records
a test lock; an accepted cycle records the test lock and its proof. The proof guarantees the
observed order and the perimeters, not that the test expresses the right need; one node call
is not one LLM request when the agent spawns subagents.

## 4. Review → fixes loop — `foreach` over findings

A tooled review produces structured findings; each finding is fixed by **its own** TDD cycle. The review node carries `review: code`, `grid: clean-code` and a human gate `human:dev`; the call node `foreach: review` iterates over the validated findings in the report and calls `tdd-microcycle@1` once per finding. The contract for the `findings` block and the `evidence/<review>.<attempt>.findings.json` file is in [`review-findings.md`](review-findings.md).

```graph
graph: review-fix-loop
cap: fix each finding from a review through a bounded TDD cycle, then review the diff again
start: review

node review
  does: review the diff with a single grid and produce the report with its findings block
  review: code
  grid: clean-code
  check: none
  gate: human:dev
  sees: the report, its verdict and its structured findings block
  pass: stop:done
  fail: fix

node fix
  does: fix each finding from the review, one finding per tdd-microcycle call
  uses: tdd-microcycle@1
  foreach: review
  with: scenario=${finding.id}, test-command=`<test command>`, test-path=<tests path>, src-path=<src path>
  out: fix-proof
  max: 3
  max-depth: 2
  pass: review
  fail: suspend:review-stuck

stop done
  event: `<test command>` passes and human:dev has approved the review

suspend review-stuck
  asks: does the finding resist the TDD cycle, or must the test or the contract be revised?
  owner: dev
  resume: review
```

**Bounding.** `foreach` requires a strictly positive integer `max`: it bounds the number of iterations and retries of the call node, finding by finding. `max-depth` bounds the call depth — here `2` allows the call to the `tdd-microcycle@1` subgraph without further recursion; `graph_check` rejects a depth that is too small or outside `1..8`. Each finding is a short call: a node that would fix all findings in a single call is not the expected shape — one call per finding. An exhausted budget takes the `fail` edge to the `review-stuck` suspension; we do not restart indefinitely.

**Resume.** The runner keeps the structured report in `evidence/<review>.<attempt>.findings.json` and the evidence of each child call (prefixed suspension, for example `fix.test-design`). After a suspension, `resume: review` reruns the review on the fixed diff: findings already fixed disappear from the new report, remaining or regressed findings return with new attempt identifiers. Resume therefore starts from the proven state, not from a counter in memory. In `with`, ${finding.<field>} exposes each field of the finding and ${finding.location} equals `file:line` (or `file` when `line` is `null`); an unknown placeholder is rejected by `graph_check`. A report without a `findings` block remains unstructured and provides no finding to iterate over: an absent block is accepted, a present invalid block is an explicit error.
