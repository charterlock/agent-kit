# Blocked threads, capacity, and promises

This file covers antipatterns 4.5 to 4.11 (p. 81-109): `Blocked Threads`, `Attacks of Self-Denial`, `Scaling Effects`, `Unbalanced Capacities`, `Slow Responses`, `SLA Inversion`, `Unbounded Result Sets`.

## 4.5 `Blocked Threads`

> The majority of system failures I've dealt with do not involve outright crashes. The process runs and runs but does nothing because every thread available for processing transactions is blocked. (p. 81)

A living process whose threads are all waiting is, for the user, a down system (p. 82).

Four reasons why this escapes testing (p. 81-82):

1. too many error permutations to test them all;
2. unexpected interactions break code that was already safe;
3. probability increases with concurrency;
4. developers never test at 10,000 simultaneous requests.

### Where it blocks

Connection pools, caches, object registries, external calls (p. 81). The book cites the case of an availability cache: a single thread blocked during loading is enough to block all the other callers (p. 85).

### Rules

- use proven primitives rather than rewriting a queue or a pool (p. 83, 87);
- beware of `synchronized` on domain objects: useless as soon as there are several servers, and harmful at scale (p. 83);
- treat third-party libraries as suspect: they often run their own pool without a configurable timeout (p. 86);
- every wait must be finite: "you cannot prove that your code has no deadlocks, but you can make sure that no deadlock lasts forever" (p. 87).

## 4.6 `Attacks of Self-Denial`

The system harms itself, often with marketing's help (p. 88): an offer "reserved for 10,000 people" ends up on deal sites, with a deep link that bypasses the CDN. The site goes down in sixty seconds (p. 88).

Another form: a **single shared resource** — a distributed lock manager, for example. All instances serialize on it; an unfortunate modification to a popular article blocks thousands of threads (p. 89).

| Defense | Cost |
|---|---|
| "shared-nothing" architecture | the most robust, the most structuring (p. 89) |
| decoupling middleware | reduces the impact of demand (p. 89) |
| making the shared resource redundant | synchronization to design (p. 89) |
| fallback mode (optimistic lock if the pessimistic one goes down) | acknowledged degradation (p. 89) |
| reserving part of the infrastructure for the promotion | protects only the targeted part (p. 89) |

## 4.7 `Scaling Effects`

Scaling effects appear when moving from the small QA environment to production: schemes that work 1-to-1 slow down or break at real size (p. 95).

Two named traps:

- **point-to-point communication**: the number of connections grows as the square of the number of participants; beyond a few dozen servers, a one-to-many mode is needed (p. 95);
- **shared resources**: they become a bottleneck, a capacity constraint, and a single point of failure (p. 95).

## 4.8 `Unbalanced Capacities`

A special case of scaling effects: one side of the system scales up in load much more than the other (p. 96-99).

The book's example: 3,000 threads on the site side, 450 on the provisioning side (p. 97). A promotion on free installation multiplies calls to the back end by ten, and the back end cannot be sized for a one-day spike every five years (p. 98).

> The front end always has the ability to overwhelm the back end, because their capacities are not balanced. (p. 98)

Answer: make **both sides** resilient — `Circuit Breaker` on the caller side, `Handshaking` on the server side, `Bulkheads` to reserve capacity for other transaction types (p. 98).

The QA trap: in QA, the ratio is often 1:1; in production, it can be 10:1 (p. 98).

## 4.9 `Slow Responses`

A slow response is worse than no response: it consumes the caller's capacity, which eventually falls in turn (p. 100-101).

Three consequences:

- **cascade**: the upstream slows down and exceeds its own timeouts (p. 101);
- **extra traffic**: users click "reload" (p. 101);
- **contention**: lack of database connections produces slowness, which worsens contention (p. 101).

Remedies: measure your own responsiveness and **fail fast** when you exceed the promised delay, at least the caller's delay (p. 101).

## 4.10 `SLA Inversion`

> An SLA inversion means you are operating on wishful thinking: you've committed to a service level that you can achieve only through luck. (p. 105)

If the system fails as soon as a dependency fails, its availability is mathematically **lower** than that of the dependency (p. 105).

So **every** dependency must be examined: DNS, SMTP, message broker, SAN, network. Then decouple: keep serving even when the dependency falls (p. 105).

## 4.11 `Unbounded Result Sets`

A query without a limit eventually returns too many rows, and takes the process's memory with it (p. 106-109).

The only safe numbers are **zero, one, and "many"** (p. 109). As soon as a query can return more than one row, it can return too many.

Two mistakes:

- testing with tiny data sets: production volumes are needed (p. 109);
- trusting data producers: they will eventually fill the table (p. 109).

## What these seven antipatterns have in common

1. **They do not show up in QA**: they require concurrency, volume, and real failures.
2. **They chain**: a blocked thread produces a chain reaction, which produces a cascade, which produces an SLA inversion.
3. **They are fixed by bounded mechanisms**: a timeout, a size limit, a reserved capacity — never by "more attention".
