# Offline concurrency

This file covers chapters 5 and 16 (PDF 78-93 and 399-432). The subject: **two users work on the same data during a transaction that lasts several requests**. The database cannot isolate them alone; you must decide how to detect or prevent the conflict.

## 1. Why the system transaction is not enough (p. 78, 86-90)

- A **system transaction** is short: it fits in one request.
- A **business transaction** can span several requests: log in, consult, modify several screens, validate. It is a **session** (p. 80).
- A transactional system is not designed for long transactions (p. 86): keeping a transaction open for twenty minutes limits concurrency and exposes you to blocking.

**The order of remedies** (p. 90):

1. make the business transaction fit in a system transaction — the best option when possible;
2. accept a long transaction if concurrency is low — simple, but not scalable;
3. otherwise, handle concurrency **offline**: detect (optimistic) or prevent (pessimistic).

Fowler warns: these patterns are "a starting point, not a destination" (p. 90). Concurrency remains a domain problem as much as a technical one.

## 2. The two failures to know (p. 79)

| Failure | Definition | Example |
|---|---|---|
| **Lost update** | two sessions read, two write, the second overwrites the first | Martin and David modify the same file; the last one overwrites the other |
| **Inconsistent read** | two correct reads taken at different times, inconsistent together | read a total, then a subtotal modified in the meantime |

These failures are the reason offline locks exist.

## 3. Optimistic or pessimistic (p. 82)

| | Optimistic | Pessimistic |
|---|---|---|
| Principle | **detect** the conflict at commit | **prevent** the conflict by reserving |
| When | the conflict is rare | the conflict is frequent, or its cost is high |
| Cost | work lost if conflict | reduced concurrency, lock management |
| Analogy | source control | exclusive lock |

An optimistic lock is not a lock in the strict sense: it is a **validation** at commit time. The terminology is convenient and widespread (p. 82).

## 4. Optimistic Offline Lock (PDF 400-408)

"Prevents conflicts between concurrent business transactions by detecting a conflict and rolling back the transaction" (p. 400).

**Mechanism**: each record has a **version number**. The session keeps it with the loaded object; at commit, the update checks that the version has not changed. Otherwise, rollback and conflict (p. 401).

**Two uses, not one**:

- detect a **lost update** on modified objects — the obvious case;
- detect an **inconsistent read** on objects read but not modified, when the decision depends on them (p. 402). The tax calculation example is decisive: the session does not modify the customer's address, but the rate depends on that address. Without a version on the address, the conflict goes unnoticed.

**The limit**: an optimistic lock does not say **what a conflict is**. Two sessions that add an item to a collection may not technically contradict each other, but may violate a business rule. "Concurrency management is as much a domain issue as it is a technical one" (p. 403).

**When** (p. 403): conflict unlikely. If conflicts are frequent, the user discovers the failure after entering everything — they end up no longer trusting the system.

## 5. Pessimistic Offline Lock (PDF 409-418)

"Prevents conflicts between concurrent business transactions by allowing only one business transaction at a time to access data" (p. 409).

**Three steps** (p. 410): choose the lock type, build a **lock manager**, define acquisition and release procedures.

| Type | What it protects | Cost |
|---|---|---|
| **Exclusive write lock** | prevents two simultaneous writes | sufficient for most systems |
| **Exclusive read lock** | guarantees freshness from loading | strongly reduces concurrency |

**Implementation rules**:

- an unavailable lock must **raise immediately**, not wait: a business transaction can last twenty minutes (p. 412);
- lock management is serialized: it is a contention point, hence the interest of a **coarse-grained** lock (p. 412);
- the pessimistic lock is often a **complement** to the optimistic one, not a replacement (p. 412).

**When** (p. 412): frequent conflict, or conflict cost too high regardless of its probability. Locking every entity creates considerable contention: the pessimistic lock is limited to data that justifies it.

## 6. Coarse-Grained Lock (PDF 419-425)

"Locks a set of related objects with a single lock" (p. 419).

- Locking each object in a group requires loading them all and multiplies lock entries.
- A **root lock** locks the root of an aggregate; by definition, all members are covered (p. 421).
- The pattern meets Evans's AGGREGATE: "locking an aggregate yields an alternative" to the shared lock (p. 420).

**Consequence**: if the model has aggregates, the offline lock has a natural boundary. A per-entity lock contradicts the aggregate boundary — and creates the problems that `ddd-implementing` describes.

**When** (p. 421): business requirement to lock a set (a customer and their addresses, a lease and its assets), or an aggregate to protect as a whole.

## 7. Implicit Lock (PDF 429-432)

"Allows framework or layer supertype code to acquire offline locks" (p. 429).

**The problem**: forgetting **one** lock acquisition makes the scheme useless; and these errors are hard to detect by tests (p. 429). The solution: do not leave the developer responsible for mandatory tasks — have them acquired by the framework, a layer supertype or code generation.

**When**: everywhere there is a framework or a common layer (p. 430). It is an **application** pattern, not an object design pattern: it guarantees that no path bypasses the lock.

## 8. The decision table

| Situation | Answer |
|---|---|
| The business transaction fits in one request | system transaction, nothing more |
| Low concurrency, long transaction acceptable | long transaction, accepting non-scalability |
| Rare conflict, multi-request transaction | **Optimistic Offline Lock** (version) |
| Frequent or costly conflict | **Pessimistic Offline Lock** (immediate lock) |
| Several objects form a whole | **Coarse-Grained Lock** (aggregate root) |
| The locking scheme must be infallible | **Implicit Lock** (framework) |

## 9. What this file does not give

- **No session management**: chapters 6 and 17 (Client, Server, Database Session State) are outside the slice.
- **No distribution**: chapters 7 and 15 are outside the slice; distributed concurrency is another subject.
- **No testing recipe**: Fowler acknowledges that concurrency is hard to test (p. 78); the aggregate boundary test is handled by `ddd-implementing`.
- **No library choice**: the mechanism is conceptual; the lock manager, the version and the framework are implementations.
