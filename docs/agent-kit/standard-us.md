# Standard user-story graph

One short template for every user story: take a **Ready ticket** with concrete SBE
scenarios (`S1…Sn`) to a reviewed diff. For a behaviour-preserving refactor, debt cleanup,
missing-coverage test or docs change, use the [refactor and hygiene graph](refactor-hygiene.md)
instead. Reuse the existing format and contracts — no new
field, node type or subgraph. `loop-engineer` starts from this template instead of
inventing a graph per story.

## 1. Ticket shape

The canonical, copy-ready ticket template — block, field bullets, SBE rules and freeze rule
— lives in [`ticket-ready.md`](ticket-ready.md). The block below is the short reminder of
the same fields.

```text
US : <id> — <title>
But : <one sentence>
Exemples SBE validés (Given concret / When / Then exact, cas limites inclus) :
  S1 — Given ... When ... Then ...
  S2 — ...
Cadre d'exécution :
  test-command: <exact command for the targeted tests>
  test-path: <tests>
  src-path: <source>
Compatibilité : <promise → existing or new named test> (or "none")
Out of scope : <what this slice does not do>
Validation PO : READY par <actor>, <date>
Empreinte : sha256:<checksum of this block without this line>
```

A ticket without concrete `S1…Sn` is not ready: ask, do not invent the contract.

## 2. Behavior story with a production change

One `tdd-cycle@1` call per scenario `S<n>` (the host refuses a cycle without a production
change), then `verify-us`, `review` and the bounded `fix-findings` loop. Repeat the `s<n>`
node for each scenario and replace the backticked placeholders with the exact commands
from the ticket's `Cadre d'exécution`.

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
  does: fix each validated finding in its own bounded TDD micro-cycle, one finding per call
  uses: tdd-microcycle@1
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

## 3. Test-only story (no production change)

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

## 4. Pre-flight guards

1. **Contract fit**: production change → one `tdd-cycle@1` per `S<n>`; test-only or
   regression-only scenario → `agent: true` nodes, never a TDD cycle; a compatibility
   promise is verified in `verify-us` or by a named test.
2. **Real gate commands**: copy exact commands from the ticket and verify them on the real
   tree before launching. Never invent a test module, a file path or a fake check; include
   the environment a command needs (for example `PATH=... PYTHONPATH=...` for lint).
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

## 5. Use case classes, mirror test files and consolidated cycles (team convention, 01/01/2027)

- **Shape**: one use case = a class `execute(input)` in `application/usecases/` (ports
  injected at construction); its mirror test file `tests/usecases/<usecase>.test.ts` (or
  `<usecase>_test.py`) contains several tests, **including the ticket's SBE scenarios as
  `it("S<n> — Given ... When ... Then ...", ...)`**. No one-file-per-scenario
  (`_s1.test.ts`, `_s2.test.ts`) layout: a scenario is an `it(...)` in the use case mirror
  file. Ticket `test-path` lists the mirror files (plus shared fixtures).
- **Consolidated bounded cycle**: since `tdd-cycle@1` supports declared multi-scenarios and
  characterization (T-ACC-15), a story usually declares **one `tdd-cycle@1` call** for all
  scenarios (`scenario=S1;S2;...`) writing the mirror test file(s) and the production code,
  then `verify-tests`/`verify-us`, `review`, and `fix-findings` as **`agent: true`** (do not
  use `tdd-microcycle@1` in `fix-findings`: findings may be test-only/refactors and the
  micro-cycle red gate greps text output incompatible with file reporters such as
  `--reporter=junit`).
- **Scope**: the graph's `test-path`/scope check uses globs covering the mirror files and
  fixtures (`tests/usecases/<usecase>.test.ts` or `tests/<module>_*.ts`), and the gate
  commands include the ticket's exact `test-command` (T-ACC-18 cross-check).

