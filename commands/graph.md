---
description: Turns a goal into an orchestration graph to validate — nodes, executable gates, event stops, suspensions on open questions. Use when someone wants a one-shot, reviewable graph specification from a goal: a chain of agents and human gates, with the exit condition made explicit.
agent: loop-engineer
---

Goal or intent: $ARGUMENTS

If the input above is empty, ask for the goal to turn into a graph, then stop. Without a goal, you do not know what the chain must produce: you do not invent it.

Load the `agent-harness` skill. For the rest, apply the method and rules of the `loop-engineer` agent: this command is a thin wrapper and does not copy its method.

For a user story, start from the standard US graph template below in this file: behavior variant (one `tdd-cycle@1` per scenario, `verify-us`, `review`, `fix-findings`, `stop done`) or test-only variant (agent nodes, no TDD cycle), with its pre-flight guards. The Ready ticket is the simple ticket produced by `/refine-us` (business only: US sentence, `S1…Sn`, `Compatibilité`, `Out of scope`, `Validation PO`); it carries no execution command. Resolve the exact gate commands (test command, test paths, report path, source scope) from the repository — package manifest, test runner config, existing tests — and write them in the graph nodes. Check the proposal with `scripts/graph_check.py`; a human validates it before execution.

## Output

You produce a **graph proposal to validate**. The command does not execute it: it returns the proposal.

## Standard US graph template

One short template for every user story: take a Ready ticket with concrete SBE scenarios
(`S1…Sn`) to a reviewed diff. For a behaviour-preserving refactor, debt cleanup,
missing-coverage test or docs change, use the
[refactor and hygiene graph](../docs/agent-kit/refactor-hygiene.md) instead. Reuse the
existing format and contracts — no new field, node type or subgraph.

### 1. Behavior story with a production change

One `tdd-cycle@1` call per scenario `S<n>` (the host refuses a cycle without a production
change), then `verify-us`, `review` and the bounded `fix-findings` loop. `fix-findings`
also uses `tdd-cycle@1`, one call per validated blocking or major finding (`foreach:
review`); minor and nit findings become debt instead of a cycle. `tdd-microcycle@1`
(three gated phases red/green/refactor) stays an optional strict variant for a risky
finding, not the default template. Repeat the `s<n>`
node for each scenario and replace the backticked placeholders with the exact commands
resolved from the repository.

```graph
graph: us-standard
cap: deliver one validated user story from its SBE scenarios to a reviewed diff with executable gates
start: s1

node s1
  does: have tdd-worker run the bounded TDD cycle for S1 in one call
  uses: tdd-cycle@1
  with: scenario=S1, test-command=`<test-command>`, test-path=<test-path>, src-path=<src-path>
  out: s1-proof
  max: 2
  max-depth: 2
  pass: s2
  fail: suspend:scenario-stuck

node s2
  does: have tdd-worker run the bounded TDD cycle for S2 in one call
  uses: tdd-cycle@1
  with: scenario=S2, test-command=`<test-command>`, test-path=<test-path>, src-path=<src-path>
  out: s2-proof
  max: 2
  max-depth: 2
  pass: verify-us
  fail: suspend:scenario-stuck

node verify-us
  does: check every S<n> has its named green test, the full suite and architecture pass once, lint has no new violation and the diff stays in scope
  check: `<targeted-test-command>` and `<full-suite-command>` and `<architecture-command>` and `<lint-command>`
  gate: auto
  max: 2
  pass: review
  fail: suspend:verify-failed

node review
  does: review the complete diff with code-reviewer on the clean-code grid and let dev approve or send findings back
  review: code
  grid: clean-code
  check: none
  gate: human:dev
  sees: the diff, the review report with its findings block and the verify-us evidence
  max: 3
  pass: stop:done
  fail: fix-findings

node fix-findings
  does: fix each validated blocking or major finding in its own bounded TDD cycle (one finding per call), starting with a failing test for a behaviour finding; move minor and nit findings to debt instead of cycling them
  uses: tdd-cycle@1
  foreach: review
  with: scenario=${finding.id} ${finding.title} at ${finding.location}, test-command=`<targeted-test-command>`, test-path=<test-path>, src-path=<src-path>
  out: fix-proof
  max: 2
  max-depth: 2
  pass: verify-us
  fail: suspend:fix-stuck

stop done
  event: `<targeted-test-command>` passes, `<architecture-command>` passes and human:dev has approved the review

suspend scenario-stuck
  asks: is the scenario unclear or does the implementation reveal a boundary decision?
  owner: dev
  resume: s1

suspend verify-failed
  asks: which scenario, suite, architecture or lint gate failed and what remediation is allowed?
  owner: dev
  resume: verify-us

suspend fix-stuck
  asks: does the remaining finding require a design decision instead of a bounded fix?
  owner: dev
  resume: fix-findings
```

