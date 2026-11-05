The goal as stated is a *what*, not a *why*. So the chain cannot start with code — it starts with a gate where the PO turns "change retries" into a decidable outcome. Below is the chain, its proofs, and the decisions I deliberately left open.

## 1. What the harness has

| Resource | Role in the graph |
|---|---|
| Agent | fills every `gate: auto` node, drafts every `human:PO` node, never validates its own output |
| Test suite | the only executable proof: characterization, acceptance, full suite, CI |
| PO | the only `human:` gate and the owner of every suspension |

That third line has a consequence worth naming early: **the same PO approves both the spec and the diff.** There is no second reviewer, so the merge gate is the PO's judgement, not an independent technical check.

## 2. The cap (provisional, not mine)

Provenance: the requester's sentence, *"we need to change how invoice retries work."* That is an intent to act, not a success condition. The why, the old behaviour that must disappear, and what "acceptable failure" means after retries run out are **not inferable from the code**. They belong to the PO at the `frame` node. Until that gate is signed, everything downstream is a well-formed guess.

## 3. The graph

Validated with this repo's `scripts/graph_check.py` (form only — see §7).

```graph
graph: invoice-retry-change
cap: "change how invoice retries work" — the why and the acceptable failure behavior are supplied by the PO at `frame`, not inferred from the code
start: frame

node frame
  does: the PO states the cap, the unacceptable current behavior, the acceptable failure after exhaustion, and the acceptance examples
  check: none
  gate: human:PO
  sees: one sentence of why, the old behavior that must disappear, what must happen when retries run out, and Given-When-Then examples
  pass: characterize
  fail: suspend:cap-missing

node characterize
  does: write characterization tests that pin today's retry behavior without changing it
  check: `pytest tests/billing/invoices -k retry_characterization`
  gate: auto
  max: 3
  pass: specify
  fail: characterize

node specify
  does: write acceptance tests for the new behavior and watch them fail for the intended reason
  check: `scripts/red-gate.py tests/billing/invoices -k retry_acceptance --reason retry-policy`
  gate: human:PO
  sees: the Given-When-Then scenarios, the red output, and each scenario's difference from the pinned behavior
  pass: implement
  fail: suspend:policy-gap

node implement
  does: make the smallest change that turns the acceptance tests green without breaking characterization or the wider suite
  check: `pytest tests/billing/invoices -k retry` and `pytest tests/billing`
  gate: auto
  max: 5
  pass: review
  fail: triage

node triage
  does: compare the current failure with the previous one — same test, same message
  check: `scripts/same-failure.py .agent/last-failure`
  gate: auto
  pass: suspend:repeated-failure
  fail: implement

node review
  does: read the diff, the tests and the cap trace
  check: none
  gate: human:PO
  sees: the full diff, added/changed tests, full-suite output, and the list of retry behaviors left uncovered
  pass: merge
  fail: implement

node merge
  does: open the PR, wait for CI, merge
  check: `gh pr checks --watch` and `gh pr view --json state -q .state`
  gate: auto
  pass: stop:merged
  fail: implement

stop merged
  event: `gh pr view --json state,mergedAt -q '.state=="MERGED"'` and human:PO approved the diff
  after: merge

suspend cap-missing
  asks: why are we changing invoice retries, and what is an acceptable outcome when retries are exhausted?
  owner: PO
  resume: frame

suspend policy-gap
  asks: which retry decisions are still open — attempts, backoff, retryable errors, exhaustion behavior, idempotency?
  owner: PO
  resume: specify

suspend repeated-failure
  asks: the same test has failed twice for the same reason — is the acceptance example wrong, or is the change larger than one slice?
  owner: PO
  resume: specify
```

Why the shape is what it is: `characterize` before `specify` prevents "new behaviour" from silently becoming "whatever the code now does". `specify` is red before green, and the PO approves the *example*, not the implementation. `implement` is the only open retry loop, and it is bounded (`max: 5`). `triage` is the circuit breaker: two identical failures do not retry, they suspend. `merge` cannot pass without CI, and the stop event is the PR state, not the agent's opinion.

## 4. What proves each step is done

| Node | Executable proof | Who decides | Fails when |
|---|---|---|---|
| `frame` | none — the PO's written cap + Given-When-Then examples | `human:PO` | the why, the old behaviour, or the exhaustion outcome is missing |
| `characterize` | `pytest ... -k retry_characterization` green on **unchanged** code | `auto` | tests don't match today's behaviour |
| `specify` | red-gate: acceptance tests fail for the stated reason **and** PO approves the scenarios | `human:PO` + command | tests are green, or red for the wrong reason |
| `implement` | `pytest ... -k retry` and `pytest tests/billing` green | `auto` | acceptance or wider suite red |
| `triage` | `scripts/same-failure.py` exits 0 = same test, same message | `auto` | a genuinely new failure (returns to `implement`) |
| `review` | none — PO reads the diff, tests, full-suite output, uncovered cases | `human:PO` | diff or tests do not match the approved examples |
| `merge` | `gh pr checks --watch` green, then `state == MERGED` | `auto` | CI red, PR not merged |

Two of those commands do not exist yet: `scripts/red-gate.py` and `scripts/same-failure.py`. Until they are written **and have each been seen to fail** (run red-gate against a green test, run same-failure against a different message), they are assertions wearing a gate's clothes. Likewise, the characterization gate is only trustworthy after a deliberate mutation — flip `MAX_RETRIES` or the backoff constant and confirm at least one characterization test goes red. That mutation check is the cheapest way to know the suite is sensitive rather than merely green.

## 5. What I cannot decide — and therefore suspend

These are not implementation details. Each one changes the acceptance examples, so the agent must not pick them:

- **The cap itself.** Why this change, for whom, and what must stop happening. (`suspend:cap-missing`)
- **Retry policy semantics:** max attempts, backoff curve and jitter, which errors are retryable vs terminal (declined card vs timeout vs 4xx), per-invoice vs per-batch, total retry window, behaviour across month boundaries.
- **Exhaustion behaviour:** mark failed, dunning email, human queue, credit note — and who is notified.
- **Idempotency and double-charge protection:** whether retries can hit the payment provider twice, and what key proves they cannot. This is a money-correctness question, not a test question.
- **In-flight retries at deploy:** what happens to retries already scheduled under the old policy. This needs production data and a migration decision.
- **The merge/release boundary:** whether "merged" is "shipped". I stopped at merged because that is what you asked for; if there is a release gate, the stop event moved and I cannot see it from here.
- **Review independence:** with one PO, the same person approves the spec and the diff. I cannot invent a second approver. If technical review matters, that is a staffing decision, not a graph decision.

Two structural assumptions I made and you should overrule if wrong: the commands are illustrative — **this workspace is the agent-kit repo, not the invoice service**, so `tests/billing/invoices` does not exist here and must be bound to the real suite. And `max: 5` / `max: 3` are defaults, not findings.

## 6. What the graph does not prove

- That the new policy is the *right* policy — only that it matches the examples the PO approved.
- That production behaves like the suite. There is no post-merge verification; `merged` is a code state, not an observed retry behaviour.
- That concurrent workers, at-least-once delivery, and provider latency are safe. Acceptance tests rarely reproduce distributed timing; a green suite does not prove "no double charge".
- That other callers of the retry path are unaffected. Characterization pins only what its tests exercise.
- That the change is worth doing. There is no outcome metric anywhere in the chain — this is the build-trap risk, and it sits above the graph, with the PO.

This graph is a proposal, not a decision. Its first execution is the PO signing `frame`; the graph itself should be approved there too.
