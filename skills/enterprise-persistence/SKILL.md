---
name: enterprise-persistence
description: Business logic and persistence without ORM coupling — Transaction Script, Domain Model, Data Mapper, Unit of Work. When choosing a domain style or persistence leaks into the domain.
---

# Enterprise persistence — choosing the style, holding the mechanisms

Full reference: `docs/agent-kit/poeaa/` (ch. 1-3, 5, 9-12, 16; **PDF** pages, see `00-index.md`). **Detail on demand**: `docs/agent-kit/poeaa/09-quick-reference.md` (§ 3 cost of styles, § 4 mechanisms, § 5 concurrency, § 6 identity, associations, owned objects, inheritance, § 7 signals, § 8 checklist, § 10 full refusals).

**Scope**: choosing the **business logic style** (Transaction Script, Domain Model, Table Module, Service Layer), the **mechanisms** (Data Mapper, Unit of Work, Identity Map, Lazy Load), **structural mapping** and **offline concurrency**. Out of scope: invariants and aggregate (`ddd-tactical`, `ddd-implementing`), REPOSITORY (`ddd-tactical`), dependency direction (`clean-architecture`), code quality (`clean-code`). Patterns are **conceptual**: no rule names a language or an ORM. A mechanism without its cost is a recipe; this skill does not give one.

## 1. Hard rules

1. **The style is chosen on business logic complexity**, not on fashion or on the library (p. 43).
2. **No rule names a framework**: "unit of work", not "Hibernate session".
3. **A gateway is not a Repository, nor is a Data Mapper.** Repository is an aggregate-oriented collection abstraction.
4. **The transactional boundary is an aggregate**, decided by the application service. The unit of work executes it, it does not define it.
5. **One instance per record in a unit of work** (p. 196).
6. **Lazy loading is a decision**; without a loading strategy, N+1 is certain (p. 202).
7. **Offline concurrency is handled by detection or prevention**, never by a per-entity lock: it contradicts the aggregate boundary (p. 421).
8. **Every mechanism comes with its price.** No named price, no recommendation.
9. **A key is non-significant and immutable** (p. 215); the business key becomes an attribute. Generation: sequence or block reservation; auto-increment prevents inserting related objects in the same transaction (p. 217).
10. **Inheritance is mapped by a schema choice** (Single, Class, Concrete Table), measured in joins, keys and refactorings (p. 272, 280, 289). Mixing is allowed.

## 2. Decision tree — which style?

```
Rules that vary, branch or repeat?
├─ no (CRUD, stable procedures)
│   ├─ Record Sets provided by the environment → Table Module + Table Data Gateway
│   └─ otherwise → Transaction Script + gateway
└─ yes (invariants, calculations that change)
    ├─ schema close to the model, simple domain → simple Domain Model + Active Record
    └─ rich domain, schema that varies → rich Domain Model + Data Mapper (+ REPOSITORY)
Several client types, or several resources per use case → Service Layer.
One client, one resource → do not add it.
```

The tipping point is not a number: duplication across transactions, cascading `if` on a type, volatile rules (p. 43-44, 123). **Service Layer**: calculation and invariants go in the model; notify, publish, orchestrate, wrap in transactions go in the service (p. 144). Cost of styles: `09-quick-reference.md` § 3.

## 3. The mechanisms and their price

- **Unit of Work**: who tracks changes and commits? Without it, partial writes and forgotten `save()`. Price: scope, registration, write ordering. One per business transaction, never shared across threads (p. 191).
- **Identity Map**: two reads, one instance. Without it, modifications overwrite each other. Price: cache to invalidate, scope = transaction (p. 197).
- **Lazy Load**: when does the data arrive? Price: proxies, identity, ripple loading (p. 200-210).
- **Data Mapper**: isolates the domain from the schema. Price: complex layer, buy rather than build.

## 4. Offline concurrency

```
Does the business transaction fit in one request? yes → system transaction.
no → low concurrency, acceptable non-scalability → accepted long transaction
    → otherwise: rare conflict → Optimistic Offline Lock (version at commit, p. 82)
               frequent or costly conflict → Pessimistic Offline Lock (immediate lock)
               several objects form a whole → Coarse-Grained Lock on the root (p. 420-421)
```

The lock must be **implicit** (framework, layer supertype): forgetting it makes it useless (p. 429-430).

## 5. Structural mapping

```
Found on its own (identity)? yes: simple association → Foreign Key Mapping (key on child side) ;
  many-to-many → Association Table Mapping ; hierarchy → Single / Class / Concrete Table.
no (lives inside an owner): value queryable in SQL → Embedded Value ;
  owned, null external reference → Dependent Mapping (incompatible with Unit of Work) ;
  isolated graph, never queried in SQL → Serialized LOB.
```

## 6. Response format

1. **Style** and the signal that justifies it. 2. **Persistence**: gateway, Active Record or Data Mapper. 3. **Mechanisms** needed, each with its price. 4. **Transactional boundary**: which aggregate, who commits. 5. **Mapping**: identity, foreign key side, owned objects, inheritance, with their cost. 6. **Concurrency**: which one, on what. 7. **The test that proves the choice**: two reads, two sessions, one commit.

## 7. Refusals

- "Lock all entities": contention and contradiction with the aggregate (p. 412, 421).
- "Use the customer number as key": significant key, hence mutable (p. 215).
- "This is a Repository" (about a gateway): a gateway translates data.
- "Add a `save()` after each modification": that is the absence of a unit of work.
- "Which ORM should we choose?": out of scope, tool choice belongs to the project.
- "We'll see about concurrency in production": it is hard to test (p. 78).

Full list: `09-quick-reference.md` § 10.