### 2. Test-only story (no production change)

When the story only adds, fixes or characterizes tests (E2E, assertions, regression net),
do **not** call `tdd-cycle@1` or `tdd-microcycle@1`: their host contract refuses a cycle
without a production change. Use `agent: true` nodes with targeted executable gates.

```graph
graph: us-test-only
cap: deliver one validated test-only user story with no production change to a reviewed diff
start: tests

node tests
  does: write the acceptance or characterization tests for S1..Sn only, without touching production code
  agent: true
  check: `<test-command>` and `test -z "$(git diff --name-only <base> -- <src-path>)"`
  gate: auto
  max: 2
  max_time: 1800
  pass: verify-us
  fail: suspend:tests-stuck

node verify-us
  does: run the full suite and architecture guards once, lint with no new violation, and confirm the diff contains no production change
  check: `<full-suite-command>` and `<architecture-command>` and `<lint-command>` and `test -z "$(git diff --name-only <base> -- <src-path>)"`
  gate: auto
  max: 2
  pass: review
  fail: suspend:verify-failed

node review
  does: review the test-only diff with code-reviewer on the clean-code grid and let dev approve or send findings back
  review: code
  grid: clean-code
  check: none
  gate: human:dev
  sees: the diff, the review report with its findings block and the verify-us evidence
  max: 3
  pass: stop:done
  fail: fix-findings

node fix-findings
  does: fix the accepted review findings in tests only, without touching production code
  agent: true
  check: `<test-command>` and `test -z "$(git diff --name-only <base> -- <src-path>)"`
  gate: auto
  max: 2
  max_time: 1800
  pass: verify-us
  fail: suspend:fix-stuck

stop done
  event: `<test-command>` passes, `<architecture-command>` passes and human:dev has approved the review

suspend tests-stuck
  asks: does the test-only story require a production change or a clearer test seam?
  owner: dev
  resume: tests

suspend verify-failed
  asks: which full-suite, architecture or lint gate failed and what remediation is allowed without production change?
  owner: dev
  resume: verify-us

suspend fix-stuck
  asks: do the remaining findings require a production or contract decision instead of a test cleanup?
  owner: dev
  resume: fix-findings
```

### 3. Pre-flight guards

1. **Contract fit**: production change → one `tdd-cycle@1` per `S<n>`; test-only or
   regression-only scenario → `agent: true` nodes, never a TDD cycle; a compatibility
   promise is verified in `verify-us` or by a named test.
2. **Real gate commands**: resolve the exact commands from the repository (package manifest,
   test runner config, existing tests) and verify them on the real tree before launching.
   Never invent a test module, a file path or a fake check; include the environment a
   command needs (for example `PATH=... PYTHONPATH=...` for lint). The ticket carries no
   command.
3. **Gate discipline**: targeted tests in the coding nodes; the full suite, architecture
   and lint run **once** in `verify-us`; `stop done` and docs checks do not rerun the full
   suite.
4. **No DSL creep**: reuse only existing fields and contracts (`tdd-cycle@1`,
   `tdd-microcycle@1`, `review: code`, `foreach`, `suspend`).
5. **Validate before running**: `python3 scripts/graph_check.py <graph> --registry docs/agent-kit/graphs`
   and the project's `runner validate <graph>` must pass, and a human validates the
   proposal before execution.

`scripts/graph_check.py` is shipped in every built target (`scripts/graph_check.py` beside
the host folder and docs) so the proposal can be checked without the kit repository.

## Next step

The human named in each `gate: human:…` validates the proposal, the goal, the gates and the suspensions; an open suspension first waits for its `owner`. The kit does not ship an executor: the validated graph is handed to the project's executor, and `loop-engineer` audits it or evolves it.

## Refusals

The refusals are those of the `loop-engineer` agent: see its "Explicit refusals" section.
