---
name: ddd-tactical
description: Tactical patterns (Evans) — ENTITY, VALUE OBJECT, SERVICE, AGGREGATE, FACTORY, REPOSITORY. When deciding what an object is or which invariants an aggregate carries.
---

# Tactical DDD — the building blocks

Full reference: `docs/agent-kit/ddd/02-building-blocks.md` and `docs/agent-kit/ddd/03-deep-modeling.md` (§ SPECIFICATION).

**Scope**: this skill owns the **definitions and invariants** of Evans's patterns. Cutting in real code and identity are in `ddd-implementing`; persistence mechanisms (Data Mapper, Unit of Work, Identity Map, Lazy Load) and offline concurrency are in `enterprise-persistence`. Detailed SPECIFICATION is in `ddd-deep-modeling` (here, only the pointer). Relations between contexts are in `ddd-strategic`. Layers are described at the DDD level; dependency direction is in `clean-architecture`.

**Reading rule**: these patterns solve **mechanical and costly** problems. A badly cut aggregate produces silent inconsistencies; a mutated VALUE OBJECT produces unreproducible bugs. These are the two most expensive mistakes in the book.

## 1. Choosing the nature of an object

| Question | Answer | Trap |
|---|---|---|
| Must this object be tracked through time, even if all its attributes change? | **ENTITY** | Identity is not intrinsic: it is a meaning layered on because it is useful (p. 67) |
| Are two interchangeable instances equivalent? | **VALUE OBJECT** | Can be complex and reference ENTITIES (a route references cities) (p. 71) |
| The operation naturally belongs to neither, and is stateless? | **SERVICE** | Three cumulative criteria required (p. 76) |
| This concept only serves to group code? | **MODULE**, not a domain object | A module named after a technology is a modeling error (p. 80) |
| Creation is complex, conditional, or hides a hierarchy? | **FACTORY** | A public constructor follows **the same rules** as a factory (p. 102) |
| You must find an object without traversing the whole graph? | **REPOSITORY**, on roots only | One repository per entity is an error (p. 108) |

**The decisive test for ENTITY vs VALUE OBJECT**: “Is Address a VALUE OBJECT? **Who is asking?**” (p. 72). An address is a value for a mail-order site, an ENTITY for a postal operator.

### VALUE OBJECT — non-negotiable constraints

- **Immutable** after creation. No setter, no `update()`, no method that mutates `this`.
- Its attributes form **a conceptual whole**: street + city + postal code together, not three fields of `Person`.
- An operation that “modifies” returns **a new instance**: `withAmount(x)`, `mixedWith(other)`, `plus(pie)`.
- Sharing is safe only if the object is strictly immutable (p. 72-73).

**Review signal**: a shared VALUE OBJECT with a method that mutates its state. Unreproducible bug, invisible in unit tests.

### SERVICE — three cumulative criteria (p. 76)

1. The operation concerns a domain concept that naturally belongs to neither an ENTITY nor a VALUE OBJECT.
2. The interface is defined in terms of model elements.
3. The operation is **stateless**: no private state affects its behavior.

**Drifts to refuse**:
- “doer” objects (`-Manager`, `-Helper`, `-Processor`);
- the service that strips ENTITIES of their behavior;
- procedural slippage: abandoning the idea of putting behavior in an object.

**Granularity benefit**: **medium-grained** services prevent coordination from rising into the application layer, “allowing domain knowledge to leak into application code” (p. 77).

## 2. AGGREGATE — the most operational part of the book

### Definition

> “A cluster of associated objects treated as a unit for data changes. Each AGGREGATE has a root and a boundary. The root is a single ENTITY; it is the only member that outside objects may refer to.” (p. 90)

### The seven rules (p. 92)

1. The root carries global identity and **answers for invariants**.
2. Internal entities have **local** identity; do not generate global identifiers for them.
3. Nothing outside may hold a reference to the inside, except the root. The root may lend an internal reference **transiently**, or hand back a **copy** of a value.
4. Corollary: **only roots are accessible by query**.
5. Internal objects **may** reference other roots: the boundary blocks exit, not entry.
6. A deletion removes everything within the boundary.
7. **Any validated internal change must leave all the aggregate's invariants satisfied.**

### The rule that settles every debate

> “Invariants applied within an AGGREGATE will be applied at the completion of each transaction.” (p. 91)

**Consequence**: a rule that crosses two aggregates is **not** supposed to always be up to date. Handled by events, batches, or with a specified delay. Eventual consistency between aggregates = legitimate; within = never.

### Cutting procedure — pointer

The step-by-step procedure — list immediate invariants, group, measure contention, loosen, exit, write assertions — is in `ddd-implementing` § 2, with the quantification of loaded objects. Here, retain the criterion: the boundary is that of **invariant and contention**, not physical composition.

### The purchase order case study (p. 93-97) — know it by heart

Situation: `Purchase Order` with an approval limit, line items, and shared `Part`s.

