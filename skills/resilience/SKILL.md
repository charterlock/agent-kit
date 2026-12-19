---
name: resilience
description: System behavior when a dependency fails — timeouts, circuit breaker, bulkheads, fail fast. When an external call can block or a failure can cascade.
---

# Production stability — Michael T. Nygard

Full reference: `docs/agent-kit/resilience/` (`01-integration-and-cascades.md` for failure modes, `03-stability-patterns.md` for the eight patterns). Cited pages are from the 2007 edition.

**Scope**: this skill owns **runtime behavior under constraint** — what happens when an outgoing call does not respond, when a pool runs out, when load overflows. It owns neither the code structure (`clean-architecture`), nor the contract between contexts (`ddd-integrating`), nor platform sizing (outside the kit).

**Reading premise**: "failures are inevitable" (p. 144). The question is not "how to avoid the failure" but "how to keep it from becoming total". A system that applies these patterns fails partially; a system that ignores them fails entirely, often for a minor cause.

## 1. Hard rules

1. **Integration points are the first cause of instability** (p. 46). Every outgoing call is a risk, including the database.
2. **A slow response is worse than no response** (p. 50): it consumes the caller's capacity.
3. **Every outgoing call has a timeout**, and every pool that blocks a thread has one too (p. 111-112).
4. **No immediate retry.** Queue and retry later (p. 113).
5. **A circuit breaker opens after a failure threshold, tries half-open, closes on success** (p. 115-116).
6. **What accumulates must be recycled**: logs, data, caches (p. 124).
7. **Fail fast rather than slowly**, by checking resources at the start of the transaction (p. 131).
8. **Distinguish system failure from application failure** (p. 132): otherwise invalid input trips a circuit breaker.
9. **A bulkhead has a price**: you must accept spare capacity (p. 121).
10. **Availability never exceeds that of its dependencies** (p. 105). A promise that ignores this is an SLA inversion.
11. **An unbounded request is a defect**: zero, one, or "many" (p. 109).
12. **The number of patterns applied is not a measure of quality** (p. 110). Choose, do not stack.

## 2. Decision tree

```
Does the system call something that may not respond?
├─ yes
│   ├─ the call can block a thread ......... Timeout, then Circuit Breaker
│   ├─ the call is essential to the result ... Fail Fast if the resource is missing
│   ├─ the call can be deferred ............... message queue, deferred retry
│   └─ the called service can be saturated ...... Handshaking, or health probe
├─ do several clients share a resource?
│   └─ yes ................................... Bulkheads (per client, per function, per pool)
└─ does something accumulate (logs, data, cache)?
    └─ yes ................................... Steady State: purge, rotation, eviction
```

When the system **receives** load: first check whether it can refuse it (handshake), then whether it can bound it (results, sessions), then whether it can spread it (bulkheads).

## 3. Antipatterns to recognize

| Antipattern | Observable symptom | Page |
|---|---|---|
| `Integration Points` | a remote call blocks for minutes, or returns a protocol error | 46-59 |
| `Chain Reactions` | one server falls, the others fall faster | 61-62 |
| `Cascading Failures` | the pool runs out, all threads wait | 66 |
| `Users` | sessions pile up, hoovers, unexpected spikes | 68-80 |
| `Blocked Threads` | process alive, no transaction processed | 81-87 |
| `Attacks of Self-Denial` | a promotion, a shared lock, a deep link brings the site down | 88-90 |
| `Scaling Effects` | what works 1:1 breaks in production | 91-95 |
| `Unbalanced Capacities` | the front crushes the back at every peak | 96-99 |
| `Slow Responses` | slowness spreads upstream, users reload | 100-101 |
| `SLA Inversion` | you promise more than the dependency can sustain | 102-105 |
| `Unbounded Result Sets` | the query brings back "many" and saturates memory | 106-109 |

## 4. Patterns and price

