# Release It! — production stability (Michael T. Nygard)

**Source**: Michael T. Nygard, *Release It! Design and Deploy Production-Ready Software*, The Pragmatic Bookshelf, 2007 (1st edition). **350-page** PDF, body pagination identical to that of the file (chapter 4 = page 44 in both).

**This digest is a slice.** It covers chapters 4 and 5 — the eleven stability antipatterns and the eight patterns that answer them — that is, pages 44-144. The rest of the book (capacity, overall design, operations) is listed below with the reason for its exclusion.

## The thesis

> Failures are inevitable. (p. 144)

A system that assumes its dependencies will respond is a system that goes down with them. The book does not promise to eliminate failures: it teaches how to contain them. Two forces amplify them (p. 44):

- **highly interactive complexity**: too many moving parts and hidden dependencies for the operator to form an accurate mental model of them;
- **tight coupling**: a crack in one part spreads or multiplies across boundaries.

And two warnings that structure everything else:

- "Count of patterns applied is never a good quality metric" (p. 110) — applying all the patterns is not a goal;
- "things will break" (p. 45) — the goal is to reduce the damage, not to deny the risk.

## File map

| File | Pages | Content |
|---|---|---|
| `01-integration-and-cascades.md` | 44-80 | integration points, chain reactions, cascading failures, users |
| `02-blocked-threads-and-capacity.md` | 81-109 | blocked threads, attack of self-denial, scaling effects, unbalanced capacities, slow responses, SLA inversion, unbounded result sets |
| `03-stability-patterns.md` | 110-144 | timeouts, circuit breaker, bulkheads, steady state, fail fast, handshaking, test harness, decoupling middleware |

## What the book does not provide

- **No numerical availability rule.** It explains how to meet an SLA, not how to negotiate it (p. 229-231).
- **No complete observability recipe.** Chapter 17 (transparency, logging, metrics) is outside the slice; the patterns only refer to it.
- **No load-testing method.** Chapter 7 and chapter 8 (capacity) are outside the slice.
- **No code transposable as is.** The examples are in 2007 Java/J2EE; the mechanisms are not.

## What this slice does not cover, and why

| Chapters | Topic | Reason for exclusion |
|---|---|---|
| 1-3 | Living in production, airline case study | Context and narrative; the rules are in chapters 4-5 |
| 7-10 | Capacity: load tests, constraints, pools, caching | Distinct topic: "how much it holds", not "how it survives" |
| 11-14 | Network, security, availability, administration | Infrastructure decisions, outside the code the kit instruments |
| 16-18 | Operations, transparency, adaptation | Observability and evolution; to be opened if a project needs it |

A project that needs to size a platform or instrument its metrics says so, and the slice expands.

## Relationship to existing skills

| Topic | Owner | What this slice adds |
|---|---|---|
| Dependency direction, database as a detail | `clean-architecture` | nothing: it deals with **runtime behavior**, not code structure |
| Sagas, events, messaging between contexts | `ddd-integrating` | the failure modes of those calls, and how to contain them |
| Code quality, error handling | `clean-code` | nothing: a well-raised error does not protect against a blocked thread |
| **Behavior when a dependency goes down** | this slice | timeouts, circuit breaker, bulkheads, fail fast, steady state |
| **Temporal decoupling** | this slice | why a synchronous call is a failure amplifier (p. 141) |

The corresponding operational skill is `resilience`.
