I can write the graph that can start this afternoon. I can't honestly write the one that makes checkout faster yet — that graph needs a cap, and the cap is the part that's missing.

## The cap

“Make checkout faster” is a direction supplied by the team, not a cap. It doesn't say:

- which latency: server p95, client p95, time-to-interactive, or time-to-order;
- for which segment: mobile, new customers, a region, a payment method;
- what improvement is worth the cost;
- which trade-off is acceptable.

The person who can answer that — the checkout owner — is on leave. I won't derive the target from the code, a competitor, or an industry benchmark. That would be inventing the goal.

There is an important distinction here:

- **A baseline is an observation.** It can be produced without guessing the target.
- **A target is a decision.** It belongs to the human who owns the trade-off.

So the graph below is a **preflight**, not the optimization loop. It establishes a trustworthy baseline and forces the target decision. It changes no checkout behavior.

## The graph

```graph
graph: checkout-faster-preflight
cap: produce the evidence and the decision needed to define "faster" — no checkout behavior change. Provenance: the team's request to start today; the business cap ("make checkout faster") is still undefined and belongs to human:checkout-owner.
start: bench

node bench
  does: stand up or reuse a checkout benchmark that can detect a known injected delay, and document how it is run
  check: `scripts/checkout-bench --self-test`
  gate: auto
  pass: baseline
  fail: suspend:no-bench

node baseline
  does: measure current checkout on a representative environment and write p50/p95/p99 per journey, device and region to baseline.json
  check: `scripts/checkout-bench --record baseline.json --min-samples 1000`
  gate: auto
  pass: frame
  fail: suspend:no-baseline

node frame
  does: write a one-page decision note with the baseline, segments, candidate thresholds and their cost/risk, and whether latency is the real constraint — without selecting a target
  check: none
  gate: human:checkout-owner
  sees: baseline.json, the decision note, and the question "which gain, for which segment, at what acceptable cost?"
  pass: stop:cap-decided
  fail: suspend:cap

stop cap-decided
  event: human:checkout-owner (or a named delegate with the same authority) signs a written decision: a target (metric + segment + threshold + accepted trade-off) or "do not change checkout"

suspend no-bench
  asks: can we measure checkout with a harness that detects a known delay, and who owns that harness?
  owner: checkout-owner or the engineer who owns the checkout test environment
  resume: bench

suspend no-baseline
  asks: is there a representative environment and enough traffic or samples to measure checkout, and who can provide access?
  owner: checkout-owner or the SRE lead
  resume: baseline

suspend cap
  asks: what does "faster" mean here — which metric, which segment, what threshold, and what trade-off is acceptable — and who decides while the checkout owner is away?
  owner: checkout-owner, or a named delegate appointed by the team
  resume: frame
```

There is deliberately no retry loop and no `max`. A loop without a target has nothing to converge to; the safest bound here is not to start one.

## The gates

| Node | What proves it | Who decides |
|---|---|---|
| `bench` | `scripts/checkout-bench --self-test` must detect an injected delay. If the harness can't see a known delay, the gate fails. | code, `auto` |
| `baseline` | `--record` must write `baseline.json` with enough samples per segment; insufficient samples or excessive variance must exit non-zero. | code, `auto` |
| `frame` | No command. The owner reads the baseline and the decision note. | `human:checkout-owner`, or a named delegate |
| `stop cap-decided` | A signed written decision: target or no-go. | human |

The command names are contracts, not claims that the scripts already exist. If the harness doesn't exist, `bench` fails and suspends — which is correct. If you already have trustworthy RUM/APM, replace the synthetic bench with the validated query; the gate is still “can this measurement reveal a real change?”

If you build the harness, write the self-test first and watch it fail before building the harness. A harness that has never failed proves nothing.

## What remains open

| Suspension | Question | Decider | Resume |
|---|---|---|---|
| `cap` | What does “faster” mean: metric, segment, threshold, accepted trade-off? | checkout owner, or a named delegate | `frame` |
| `no-bench` | Can we measure checkout with a harness that detects a known delay, and who owns it? | checkout owner or test-environment owner | `bench` |
| `no-baseline` | Is there a representative environment and enough samples, and who provides access? | checkout owner or SRE lead | `baseline` |

The largest open item is not technical: **who can say “this is the target and this is the trade-off we accept” while the owner is away?** “The team” is not a decider. A named person is. If no one is named, the graph stops at `frame`, and that is the correct outcome.

The optimization graph is not included. Once `cap-decided` produces a target, the next graph is roughly: profile → choose one hotspot → write a failing latency test → smallest fix → verify against the target → human review. That graph needs the target, a failing test before the fix, a `max`, and a circuit breaker for two identical failures. I can write it once the target exists.

## What the graph does not prove

- It does **not** prove checkout is slow. The baseline may show the p95 is fine, or that the real problem is payment failures, a specific device, or a third-party call.
- It does **not** prove the benchmark is representative of production. The self-test proves it can detect a known delay, not that the traffic mix, devices, regions, and data are representative.
- It does **not** prove any change will help. It changes no code.
- It does **not** prove the target is the right business trade-off. Only the owner or a delegate can decide that.
- It does **not** resolve the owner's absence. It names the question and the decider; a named delegate still has to be appointed.

Start `bench` and `baseline` today. Put `frame` on the calendar with the owner or a named delegate. Do not start a fix loop this afternoon. If someone proposes “p95 under 200 ms” today, the honest question is: who owns that number, and what are they willing to trade for it?