| Attempt | Result |
|---|---|
| Lock per line | George edits line 1 (500), Amanda line 2 (600); each validates against their view of the total; the P.O. is worth 1,100 against a limit of 1,000. **Invariant broken, nobody knows.** |
| Lock the whole P.O. | Correct, but blocks parallel work |
| Lock the `Part`s too | Propagates contention in cascade |
| **The line carries its own price** | Changing a `Part` price no longer modifies the lines; a queue of lines with stale prices is presented, to be updated or exempted |

**Lesson**: the boundary is a boundary of **invariant and contention**, not of composition. Line → part was loosened and P.O. → lines was tightened.

### Review signals

| Smell | What is probably broken |
|---|---|
| A repository returns an internal entity | Rule 4 violated |
| Two aggregates modified in the same transaction with a shared invariant | Boundary too narrow, or misidentified invariant |
| One `save()` per line in a loop | Boundary too wide, or misplaced transaction |
| A public identifier on an internal entity | Rule 2 violated |
| An invariant verified “later, by a batch” inside an aggregate | Rule 7 violated |
| An internal entity exposed in an API | Rule 3 violated |
| A `@Transactional` on an application service touching three roots | To be documented: either eventual consistency, or boundary to reconsider |

## 3. FACTORY and REPOSITORY

### FACTORY (p. 98-105)

Two requirements: each creation method is **atomic** and applies **all** invariants; the factory is abstract toward the **desired type**, not concrete classes.

- On the **root** to add an element to an existing aggregate.
- On an object closely involved in the generation.
- Standalone when there is no natural host.
- “A FACTORY should only be attached to an object that has a natural close relationship with the product” (p. 101).

**Reconstitution ≠ creation** (p. 103-104): no new identifier, and plan a repair strategy if stored data violates an invariant. Reconstitution can be harder than creation.

### REPOSITORY (p. 106-113)

> “Provide repositories only for aggregate roots that actually need direct access.” (p. 109)

**A repository is not**:
- free SQL access or a gateway for arbitrary queries;
- access to internal objects;
- a transaction manager — “the client likely has the context to properly initiate and commit units of work” (p. 111);
- a disguised factory: no `findOrCreate`;
- one repository per entity.

**VALUE OBJECTS**: generally no global access. If you want to query an existing value, “it is worth considering that this is actually an ENTITY whose identity you have not recognized” (p. 108).

**Performance**: the client ignores the implementation, the developer does not. Documented counterexample: a “all objects” query instantiated the entire factory in memory, crashed in production, invisible in tests (p. 110).

## 4. SPECIFICATION — pointer

A SPECIFICATION states a constraint on the state of **another** object; it **observes**, it does not guarantee. The detail — three uses (validation, selection, construction), distinction from the invariant, cost of an overly fine implementation — is in `ddd-deep-modeling` § 5.

Here, retain only the boundary with AGGREGATE: an invariant is guaranteed **at commit** by the root; a SPECIFICATION is evaluated on demand, on an object it does not own. Never present one as the other.

## 5. Layers

| Layer | Responsibility | Prohibited |
|---|---|---|
| Interface | Show, interpret commands | Business rule |
| Application | Direct tasks, transaction, orchestration | **Business state**, business rules |
| Domain | Concepts, rules, invariants | HTTP, SQL, framework, JSON |
| Infrastructure | Generic technique | Knowledge of the domain |

An element depends only on its own layer or on layers **below**. Communication upward goes through an indirect mechanism. This table describes DDD **responsibilities**; the dependency rule that links them — and the direction the arrows point — is in `clean-architecture` § 1.

**Violation tests**: an entity that knows about HTTP; a repository that builds JSON; a business `if` in a component; a rule test that requires a database.

## Tactical review checklist

- [ ] Is each invariant identifiable, named, and true at commit?
- [ ] Does the aggregate boundary match real contention, or physical composition?
- [ ] Does no outgoing reference point into another aggregate?
- [ ] Are VALUE OBJECTS immutable and without setters?
- [ ] Does no repository return internal entities or `findOrCreate`?
- [ ] Are services stateless, named in the domain language, and not `-Manager`s?
- [ ] Are identical selection and validation rules expressed **only once**?
- [ ] Is the application layer thin — orchestration, not decision?

## Team convention — application use case classes (01/01/2027)

- In the application layer, a use case is a **class** named after the use case with a single
  public `execute(input)` method; secondary ports (repositories, clocks, buses) are injected
  through the constructor. The class orchestrates domain objects and ports, holds no
  business invariant of its own (invariants live in the domain), and is covered by a
  **mirror test file** `tests/usecases/<usecase>.test.ts` (or `<usecase>_test.py`) whose
  `it("S<n> — Given ... When ... Then ...")` entries include the ticket's SBE scenarios.
  No one-file-per-scenario layout. Reference:
  `agent-kit-startup/63-convention-usecase-execute-tests-miroirs.md`.

