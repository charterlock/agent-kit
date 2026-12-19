---
name: ddd-implementing
description: DDD implementation (Vernon) — aggregate rules, identity, VALUE OBJECTS, repository, factories. When splitting an aggregate in real code or persisting through an ORM.
---

# DDD implemented — the rules Vernon adds

Full reference: `docs/agent-kit/iddd/` (ch. 5-6, 10-12, 14).

**Scope**: this skill does not repeat `ddd-tactical`. `ddd-tactical` says **what a pattern is** (Evans); this one says **how to hold it in real code** and **when you are allowed to deviate from it** (Vernon). In case of disagreement, Evans defines, Vernon operationalizes — and says so. Integration between contexts is in `ddd-integrating`; dependency direction between layers is in `clean-architecture`; persistence mechanisms (unit of work, identity, lazy loading, offline locks) are in `enterprise-persistence`.

## 1. The four rules — non-negotiable by default

Evans's **seven rules** (root, local identities, internal references, queries, deletion, invariants) are in `ddd-tactical` § 2. The four rules below are their **transactional** version in Vernon: they do not replace them, they say where to cut in the code.

| # | Rule | Forbidden | Page |
|---|---|---|---|
| R1 | **Model true invariants within consistency boundaries** | Grouping by composition, a language word, or “what goes together” | 353-355 |
| R2 | **Design small aggregates** | Making the root carry unbounded collections | 355-358 |
| R3 | **Reference other aggregates by identity** | Holding an object pointer to another aggregate | 359-364 |
| R4 | **Use eventual consistency outside the boundary** | Demanding immediacy from a rule that spans several aggregates | 364-366 |

**The equation to remember**: “Aggregate is synonymous with transactional consistency boundary” (p. 354). An aggregate is not an object graph.

**The rule that makes the others usable**: “a properly designed Bounded Context modifies only one aggregate instance per transaction, in all cases” (p. 354). It is a rule of thumb, but it “gets to the heart of the reason aggregates exist”.

**The invariant test**: if the rule writes as `c = a + b`, then `a`, `b` and `c` are in the same boundary — otherwise `c` can be wrong at commit (p. 354).

## 2. Decision tree — where to cut

```
1. List the business rules that must be true IMMEDIATELY.
2. For each, ask: “who owns the work of making it true?”
   ├─ the user performing this use case        → transactional (R1)
   └─ another user, the system, time           → eventual consistency (R4)
3. Group what must be modified together to hold the transactional rules.
4. Check contention: how many actors would block each other?
5. Loosen anything highly contended or changing independently.
6. Quantify: how many objects does a common operation load? (p. 372-375)
7. If the resulting boundary is a big cluster → return to 2, the rule is probably wrong.
```

**The criterion that settles debates** (p. 366-367): the transactional/eventual choice is neither technical nor ideological. “Neither of these tendencies gives a clean answer to the domain, only a technical preference” (p. 366).

**Alarm signal on a use case**: a use case that requires modifying several aggregates in one transaction is “to be received with skepticism” (p. 358). It reveals either a missed invariant or a missing concept — and if that concept leads to a big cluster, the answer is R4.

## 3. The four authorized deviations — and their price

“An experienced DDD practitioner may decide to persist changes to several aggregates in one transaction, but only with a good reason” (p. 367).

| Deviation | When it is defensible | What degrades | Page |
|---|---|---|---|
| **Interface convenience** | Creating a batch of aggregates, semantically identical to successive creations | The transaction grows longer, creations are coupled | 367-368 |
| **Lack of a technical mechanism** | No messaging, no timer, no background thread | Performance, scalability, back to the big cluster | 368-369 |
| **Imposed global transactions** | 2PC imposed by company policy | Scalability: the system will “probably never scale” | 369 |
| **Query performance** | The repository is too slow and a direct pointer speeds up reads | The aggregate's size; it is a trade-off, not a given | 369-370 |

