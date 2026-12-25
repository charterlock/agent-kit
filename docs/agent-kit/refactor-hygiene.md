# Refactor and hygiene graph

One short template for **behaviour-preserving** work: technical debt, refactoring under a
test net, missing-coverage tests, and documentation drift. It delivers a reviewed diff with
executable gates, **no new behaviour** and **no SBE acceptance scenarios**: the gate is the
existing test suite, architecture guards, lint and the human review.

## 1. Routing: which template for which work?

| Work | Template | Acceptance red on the base? |
|---|---|---|
| Feature or user story | [standard US graph](standard-us.md), behaviour variant: one `tdd-cycle@1` per `S<n>`, then `verify-us`, `review`, `fix-findings` | yes, every `S<n>` |
| Bug with observable wrong behaviour | [standard US graph](standard-us.md), behaviour variant: `S<n>` describes the expected behaviour; its test is **red on the base** (the bug) and green after the fix. A rule/contract change goes back to the PO | yes: red is the proof of the bug |
| Test-only story or regression net | [standard US graph](standard-us.md), test-only variant (`agent: true` nodes, never `tdd-cycle@1`) | no: tests are green on the current tree |
| Debt, refactor, missing-coverage test, docs | this graph: `baseline` → `change` → `verify-us` → `review` → `fix-findings` → `done` | no: behaviour is unchanged; the tests net proves it |

A ticket without `S1…Sn` is never a feature ticket: do not force SBE scenarios onto a
hygiene change. When a "debt" actually changes an observable rule or a public contract, it
is a feature or a bug: route it to the standard US graph with the PO.

## 2. Hygiene ticket shape

```text
Hygiene : <id> — <title>
But : <one sentence, the cleanup or coverage gap to close>
Périmètre : <files or folders allowed to change>
Compatibilité : behaviour unchanged → existing tests that prove it (or "none")
Cadre d'exécution :
  test-command: <exact targeted test command>
  test-path: <tests>
  src-path: <source>
Out of scope : <what must not change>
Validation PO : READY par <actor>, <date>
Empreinte : sha256:<checksum of this block without this line>
```

Rules:
- no new public behaviour, no new DSL field, no contract change; if the change would alter
  behaviour, stop and re-route to the standard US graph;
- existing test assertions are not weakened: additions are allowed, modifications must be
  justified in the ticket and checked by the reviewer;
- the allowed paths replace `<allowed-paths-regex>` in the gates below.

## 3. Graph template

```graph
graph: refactor-hygiene
version: 1
cap: deliver one bounded behaviour-preserving refactor, debt cleanup, missing-coverage test or docs change under a test net, without new behaviour or SBE acceptance
start: baseline

node baseline
  does: verify the isolated worktree on the hygiene branch, the base revision as ancestor, an empty index, the hygiene ticket present in .agentkit and the targeted test command green before any edit
  check: `<targeted-test-command>` and `test "$(git branch --show-current)" != "main"` and `git merge-base --is-ancestor <base-ref> HEAD` and `test -z "$(git diff --cached --name-only)"` and `test -s .agentkit/<hygiene-ticket>.md`
  gate: auto
  pass: change
  fail: suspend:frame-invalid

node change
  does: perform the bounded behaviour-preserving change described in the hygiene ticket inside the allowed paths; keep existing test assertions intact (additions only unless the ticket justifies an explicit change), add no new public behaviour, no DSL field and no scope creep
  agent: true
  check: `<targeted-test-command>` and `<architecture-command>` and `<lint-command>` and `changed=$( { git diff --name-only <base-ref>..HEAD; git diff --name-only; git ls-files --others --exclude-standard; } | sort -u ); test -z "$(echo "$changed" | grep -v -E '<allowed-paths-regex>')"`
  gate: auto
  max: 2
  max_time: 1800
  pass: verify-us
  fail: suspend:change-stuck

node verify-us
  does: run the targeted tests, the full suite once, architecture guards and lint without changing any file, and confirm the worktree, base, scope and hygiene ticket evidence
  check: `<targeted-test-command>` and `<full-suite-command>` and `<architecture-command>` and `<lint-command>` and `test -s .agentkit/<hygiene-ticket>.md` and `test "$(git branch --show-current)" != "main"` and `git merge-base --is-ancestor <base-ref> HEAD` and `test -z "$(git diff --cached --name-only)"` and `changed=$( { git diff --name-only <base-ref>..HEAD; git diff --name-only; git ls-files --others --exclude-standard; } | sort -u ); test -z "$(echo "$changed" | grep -v -E '<allowed-paths-regex>')"`
  gate: auto
  max: 2
  pass: review
  fail: suspend:verify-failed

node review
  does: review the complete diff with code-reviewer on the clean-code grid (plus clean-architecture when a boundary moves) and let dev approve or send findings back; check that behaviour is unchanged, existing assertions are not weakened and the hygiene ticket scope is respected
  review: code
  grid: clean-code
  check: none
  gate: human:dev
  sees: the complete diff, the clean-code review report with its findings block, and the verify-us evidence
  max: 3
  pass: stop:done
  fail: fix-findings

node fix-findings
  does: fix each accepted review finding inside the allowed paths without weakening existing assertions or adding behaviour, then re-run the targeted tests, architecture and lint
  agent: true
  check: `<targeted-test-command>` and `<architecture-command>` and `<lint-command>` and `changed=$( { git diff --name-only <base-ref>..HEAD; git diff --name-only; git ls-files --others --exclude-standard; } | sort -u ); test -z "$(echo "$changed" | grep -v -E '<allowed-paths-regex>')"`
  gate: auto
  max: 2
  max_time: 1800
  pass: verify-us
  fail: suspend:fix-stuck

stop done
  event: `<targeted-test-command>` passes and `<architecture-command>` passes and human:dev has approved the review

suspend frame-invalid
  asks: is the worktree on the hygiene branch with the base revision as ancestor, an empty index, the hygiene ticket present and the targeted tests green?
  owner: dev
  resume: baseline

suspend change-stuck
  asks: does the blocked change reveal a behaviour change, a contract decision or an out-of-scope file that must be re-routed?
  owner: dev
  resume: change

suspend verify-failed
  asks: which targeted test, full suite, architecture, lint or scope gate failed and what remediation is allowed without changing behaviour?
  owner: dev
  resume: verify-us

suspend fix-stuck
  asks: does the remaining finding require a behaviour or contract decision instead of a bounded cleanup?
  owner: dev
  resume: fix-findings
```

## 4. Pre-flight guards

1. **No behaviour change**: if a promise of the ticket changes an observable result, route
   to the standard US graph with `S1…Sn` scenarios.
2. **Real gate commands**: copy the exact targeted test command, the full-suite command, the
   architecture command and the lint command from the project; include their environment.
3. **Bounded scope**: the allowed paths are listed in the ticket and enforced by the gates;
   a file outside them stops the change.
4. **Test net intact**: additions are welcome, weakening or deleting existing assertions is
   a review finding and a gate failure.
5. **No DSL creep**: reuse only existing fields (`agent: true`, `review: code`, `grid`,
   `gate: human:dev`, `suspend`). Validate the proposal with `scripts/graph_check.py` and
   `runner validate` before running it.
