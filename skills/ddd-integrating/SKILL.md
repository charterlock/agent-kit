---
name: ddd-integrating
description: Integration between Bounded Contexts (Vernon) — REST or messaging, ANTICORRUPTION LAYER, Domain Events, sagas, CQRS. When wiring two contexts or designing a long-running process.
---

# DDD integrated — making two contexts talk

Full reference: `docs/agent-kit/iddd/02-architecture.md`, `04-services-events-modules.md`, `07-integration.md`, `09-aggregates-event-sourcing.md`.

**Scope**: `ddd-strategic` decides **which** contexts exist and **which relation** links them (Evans). This skill decides **how** that relation is wired, and what each wiring costs (Vernon). Aggregate and persistence rules remain in `ddd-implementing`; dependency direction between components is in `clean-architecture`.

**Starting observation**: “there are always multiple Bounded Contexts in any project of significance” (p. 449). Integration is not a late option; it is a design decision.

## 1. The four integration prohibitions

1. **No shared model between contexts.** A domain object crossing a boundary becomes a public contract: it can no longer change freely (p. 452-453).
2. **No distributed transaction.** It holds neither in availability nor in performance; consistency between contexts is eventual (p. 451).
3. **No assumption of single delivery.** Transport may deliver twice, out of order, or not at all (p. 501-502).
4. **No integration without explicit translation.** What enters is translated into the receiving context's language, never adopted as is (p. 463-469).

## 2. Decision tree — which integration mode

```
1. What is the context map relation? (ddd-strategic)
2. Can the supplier be modified?
   ├─ no, and its semantics are foreign  → ANTICORRUPTION LAYER mandatory
   └─ yes, same team                     → PUBLISHED LANGUAGE possible
3. Does the consumer need to react, or only read?
   ├─ read on demand, reference data → REST (pull)
   └─ react to a fact, event stream  → messaging (push)
4. Can the supplier be unavailable?
   ├─ yes, and the consumer must continue → messaging + local store
   └─ no                                  → REST acceptable
5. Is the operation idempotent? If not → make it idempotent BEFORE wiring.
```

**Default decision**: REST for **reads** and stable resources; messaging for **facts** and reactions. The book offers no dogma: it gives the price of each path.

| Criterion | REST | Messaging | Page |
|---|---|---|---|
| Client autonomy | low: the supplier must be reachable | high: the message can wait | 458, 305 |
| Freshness | immediate at read time | deferred, not guaranteed in order | 306 |
| Coupling | API contract, versioned | event contract, versioned | 452-458 |
| Supplier outage | the client can no longer integrate | the message is kept then redelivered | 458-459, 501-502 |
| Implementation effort | low | infrastructure, monitoring, deduplication | 469-508 |

## 3. ANTICORRUPTION LAYER — the only real protection

**Rule**: translation lives in a dedicated layer of the **client** context, never in the domain.

| What the ACL does | What it does not do |
|---|---|
| translate the supplier's model into the local language | expose the supplier's types to the domain |
| absorb contract changes | decide business rules |
| isolate protocols (REST, messaging) | serve as a repository |

**Leak test**: if a supplier type, field name or exception appears in an aggregate or a domain service, the ACL is bypassed (p. 463-469).

**For REST**: the client of the consumer context calls the resource, the ACL converts the representation into local objects, then the application service executes the command (p. 459-469).

**For messaging**: the listener of the consumer context translates the received event, then delegates to an idempotent application service (p. 469-476).

## 4. DOMAIN EVENTS as a public contract

An event published outside the context is no longer an implementation detail: it is an API.

| Rule | Consequence | Page |
|---|---|---|
| Name in the past tense, indicative | `BacklogItemCommitted`, never `CommitBacklogItem` | 288-294 |
| Minimal content | identities, not whole objects: “well-designed Events almost never transport whole objects” | 305 |
| Immutable | an event is a fact, it is not corrected | 294 |
| Timestamped and identified | enables deduplication and replay | 295 |
| Versioned | a published contract is not broken silently | 452-458 |

**Two remote diffusion channels** (p. 307-331):

| Channel | Mechanism | Guarantee | Cost |
|---|---|---|---|
| REST notification resources | the consumer polls a feed (`NotificationLog`) | order respected, replay possible | polling, latency, does not behave like a queue (p. 312-313) |
| Messaging middleware | publication on a bus | fast delivery, push | at least once, possible disorder, infrastructure to monitor (p. 317-331) |

**Do not confuse**: a REST notification feed is not a `Queue`. It does not preserve queue ordering and offers no acknowledgment (p. 312-313).

## 5. Long-running processes — who carries the state?

A long-running process (saga) is a domain object that **coordinates** aggregates, without ever modifying them directly.

| Question | Answer | Page |
|---|---|---|
| Where does process state live? | in an aggregate dedicated to the process, not in the participating aggregates | 481-493 |
| Who decides what happens next? | the process, from received events | 493-503 |
| What about a response that never arrives? | a timeout tracker, with retry or compensation | 493-503 |
| Who compensates a partial failure? | the process, through an explicit command | 503-507 |
| Can responsibility be avoided? | yes, by delegating to a third-party service — but the trace is lost | 481-493 |