**What is not a deviation**: “it's simpler to code”, “the ORM allows it”, “we'll see later”. The book recalls: “We are certainly not looking for excuses to break the rules of thumb” (p. 370).

## 4. Reference by identity — how to navigate without a pointer

`private Product product` becomes `private ProductId productId` (p. 362).

| Need | Route | Verdict |
|---|---|---|
| Load a dependent for a command | the application service loads it **before** the call and passes it as a parameter | recommended (p. 362) |
| Complex resolution, several dependents | Domain Service passed to the command (double dispatch) | possible, not to be confused with permanent injection (p. 363, 387) |
| Lazy loading from inside the aggregate | Disconnected Domain Model | “generally less favorable” (p. 362, 387) |

**Misreading prohibition**: referencing several aggregates in one query does not give the right to modify two or more of them (p. 363).

**Injection prohibition**: “Injecting a Repository or a Domain Service into an aggregate should generally be considered harmful” (p. 387). Injection remains correct in **application services**.

## 5. Identity — four strategies, one moment

| Who generates identity | When it is the right choice | Cost | Page |
|---|---|---|---|
| The user | identity has business meaning (account number, product code) | input, uniqueness to verify, costly change | 174-175 |
| The application (UUID/GUID) | distributed creation, no round-trip to the database | unreadable identifiers, index volume | 175-178 |
| Persistence (sequence) | a single store, centralized creation | forces persistence to know identity; coupling to storage | 179-182 |
| Another BOUNDED CONTEXT | the object is defined elsewhere (tenant, customer) | dependency on a third-party system | 183 |

**Timing matters**: an identity generated by persistence does not exist before `save()`. If an event, a message or a key must carry the identity, it must be generated **beforehand** — therefore on the application side (p. 184-185).

**Surrogate identity**: a technical key (sequence) can coexist with a domain identity (UUID), provided the former stays internal and the latter carries references (p. 186-188). Never expose the technical key in the ubiquitous language.

## 6. VALUE OBJECTS — the code rules

- Immutable: no setter, no `update()`. A “modification” returns a new instance (p. 221-223).
- A conceptual whole: the value is complete or does not exist (p. 223-226).
- Equality by value, not by reference (p. 227-228).
- Side-effect-free behavior: an operation mutates neither `this` nor its arguments (p. 228-231).
- A VALUE may reference an ENTITY without taking on its identity (p. 230-231).

**Persistence — choose knowingly** (p. 249-263):

| Strategy | When | What it costs the model |
|---|---|---|
| One column per attribute (single value) | the value is simple and stable | no cost if mapping stays in infrastructure |
| Multiple values serialized in one column | collection of values, no per-element querying | loss of queryability |
| Dedicated table treated as an entity | volume, referential integrity required | reintroduces a technical ENTITY (p. 255-259) |
| Join table | many-to-many relation of values | mapping complexity (p. 260) |
| Enum-as-state | states with behavior | mapping must preserve the value, not the ordinal (p. 261-263) |

**Prohibited**: letting the data model dictate the shape of the VALUE OBJECT. “Reject the undue influence of data-model leakage” (p. 249-251).

## 7. REPOSITORY — an illusion of a collection, not a database abstraction

“Design with a collection orientation rather than a data-access orientation” (p. 441). A DAO expresses itself in tables; a repository expresses itself in aggregates.

| The repository does | The repository does not |
|---|---|
| return complete aggregate **roots** | return internal entities |
| behave like an in-memory collection (`add`, `remove`, `findById`) | expose SQL, a `Query`, a generic `Criteria` |
| hide reconstitution (mapping, loading) | manage transactions in place of the client |
| accept **use-case-oriented** queries | become a `findOrCreate`, a disguised factory |

**Two warnings the pattern alone does not give**:

1. **Transactions**: a test that passes on a local database does not prove production behavior (p. 437). The repository does not decide the transactional boundary; the application service does, and one aggregate per transaction.
2. **Type hierarchies**: a repository that returns a hierarchy forces clients to know the subclasses and breaks polymorphism (p. 438-439).

