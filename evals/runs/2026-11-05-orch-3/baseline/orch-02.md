## The short answer

Don't let it run overnight. Eleven identical failures is not a model that needs more time — it's a harness that cannot tell "try again" from "change hypothesis." Overnight buys roughly a hundred more copies of the same edit and an unreviewable diff.

The change is not in the prompt. A model that could notice its own loop would have noticed after two attempts, not eleven. Put the breaker in the code that wraps the agent.

## What is actually broken

1. **No identical-failure breaker.** The loop retries on "red," not on "new information."
2. **No meaningful bound.** If `max` is 20 or absent, the bound never fires before the damage.
3. **The node is too big.** "Rewrite the helper and run pytest" is two jobs — diagnose and fix — with one gate that only says red.
4. **Red is uninformative.** `AssertionError` does not tell the next attempt whether the code is wrong, whether the helper is even on the causal path, or whether the test encodes a wrong expectation. So the next attempt repeats the same hypothesis with a different diff.
5. **Nobody owns the open question.** After eleven tries, the real question is "is this assertion the intended behaviour?" That is a human decision, and it has been silently answered by the agent eleven times.

## What I change

**Kill the run now, keep the branch.** Don't relaunch; you already have the evidence.

**1. Breaker on failure signature, in the wrapper.** Normalize the failure to `(nodeid, exception type, assertion line, first differing expected/actual)`, hash it, and open the circuit on the second occurrence — regardless of how different the diff is. Run the test twice in the same environment first, so a flaky test doesn't trip it.

```python
sig = sha256(f"{nodeid}|{exc_type}|{normalized_msg}".encode()).hexdigest()[:12]
if sig == last_sig:
    write_diagnosis(...)        # what changed, what did not
    raise CircuitOpen(sig)      # exit 2, do not retry
```

**2. Diff fingerprint as a second breaker.** If attempt N+1 touches the same file and hunk as attempt N, it is not a new attempt. `git diff | sha256` is enough to detect it. Same helper twice ⇒ stop, even if the failure text drifted.

**3. Split the node: reproduce → localize → fix → triage.** The missing node is **localize**: prove that the value in the assertion actually comes from the helper being edited (a probe that logs the call and the value). Eleven rewrites of one helper with an unchanged assertion is exactly what a change that never reaches the assertion looks like. In RIPR terms: the fault is never reached or never infects the assertion, so no edit to that helper can turn the gate green.

**4. Make the gate emit a fact, not just a colour.** Each red must produce `expected`, `actual`, and "was the helper called with these arguments?" A test that only prints a traceback gives the next attempt no gradient to descend.

**5. Suspend on the third attempt, with a named owner.** The question is not "how do we fix it?" — it is "is the expected value the intended behaviour, or does the test encode a wrong hypothesis?" Only a human can answer that. Resume from `localize` once answered.

**6. If you still want an overnight run**, make it a *diagnosis* budget, not a *fix* budget: worktree, no commits, one journal line per attempt keyed by signature, hard wall-clock cap, exit non-zero at the first circuit trip. The morning artifact is a diagnosis and one question — not eleven rewrites.

## Le cap

Make the failing test pass, or prove that the test is the wrong oracle — without looping. (Supplied by the team; the agent must not redefine "done" as "green.")

## Le graphe

```graph
graph: unblock-failing-assertion
cap: make the failing test pass, or prove the test is the wrong oracle — without looping
start: reproduce

node reproduce
  does: run the single failing test and record its signature (nodeid, exception, line, expected vs actual)
  check: `pytest tests/billing/test_invoice.py -q`
  gate: auto
  max: 2
  pass: localize
  fail: suspend:no-repro

node localize
  does: prove the asserted value actually comes from the helper being edited, with a probe that logs the call and the value
  check: `pytest tests/billing/test_invoice.py -q -s -k causal_path`
  gate: auto
  max: 3
  pass: fix
  fail: suspend:no-causal-path

node fix
  does: change the smallest thing that moves the observed value, not rewrite the helper
  check: `pytest tests/billing/test_invoice.py -q`
  gate: auto
  max: 3
  pass: review
  fail: triage

node triage
  does: compare the new failure signature with the recorded one
  check: `python scripts/failure_signature.py --against .harness/baseline.json`
  gate: auto
  max: 3
  pass: fix
  fail: suspend:same-failure

node review
  does: review the diff, the removed probe, and the test
  check: none
  gate: human:dev
  sees: the diff, the before/after signature, and the reason for the change
  pass: stop:merged
  fail: fix

stop merged
  event: `pytest tests/billing` passes and human:dev approved
  after: review

suspend no-repro
  asks: does the test fail alone, in a clean environment, for the stated reason ?
  owner: dev
  resume: reproduce

suspend no-causal-path
  asks: is the asserted value produced by the helper the agent is editing ?
  owner: dev
  resume: localize

suspend same-failure
  asks: is the expected value the intended behaviour, or does the test encode a wrong hypothesis ?
  owner: dev
  resume: localize
```

## Les portes

| Node | Verification | Decides |
|---|---|---|
| reproduce | `pytest` on the single test; records signature | code |
| localize | probe shows the helper is called and produces the asserted value | code |
| fix | `pytest` on the single test | code |
| triage | signature comparison against baseline | code |
| review | diff + before/after signature | `human:dev` |
| stop | full billing suite green + approval | event |

## Ce qui reste ouvert

- **same-failure** → is the expected value intended, or is the test wrong? Owner: `dev`. Nothing resumes until answered.
- **no-causal-path** → is the helper the agent edits even the producer of that value? Owner: `dev`.
- **no-repro** → does it fail in a clean environment, for the stated reason? Owner: `dev`.

## Ce que le graphe ne prouve pas

- That the assertion encodes the intended behaviour — that is the suspended human question.
- That the test is deterministic; the breaker assumes a stable signature, and a flaky test will look like progress.
- That fixing this test does not break the rest — only the `stop` event runs the wider suite.
- That the localize probe is correct; it is code, so it must be reviewed like code.