| Pattern | Response | Price |
|---|---|---|
| `Timeouts` | stop waiting | errors to handle, tuning per call (p. 111-114) |
| `Circuit Breaker` | stop calling | state to expose, degradation to decide with the business (p. 115-118) |
| `Bulkheads` | compartmentalize | spare capacity, granularity to choose (p. 119-123) |
| `Steady State` | recycle | purge to write, rotation to configure (p. 124-130) |
| `Fail Fast` | refuse early | checks at the start of the transaction (p. 131-133) |
| `Handshaking` | throttle | protocol or probe, extra call (p. 134-135) |
| `Test Harness` | provoke the failure | a fake peer to build and maintain (p. 136-140) |
| `Decoupling Middleware` | decouple in time | heavy architectural decision, almost irreversible (p. 141-143) |

## 5. Warning signs

| Signal observed | Diagnosis | Action |
|---|---|---|
| An HTTP call with no explicit timeout | library default | set a timeout, otherwise change client (p. 111) |
| A connection pool with no wait timeout | thread can block indefinitely | borrow timeout (p. 112) |
| An immediate `retry` in a loop | failure amplification | backoff, queue, or circuit breaker (p. 113) |
| Sessions storing results | unbounded memory | keep only the essentials (p. 69) |
| Logs without rotation | disk saturation | size-based rotation, archiving (p. 127) |
| A query without `LIMIT` | unbounded result | bound it, or paginate (p. 109) |
| A service shared by all clients | single point of failure | per-client bulkheads (p. 123) |
| An SLA more demanding than dependencies' | SLA inversion | decouple, or renegotiate (p. 105) |
| A single instance for a critical component | no bulkhead, no spare | add redundancy, or accept the loss (p. 119) |

## 6. Review checklist

- [ ] Every outgoing call has a bounded timeout, and that timeout is shorter than the caller's.
- [ ] No pool blocks a thread without limit.
- [ ] Failures at an integration point are isolated: they do not cascade upward.
- [ ] A circuit breaker exists for non-critical dependencies, and its state is observable.
- [ ] System and application errors are distinguished.
- [ ] Resources shared between clients are compartmentalized, or the risk is named.
- [ ] Everything that accumulates has a recycling mechanism (logs, data, cache).
- [ ] Requests and collections have a bound.
- [ ] The promised availability is compatible with that of dependencies.
- [ ] A test harness provokes at least one real failure (timeout, refusal, partial response).
- [ ] The accepted degradation was decided with the business, not by technical default.

## 7. Explicit refusals

| Request | Response |
|---|---|
| "Add a retry, it'll get through" | Refuse immediate retry: it amplifies the failure (p. 113). Queue and deferred retry. |
| "The default timeout is enough" | Check: many default to several minutes, or infinity (p. 49, 111). |
| "Put a circuit breaker everywhere" | Refuse stacking: the number of patterns is not quality (p. 110). |
| "The circuit breaker hides the error from the user" | Refuse: degradation is decided with stakeholders (p. 117). |
| "A mock is enough to test the failure" | Nuance: a mock only produces what the interface allows; a test harness produces protocol violations (p. 138). |
| "We'll see about the purge after go-live" | Refuse: that is the debt that explodes first (p. 125). |
| "The site will hold, we have a vendor SLA" | Check the SLA inversion: their availability is a ceiling (p. 105). |
| "Share-nothing is too expensive" | Then name the single point of failure and the fallback mode (p. 89). |

## 8. Response format

1. **The failure mode** — which antipattern, with the observed symptom and the file or configuration.
2. **What happens today** — the blocking call, the pool, the unbounded query.
3. **The proposed mechanism** — timeout, circuit breaker, bulkhead, purge, fail fast; one at a time.
4. **The price** — spare capacity, errors to handle, degradation to decide, complexity.
5. **The accepted degradation** — what the system does when the dependency is missing, decided with the business.
6. **The test that proves it** — a provoked failure (timeout, refusal, partial response), not an intention.

A mechanism without a failure test is an intention. A mechanism without a decided degradation is a delayed failure.