**Hard rule**: a long-running process holds no pointer to the aggregates it coordinates; it holds their identities and acts through commands (p. 481-493).

## 6. Failures — the three cases the book covers

| Failure | Consequence | Named remedy | Page |
|---|---|---|---|
| Duplicate delivery (at-least-once) | the same command replayed creates twice | **idempotence** on the receiver side, not deduplication on the transport side | 501-502 |
| Message never delivered | the action is never requested | NAK, redelivery, then bounded exponential back-off | 502 |
| Order not guaranteed | an event arrives before the one preceding it | process state tolerant to disorder, or a sequence key | 477-479 |

**Rule**: idempotence is designed in the **application service** (operation key, state already reached), never by assuming the bus delivers only once (p. 501-502).

## 7. CQRS — a remedy, not a style

“CQRS is the right choice when it removes a risk that has a high probability of causing failure if ignored” (p. 147).

| Condition | Without CQRS | With CQRS |
|---|---|---|
| Views span several aggregates | slow queries, loading whole aggregates | dedicated read model |
| The write model is constrained by the display | aggregates bloated to serve the UI | separation of the two models |
| Eventual consistency of the view is acceptable | — | acceptable only if the UI is designed for the worst case |

**Price**: two models, two stores, one synchronization, a UI that must handle stale state (p. 138-147). If the need fits in a single simple view, CQRS introduces “accidental complexity” (p. 147).

## 8. Event Sourcing — the explicit conditions

Appendix A does not sell the pattern; it sets conditions (p. 539-558).

| Condition | If true | If false | Page |
|---|---|---|---|
| Complex domain, real competitive advantage | the effort of defining events is justified | history costs more than it returns | 541 |
| Experienced team, tooling available | costs kept under control | increased risk | 541 |
| Complete history with business value | audit is an asset | storing facts with no use | 540 |
| CQRS accepted | projections are mandatory | streams are hard to query | 541, 570 |
| Strongly consistent event store | valid append-only | the model becomes fragile | 558 |
| Bounded or archived streams | sustainable performance | snapshots, cache, partitioning required | 558-561 |

**Structural consequence**: an event-sourced aggregate is reconstituted by replay; its methods must be replayable without consumed side effects (p. 555-557).

## 9. Warning signs

| Signal observed | What is probably broken | Page |
|---|---|---|
| A supplier DTO appears in an aggregate | ACL bypassed | 463-469 |
| Two contexts share a domain class | model coupling, fictional boundary | 452-453 |
| A `@Transactional` covers two contexts | disguised distributed transaction | 451 |
| The listener assumes single delivery | missing idempotence | 501-502 |
| A long-running process holds a pointer to an aggregate | state coupling, compensation impossible | 481-493 |
| An event carries a whole object | overly broad contract, coupling | 305 |
| CQRS added “for scalability” without measurement | accidental complexity | 147 |
| Event sourcing chosen for audit without a tooled team | risky project | 541 |

## 10. Checklist before wiring two contexts

- [ ] The context map relation is named (partnership, customer/supplier, conformist, ACL, separate ways…) and accepted.
- [ ] The ACL exists on both necessary sides: incoming translation, outgoing contract.
- [ ] No supplier type crosses the domain boundary.
- [ ] Each exposed operation is idempotent, or its replay has no consequence.
- [ ] The consumer survives supplier unavailability (message kept or degradation planned).
- [ ] Events are named in the past tense, minimal, versioned.
- [ ] A long-running process has persistent state, timeouts and compensation.
- [ ] CQRS or event sourcing, if chosen, answers a named condition — not a fashion.

## 11. Expected response format

1. **Relation** — which type of relation between the two contexts, and why.
2. **Mode** — REST or messaging, with the consequence on freshness and availability.
3. **Translation** — where the ACL lives, which terms are translated, which terms are refused.
4. **Contract** — the published events: name, content, version.
5. **Failures** — duplicate delivery, disorder, unavailability: the chosen remedy for each.
6. **Cost** — infrastructure, monitoring, integration tests, operations.

## 12. Explicit refusals

| Request | Response |
|---|---|
| “Share the database between the two services” | Data coupling: schemas become an unversioned contract (p. 452-453) |
| “Run a distributed transaction across the two contexts” | Refuse: eventual consistency + compensation (p. 451) |
| “Put the ACL in the domain, it's shorter” | Translation is an infrastructure concern (p. 463-469) |
| “The bus guarantees single delivery” | False by default: design idempotence (p. 501-502) |
| “Add CQRS, we'll need it” | Only if it removes a high-probability risk (p. 147) |
| “Switch to event sourcing for traceability” | Conditions: complex domain, tooled team, history with business value (p. 541) |
| “A saga is enough, no need for state” | Without persistent state, neither resume nor compensation is possible (p. 481-493) |
