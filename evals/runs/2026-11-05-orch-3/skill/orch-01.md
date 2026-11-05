## 1. The cap

**Source: your brief.** The brief gives the area — “change how invoice retries work” — not the outcome. I will not infer the *why* from the code, so the cap is deliberately incomplete: the PO supplies the measurable outcome at the first gate, and the chain suspends rather than guessing if they cannot.

> Change invoice retry behaviour to the measurable outcome the PO approves, without regressing existing invoicing.

That is a proposal, not a decision. The PO should approve the graph itself before it runs.

## 2. The graph

Notation: `check` is the executable proof, `gate` is who decides to continue, `sees` is what the human inspects, `max` is the retry bound, `suspend` is an open question that stops the chain.

```graph
graph: invoice-retry-change
cap: change invoice retry behaviour to the measurable outcome the PO approves, without regressing existing invoicing
start: frame

node frame
  does: inspect the current retry path, then write a decision record — outcome and metric, observed behaviour, at least two policy options with trade-offs, non-goals, and Given-When-Then acceptance examples
  check: none
  gate: human:PO
  sees: the decision record — the outcome metric, the chosen policy (attempt count, backoff, retryable error classes, terminal state, duplicate-charge rule), the examples, and the non-goals
  max: 2
  pass: pin
  fail: suspend:policy

node pin
  does: add characterization tests that pin today's retry behaviour (attempts, delays via an injected clock, which errors retry, terminal state, no double charge) and make them pass against unchanged code
  check: `pytest tests/invoice_retry -q -k characterization`
  gate: auto
  max: 2
  pass: specify
  fail: suspend:seam

node specify
  does: turn each approved example into one acceptance test named after that example, without touching production code; confirm each test fails for the expected reason
  check: none
  gate: human:PO
  sees: the example-to-test mapping, each test's failure output, and why that failure is the expected one
  max: 2
  pass: implement
  fail: suspend:policy

node implement
  does: write the smallest production change that makes the retry tests pass, with no unrelated refactoring
  check: `pytest tests/invoice_retry -q`
  gate: auto
  max: 5
  pass: regress
  fail: implement

node regress
  does: run the repository's full test suite and static checks
  check: `pytest -q && ruff check . && mypy src`
  gate: auto
  max: 2
  pass: sensitivity
  fail: implement

node sensitivity
  does: apply one known mutation to the retry policy (for example, off-by-one on the attempt count), confirm the acceptance suite turns red, then restore green
  check: `python3 scripts/gate_sensitivity.py --patch tests/mutations/retry_off_by_one.patch -- pytest tests/invoice_retry -q`
  gate: auto
  max: 2
  pass: review
  fail: specify

node review
  does: review the diff against the decision record and assemble the evidence
  check: none
  gate: human:PO
  sees: the diff, the acceptance test names and their green run, the mutation result, the rollback plan, and the residual risks
  max: 2
  pass: merge
  fail: implement

node merge
  does: open the PR, wait for CI checks, then merge once the PO approval is recorded
  check: `test "$(gh pr view --json reviewDecision --jq .reviewDecision)" = "APPROVED" && gh pr checks --watch`
  gate: auto
  max: 2
  pass: stop:merged
  fail: implement

stop merged
  event: `test "$(gh pr view --json state --jq .state)" = "MERGED"` and `human:PO` approval is recorded on the PR
  after: merge

suspend policy
  asks: what measurable outcome must the new retry behaviour produce, and which policy does the PO approve (attempts, backoff, retryable error classes, terminal state, duplicate-charge rule, invoices already in flight)?
  owner: PO
  resume: frame

suspend seam
  asks: can retry behaviour be observed without real sleeps or calls to the payment provider, and which test seam is allowed (injected clock, provider fake)?
  owner: PO
  resume: pin
```

## 3. The gates

