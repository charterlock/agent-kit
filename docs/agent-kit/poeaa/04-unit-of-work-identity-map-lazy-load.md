# Identity, unit of work, loading

This file covers chapter 11 (PDF 186-213). Three mechanisms that do not show in a class diagram but whose absence is paid for in production: **who tracks changes, which instance represents which row, and when data arrives in memory**.

## 1. Unit of Work (PDF 187-192)

"Maintains a list of objects affected by a business transaction and coordinates the writing out of changes and the resolution of concurrency problems" (p. 187).

**The problem** (p. 187): writing on every modification produces many small, slow calls; and it imposes an open transaction throughout the interaction, impossible when a business transaction spans several requests. So you must **accumulate** changes and write them together, at the end.

**Two ways to register an object**:

| Registration | Who declares the change | Risk |
|---|---|---|
| **By the caller** | the code that modifies the object | a forgotten object is never written (p. 188) |
| **By the object** | the object itself, in its setters; loaded = clean, modified = dirty | requires the object to know its Unit of Work (p. 188) |

Fowler prefers registration by the object: leaving the caller responsible produces "far more confusion than would be worthwhile" (p. 188).

**What commit must do**: determine the order of writes (inserts may produce keys that updates depend on), group commands, and fail together. The Unit of Work is also the natural place to fix a **constant table order** and reduce deadlocks (p. 191).

**Scope**: one Unit of Work per business transaction, never shared between threads — a thread-bound registry or explicit passing, but "make sure that more than one thread can't get access… there lies the way to madness" (p. 191).

**When** (p. 191): as soon as you modify several objects in a transaction, and especially when the business transaction spans more than one request. Without Unit of Work, you must write each object at the right time — which becomes wrong as soon as an order changes.

## 2. Identity Map (PDF 196-199)

"Ensures that each object gets loaded only once by keeping every loaded object in a map" (p. 196).

**Two problems, one answer**:

1. **Correctness**: two in-memory objects for the same row, modified differently, produce inconsistent writes (p. 196).
2. **Performance**: reloading the same datum costs unnecessary calls (p. 196).

**The key**: the table's primary key, preferably a surrogate key, simple and immutable (p. 197). One map per table in the isomorphic case.

**Explicit or generic** (p. 197): one method per type (`findPerson(1)`) gives typing control and readability; a generic method (`find("Person", 1)`) is reusable but less verifiable. Fowler prefers explicit.

**Scope**: a single business transaction. An Identity Map that survives the session becomes a cache, with its freshness problems — it is no longer the same object.

**When** (p. 198): as soon as you load and modify objects. It is also a read cache, but its primary role is instance uniqueness. A read-only map and a modifiable map can be separated (p. 198).

**The link with Unit of Work**: "A common practice is to place an Identity Map within a Unit of Work" (p. 193). The unit of work tracks objects; identity guarantees there is only one per row. The two complement each other, but remain two responsibilities.

## 3. Lazy Load (PDF 200-213)

"An object that doesn't contain all of the data you need but knows how to get it" (p. 200).

**The problem**: loading an object and all its neighborhood can pull a large part of the graph to use only a fraction of it (p. 200). Lazy loading places a marker and loads only on use.

**Four implementations** (p. 200-210):

| Implementation | Principle | Cost |
|---|---|---|
| **Lazy initialization** | the getter tests `null` and loads | simple, but couples the object to the database (p. 201) |
| **Virtual proxy** | an object that looks like the target and loads on the first method | transparent, but **identity problem**: the proxy is not the object (p. 201) |
| **Value holder** | a generic container with a loader | the field's type betrays the mechanism (p. 204-205) |
| **Ghost** | the object exists with its identity, its fields load on access | the most transparent, the most complex (p. 207-210) |

**The trap**: **ripple loading**. Loading a collection of lazy objects then iterating over them one by one triggers one query per element — the opposite of the goal (p. 202).

**When** (p. 202): only when the loading cost is real. Loading a field from the same row has no point: it arrives with the rest. The choice is between **how much** to load and **how many calls** that costs.

**The identity rule**: a proxy or ghost must remain compatible with the Identity Map. Two proxies for the same real object recreate the problem that the Identity Map solves (p. 201).

## 4. The three together

| Mechanism | Question | Observable bad answer |
|---|---|---|
| **Unit of Work** | who commits, and in what order? | partial writes, forgotten `save()` calls, an order that breaks foreign keys |
| **Identity Map** | two reads, one or two objects? | two instances, modifications overwriting each other |
| **Lazy Load** | when does the data arrive? | N+1 queries, or a detached object that blows up on display |

**What an ORM does for you** — and what it does not:

- many provide a unit of work and a per-session identity; you still have to **know where the session starts and ends**;
- not all provide an Identity Map: without it, two reads return two objects;
- lazy loading is often available, rarely free: the loading strategy (eager, batch, join) remains a design decision.

**What these mechanisms do not do**:

- they do not define the **transactional boundary**: one aggregate per transaction, decided by the application service (`ddd-implementing`);
- they do not replace a **Repository**: the collection abstraction and aggregate orientation stay with `ddd-tactical`;
- they do not settle **offline concurrency**: two sessions, two long transactions, that is `05-offline-concurrency.md`.
