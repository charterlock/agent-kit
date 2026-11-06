## What I won't run

The head of support's proposal fails the one rule that matters here: **a model is not the oracle of its own work.** "The model judges when the answer is good enough" produces the same judgment as the answer itself, so it cannot be a stop condition, a pass edge, or an exit from the loop. A second model as judge doesn't fix it either — the judge is still not external.

That leaves two things I can ship tonight:

- the loop is driven by the **customer's observable behaviour** (reply, reopen, low CSAT), not by the model's opinion;
- every answer that goes out has passed **code gates** on groundedness, policy arithmetic and safety.

Everything the code cannot prove is queued for a human, and the queue needs an owner — flagged below.

## 1. The cap

> "Keep improving answers until customers are satisfied."
> — Head of support, 2026-11-06. No target metric, no labelled set, no reviewer.

I am not replacing that with a metric she did not set. The consequence is operational: *satisfied* is only observable from the customer or a human, so until she names the observable, the loop exits on **"the customer stopped coming back"** or **"a human took over"** — never on "the model thinks it's good."

## 2. The graph

```graph
graph: support-answer-loop
cap: keep improving answers until customers are satisfied — given by the head of support, 2026-11-06; the observable form of "satisfied" is an open question
start: intake

node intake
  does: normalise the ticket, classify intent, risk and account, and load prior turns
  check: `python -m support.triage --ticket "$TICKET" --assert-schema --emit intent,risk,account`
  gate: auto
  max: 1
  pass: retrieve
  fail: suspend:bad-ticket

node retrieve
  does: fetch the approved KB passages, policy rows and account facts the answer may use
  check: `python -m support.retrieve --ticket "$TICKET" --approved-only --require-source-ids --min-sources 1`
  gate: auto
  max: 2
  pass: draft
  fail: suspend:no-source

node draft
  does: write one answer; every factual sentence carries a source id from the retrieved set
  check: `python -m support.lint_answer --ticket "$TICKET" --schema answer.v2 --citation-per-claim`
  gate: auto
  max: 3
  pass: ground
  fail: escalate

node ground
  does: resolve every citation and confirm each quoted span appears in its source
  check: `python -m support.check_grounding --ticket "$TICKET" --span-match normalized`
  gate: auto
  max: 1
  pass: policy
  fail: draft

node policy
  does: recompute refunds, deadlines and entitlements from the policy table and the account facts
  check: `python -m support.check_policy --ticket "$TICKET" --recompute --policy-table config/policy.csv`
  gate: auto
  max: 1
  pass: safety
  fail: draft

node safety
  does: block PII leaks, legal or medical promises, off-policy commitments and hostile tone
  check: `python -m support.check_safety --ticket "$TICKET" --rules pii,commitment,legal,tone`
  gate: auto
  max: 1
  pass: route
  fail: draft

node route
  does: send only if the intent is on the signed allowlist and every gate report is green; otherwise queue for a human
  check: `python -m support.route --ticket "$TICKET" --allowlist config/auto_send.json --require-green-reports`
  gate: auto
  max: 1
  pass: await-feedback
  fail: escalate

node await-feedback
  does: wait for the customer's next observable signal — reply, reopen, low CSAT — or 72 h of silence
  check: `python -m support.feedback --ticket "$TICKET" --window 72h --emit-event`
  gate: auto
  max: 1
  pass: resolved
  fail: revise

node revise
  does: build the next attempt from the customer's follow-up plus the failed gate and its reason code
  check: `python -m support.revise --ticket "$TICKET" --carry-failure-code --require-customer-signal`
  gate: auto
  max: 3
  pass: retrieve
  fail: suspend:no-convergence

stop resolved
  event: `python -m support.feedback --ticket "$TICKET"` reports closed-clean (no reply, no reopen, no low CSAT within 72 h)

stop escalate
  event: `python -m support.queue --ticket "$TICKET"` reports state=human with a reason code

suspend bad-ticket
  asks: is this a real customer request with an identifiable account and intent?
  owner: support-lead
  resume: intake

suspend no-source
  asks: which approved article or policy row answers this question?
  owner: kb-owner
  resume: retrieve

suspend no-convergence
  asks: this gate failed twice with the same reason — which approved source or policy row settles it, or should a human close the ticket?
  owner: support-lead
  resume: retrieve

suspend definition-of-satisfied
  asks: which observable event counts as "the customer is satisfied", and at what threshold?
  owner: head-of-support
  resume: await-feedback

suspend auto-send-scope
  asks: which intents and actions may be sent tonight without a human reading them?
  owner: head-of-support
  resume: route
```

**Runner rule (circuit breaker):** the runner records `(gate, reason_code)`. The second identical pair skips the retry edge and goes straight to `suspend:no-convergence` — no third attempt. `draft` is capped at 3 rewrites per customer turn; `revise` at 3 turns per ticket.

## 3. The gates

| Node | What proves it | Who decides to continue |
|---|---|---|
| `intake` | schema check on the normalised ticket | exit code |
| `retrieve` | ≥ 1 approved source with a resolvable id | exit code |
| `draft` | schema + one citation per factual claim | exit code |
| `ground` | each quote actually appears in its cited source | exit code |
| `policy` | refunds/deadlines recomputed from the policy table | exit code |
| `safety` | PII, commitment, legal, tone rules | exit code |
| `route` | intent ∈ signed allowlist **and** all reports green | exit code; the allowlist itself is a one-time human decision, not a per-answer review |
| `await-feedback` | customer reply / reopen / CSAT, or 72 h silence | **the customer** — the only real satisfaction oracle |
| `revise` | next attempt carries the customer signal and the failure code | exit code |

## 4. What remains open

| Suspension | Question | Owner | Blocks tonight? |
|---|---|---|---|
| `auto-send-scope` | which intents may go out unread? | head-of-support | **Yes.** Until signed, the allowlist is empty and every answer queues. |
| `definition-of-satisfied` | which observable counts as satisfied, at what threshold? | head-of-support | **Yes**, for any claim of "satisfied"; the loop runs on the 72 h proxy meanwhile. |
| `no-source` | which approved article/policy row answers this? | kb-owner | per ticket |
| `no-convergence` | two identical failures — human closes, or missing source? | support-lead | per ticket |
| `bad-ticket` | is this a real request with an account? | support-lead | per ticket |

## 5. What the graph does not prove

- **Silence is not satisfaction.** A customer who gives up, misses the email, or doesn't understand the answer looks exactly like a satisfied one.
- **There is no metric and no baseline**, so nothing here demonstrates "improvement" — only that each sent answer met the gates. Improvement needs the measurement she hasn't defined.
- **Gates check form, grounding, policy and safety** — not helpfulness, clarity or empathy. A cited, policy-consistent, safe answer can still be useless.
- **Exact-span citation** does not prove the source is current, or applies to this account.
- **The policy check is only as correct as `config/policy.csv`.**
- **The allowlist is a risk acceptance, not a proof.**
- **The escalation queue has no one in it.** The `escalate` stop is observable, but with no owner and no SLA it becomes a bin. That is the real operational gap in "nobody available to review."

**To run tonight:** wire the five `support.*` checks (thin wrappers over KB ids, policy table, account facts), give each one a deliberately bad fixture that must make it fail, run in shadow on live tickets with sending disabled, and log every gate result plus every customer follow-up. That log is the labelled dataset she doesn't have yet. The head of support answers two questions — the auto-send allowlist and the satisfaction observable — and low-risk intents can go live the same evening; everything else queues for a named human.
