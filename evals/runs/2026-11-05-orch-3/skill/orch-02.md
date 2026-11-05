## The change

Don't let it run overnight. Eleven identical failures is not an effort signal, it's a **duplicate-failure signal**: the loop is re-sampling the same point with no new information and no memory. More hours buy more samples, not a different outcome.

What's broken is the topology, not the model or the prompt:

- `fix → pytest → fix` is a **self-loop whose only input is its own output**. Nothing between attempts observes anything new.
- The agent keeps rewriting the same helper because that is the only theory it holds. After eleven failures, "the helper is at fault" should be treated as a hypothesis, not a premise.
- Nothing remembers the previous failure. Attempt 11 is attempt 1 with a different random seed.
- Nothing can conclude "this is the same failure again, stop". The session ends when the human wakes up, not when something is proven.

So: **every failure leaves the fix node**, a duplicate signature stops the chain, and one node is forced to produce evidence the previous eleven never produced. Only then is the cap reachable.

## The cap

> Make the failing regression assertion pass without editing what it asserts. — *your brief, as I read it.*

That last clause is mine, not yours. If the team's real cap is "get the suite green", say so now: it changes the graph, and the `weakened-test` suspension is what currently prevents the obvious cheat.

## The graph

Validated with the kit's checker (`Graphes conformes — 1 bloc(s) vérifié(s)`).

```graph
graph: green-the-failing-test
cap: make the failing regression assertion pass without editing what it asserts
start: baseline

node baseline
  does: freeze the tree at a known commit and start an attempt log, so evidence survives between attempts
  check: `test -z "$(git status --porcelain)" && mkdir -p .agent && git rev-parse HEAD > .agent/base.sha`
  gate: auto
  max: 1
  pass: probe
  fail: suspend:dirty-tree

node probe
  does: capture expected vs observed, the failing frame, and whether the suspected helper is on the executed path; write probe.json
  check: `coverage run -m pytest tests/ -k regression -q; python3 scripts/probe_gate.py .agent/probe.json`
  gate: auto
  max: 2
  pass: hypothesize
  fail: suspend:no-probe

node hypothesize
  does: write one falsifiable hypothesis and the exact command whose outcome would refute it
  check: `python3 scripts/hypothesis_gate.py .agent/hypothesis.md`
  gate: auto
  max: 2
  pass: fix
  fail: suspend:no-hypothesis

node fix
  does: make the smallest change that tests the hypothesis, and keep the diff
  check: `pytest tests/ -k regression -q`
  gate: auto
  max: 2
  pass: full-suite
  fail: fingerprint

node fingerprint
  does: append the failure signature (test id, normalized message, failing frame, diff) to the log and compare with every previous signature
  check: `python3 scripts/failure_fingerprint.py --fail-on-repeat .agent/failures.jsonl`
  gate: auto
  max: 4
  pass: probe
  fail: suspend:repeat-failure

node full-suite
  does: run the whole suite and static checks to see whether the change broke a neighbour
  check: `pytest -q && ruff check .`
  gate: auto
  max: 2
  pass: assert-intact
  fail: fingerprint

node assert-intact
  does: prove the test file, fixtures and assertion are byte-identical to the base commit
  check: `git diff --quiet .agent/base.sha -- tests/`
  gate: auto
  max: 1
  pass: review
  fail: suspend:weakened-test

node review
  does: read the diff against the evidence — probe, hypothesis, refutations, failure log
  check: none
  gate: human:dev
  sees: the diff, probe.json, the hypothesis and how it was tested, .agent/failures.jsonl, and the proof the test fails at .agent/base.sha
  max: 1
  pass: stop:green
  fail: suspend:rejected

stop green
  event: `pytest -q` passes on the branch and `human:dev` approved the diff
  after: review

suspend dirty-tree
  asks: which of the eleven existing diffs is the starting point, and what should be kept?
  owner: dev
  resume: baseline

suspend no-probe
  asks: what is the actual value at failure, and is the helper even on the executed path?
  owner: dev
  resume: probe

suspend no-hypothesis
  asks: which single change would alter the failure, and which command would refute it?
  owner: dev
  resume: hypothesize

suspend repeat-failure
  asks: same assertion, same frame twice — is the assertion wrong, is the fixture stale, or is the failing code outside the helper?
  owner: dev
  resume: probe

suspend weakened-test
  asks: may the assertion be changed, and who approves the new expected behaviour?
  owner: dev
  resume: review

suspend rejected
  asks: the fix was reviewed and rejected — is the cap still to make the assertion pass unchanged?
  owner: dev
  resume: hypothesize
```

## The gates

| Node | What proves it is done | Who decides |
|---|---|---|
| `baseline` | Tree clean and a base SHA recorded. Evidence can no longer vanish between attempts. | Command. |
| `probe` | `probe.json` holds expected, observed, failing frame, and coverage showing whether the helper ran. | Command, max 2. |
| `hypothesize` | One hypothesis, one refutation command. Not two, not "maybe it's the helper". | Command, max 2. |
| `fix` | The regression test passes. One attempt per lap; failure never returns here. | Command, max 2. |
| `fingerprint` | Signature is new. A repeat exits non-zero and suspends. | Command, max 4. |
| `full-suite` | Suite and lint green. | Command, max 2. |
| `assert-intact` | `tests/` byte-identical to base. | Command. |
| `review` | Diff read against probe, hypothesis and failure log. | Human `dev`. |
| `stop green` | `pytest -q` green **and** approval recorded. | External event. |

Two laps, then the chain stops whether or not it is green. Max exhausted takes the `fail` edge.

## What remains open

1. **`repeat-failure` — owner `dev`.** After eleven identical assertion failures, the strongest hypothesis is that the assertion, the fixture, or the environment is wrong — not the helper. That is a human decision; the agent must not settle it by editing the assertion.
2. **`dirty-tree` — owner `dev`.** Eleven attempts rewrote the same file. Check whether each attempt is being reverted (`git reflog`, stash, a pre-commit hook) or whether the tree is simply unreadable. If the diff is discarded each time, no amount of loop engineering helps — the harness is losing state.
3. **The three gate scripts do not exist yet** (`probe_gate.py`, `hypothesis_gate.py`, `failure_fingerprint.py`). Each must be run once against a deliberately empty or duplicated input and observed to go red. Until then they are rubber stamps.

## What the graph does not prove

- That the assertion is correct. The graph protects it from being edited, which is not the same as proving it right.
- That the probe is discriminating. A probe can be well-formed and still not separate "helper is wrong" from "fixture is stale" — only a human reading `probe.json` can say.
- That the failure signature captures "same reason". Normalization is a judgement encoded in a script; two different bugs can share a message.
- That the helper is the right place to look. The graph forces the question; it does not answer it.

On the overnight question specifically: this graph suspends within minutes of the second identical failure, so unattended hours buy nothing. If you want a run that survives the night, the thing to change is not the time budget — it's answering `repeat-failure` first, then adding a wall-clock and token cap in the driver, because `max` bounds iterations, not cost.