**Tests**: an in-memory implementation is the way to test the domain without a database (p. 445-448); it must be replaced by an integration test of the real repository, not by repository mocks.

## 8. FACTORY and application service

**FACTORY**: prefer a factory method **on the root** when the created object belongs to an existing aggregate (p. 391-396); a factory on a **service** when creation depends on another context or a policy (p. 397-399).

**Application service**: “Keep Application Services thin, using them only to coordinate tasks on the model” (p. 521).

| It does | It does not |
|---|---|
| open the transaction, close it | decide a business rule |
| load the aggregate, call its command | manipulate the aggregate's internal attributes |
| publish Domain Events | contain a business `if` |
| apply security and idempotence | serve as an adaptation layer for the UI |

**One use case = one service method** (p. 521, 526-527). If one method serves several use cases with optional parameters, it is the anemia symptom described p. 16-19.

## 9. Warning signs

| Signal observed | What is probably broken | Page |
|---|---|---|
| Two users modify the same aggregate for unrelated reasons and one fails | false invariant, composition boundary | 351 |
| A command loads thousands of objects to add one | aggregate too large | 355-356 |
| A `0..*` collection assumed to be rarely populated | illusion about real cardinality | 356 |
| The root is “dirtied” on every command to force the version | misplaced versioning | 385 |
| A `@Transactional` covers several roots without justification | R1 or undocumented deviation | 354, 367 |
| Identity is generated by the database while an event carries it | wrong identity generation moment | 184-185 |
| A VALUE OBJECT has a setter “for the ORM” | data-model leakage | 249-251 |
| A repository exposes one query per screen | repository turned DAO | 441 |
| An application service contains a business rule | anemic model | 16-19, 521 |

## 10. Review checklist

- [ ] Each invariant is named and true **at commit**, not “after a batch”.
- [ ] A transaction modifies only one aggregate, or the deviation is named among the four (p. 367).
- [ ] No object reference to another aggregate; dependencies are resolved before the call (p. 362).
- [ ] The boundary was not drawn from the `1..*` associations of the data model.
- [ ] Identity exists **before** any event publication (p. 184-185).
- [ ] VALUE OBJECTS have neither setters nor methods that mutate `this` (p. 221-223).
- [ ] No repository returns internal entities, `findOrCreate`, or screen-driven queries (p. 441).
- [ ] The application service contains no business decision (p. 521).
- [ ] The aggregate's cost was quantified: objects loaded per common operation (p. 372-375).

## 11. Expected response format

1. **Proposed boundary** — which exact invariant justifies it, in one sentence the expert would repeat.
2. **What moves out** — the concepts set aside and the rule that sets them aside.
3. **Transactional consequence** — one transaction, or eventual consistency with the accepted delay.
4. **Cost** — objects loaded, writes, data migrations, tests to rewrite.
5. **Possible deviation** — which of the four, and why it is temporary or permanent.
6. **The test that proves the boundary** — a concrete concurrency scenario, not an intention.

## 12. Explicit refusals

| Request | Response |
|---|---|
| “Put everything in one aggregate to guarantee consistency” | Refuse: big cluster, false invariants, cascading commit failures (p. 349-351) |
| “We'll do consistency in the database, with constraints” | The database does not name invariants; the model must carry them (p. 348) |
| “Inject the repository into the entity, it's simpler” | “generally harmful” (p. 387) |
| “Generate IDs in the database, we'll deal with it later” | Shifts the moment of identity and breaks events (p. 184-185) |
| “Add a setter, the ORM needs it” | Data-model leakage (p. 249-251) |
| “Make a generic repository for all entities” | One repository per root, collection-oriented (p. 441) |
| “It's a use case, so a transaction on three aggregates” | Check the invariant and the question “who owns this work?” (p. 366-367) |