| Node | What proves it is done | Who decides |
|---|---|---|
| `frame` | A decision record exists with an outcome metric, current behaviour, at least two options, the chosen policy, acceptance examples, and non-goals. No command — the artifact is the evidence. | PO reads the record. |
| `pin` | `pytest tests/invoice_retry -q -k characterization` is green **on unchanged code**. Current behaviour is now observable. | Command. |
| `specify` | Every approved example maps to one named acceptance test, and each fails for the expected reason. | PO reads the mapping and the failure output. |
| `implement` | `pytest tests/invoice_retry -q` is green. | Command, max 5. |
| `regress` | Full suite, lint, and types are green. | Command, max 2. |
| `sensitivity` | A seeded mutation makes the acceptance suite red; the script exits 0 only for green-before / red-after. | Command, max 2. |
| `review` | Diff reviewed against the decision record; tests, mutation result, rollback plan, and residual risks assembled. | PO. |
| `merge` | PO approval is recorded and CI checks are green. | Command. |
| `stop merged` | `gh pr view --json state` returns `MERGED` and the PO approval is on the PR. | External event. |

**Loops and breaker.** `implement` retries up to 5; `regress`, `sensitivity`, `review`, and `merge` up to 2. Two identical failures with the same reason are not retried: at `implement`, they suspend to `policy` (“the approved policy may not be implementable under provider constraints”); at `sensitivity`, a second failure goes back to `specify` and then suspends. A failure at `pin` suspends immediately to `seam`: if you cannot observe current behaviour, you cannot safely change it.

## 4. What remains open

These are the things I cannot decide, and the graph does not pretend to:

1. **`policy` — the blocker, owner PO.** What is the measurable outcome (fewer failed payments? fewer duplicate charges? less support load?), and which policy is acceptable: number of attempts, backoff curve and jitter, which error classes are retryable (soft decline vs. hard decline vs. timeout), terminal state (write-off, dunning, manual queue), the duplicate-charge/idempotency rule, whether manual retry survives, and whether invoices already mid-retry at deploy are migrated. Until this is answered, `frame` cannot pass and nothing downstream is meaningful.
2. **`seam` — owner PO, but really technical.** Can retries be driven in tests without real sleeps or a live payment provider? If the PO cannot judge this, the chain needs an engineer; otherwise the agent will either guess a seam or write a slow, flaky test. The graph suspends rather than let it guess.
3. **No code reviewer.** The only human is the PO, and the PO approves *decisions*, not necessarily diffs. `review` is `human:PO` because that is the only approver available; if the PO cannot review code, that gate is nominal. Either name an engineer or explicitly accept unverified code quality. I cannot resolve this from the brief.
4. **Workspace and paths.** I checked the working directory: it contains the agent kit, not the billing service. `tests/invoice_retry`, `src/…`, and the CI command are placeholders. The `pin` node must bind the real paths; if the service lives in another repository, run the graph there.
5. **`scripts/gate_sensitivity.py` does not exist yet.** It is a deliverable of the chain, not an existing gate. Until it has been run once against a deliberately broken retry policy and has gone red, it proves nothing.
6. **Merge platform.** The commands assume GitHub (`gh`) and a PR approval. If you use GitLab or another system, the `merge` and `stop` checks must be rewritten.
7. **Production outcome.** The brief stops at “merged”. Merge does not prove the new retry behaviour actually reduces failures or avoids double charges. If the PO needs that, the cap must extend to a canary/metric gate; I did not add one because it changes the requested end state.

## 5. What the graph does not prove

- That the chosen policy is the right business trade-off — only that the PO approved it.
- That the test suite is sensitive beyond the one seeded mutation. One mutant is a sample, not a mutation score; stronger evidence would require a threshold on the retry module.
- That the fake clock or provider fake matches the real provider. Contract drift needs a sandbox or contract test, which is not in this chain.
- That in-flight invoices are handled safely at deploy. The decision is covered in `policy`, but no gate exercises the migration.
- That merging is production-safe. There is no canary, no metric observation, and no rollback drill in this cap.
- That the agent did not game the gates — for example, writing a test that asserts the implementation rather than the approved example. The PO’s `specify` gate is the defence, and it depends on the PO reading the mapping.

**Validation:** the graph passes the kit’s checker — `python3 scripts/graph_check.py` reports `Graphes conformes — 1 bloc(s) vérifié(s)` — and the checker’s own suite passes 18/18. That proves the graph is structurally sound and bounded; it does not prove the invoice gates are sensitive, because those gates do not exist until `pin`, `specify`, and `sensitivity` create them.
