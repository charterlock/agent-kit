# Enterprise persistence — quick reference

Synthesis written by the kit from chapters 1-3, 5, 9-12 and 16 of the book. **This is not a chapter of the book**: the pages cited (`p. 215`) are those of the working **PDF**, as in the other files in this folder (see `00-index.md`).

The `enterprise-persistence` skill loads this file on demand: it carries the detail (cost of each style, mechanisms, offline concurrency, identity, associations, owned objects, inheritance, warning signs, checklist, full refusals). The section numbering is that of the old `SKILL.md` (the current skill is renumbered).

## 3. Choosing the style — what each option costs

| Style | Choose if | Price | Exit signal |
|---|---|---|---|
| **Transaction Script** | little logic, one procedure per action | duplication between transactions, cascade of conditions | rules look alike and diverge |
| **Simple Domain Model** | schema close to the model, moderate logic | limited mapping, but coupling to the schema | the class/table one-to-one breaks |
| **Rich Domain Model** | complex rules, several algorithms | learning, complete mapping | the reverse (back to script) is rarely profitable |
| **Table Module** | `Record Set` at the center of the ecosystem | no object identity, weak polymorphism | outside a `Record Set`, the pattern brings nothing |
| **Service Layer** | several clients, several resources per use case | one more layer | one client, one resource: useless |

**Service Layer — the sharing rule**: domain logic (calculations, invariants) goes in the model; application logic (notify, publish, orchestrate, transact) goes in the service (p. 144). An application service that contains a business rule empties the domain.

## 4. Mechanisms and their price

| Mechanism | Question | Without it | Price |
|---|---|---|---|
| **Unit of Work** | who tracks changes and commits? | partial writes, forgotten `save()`, broken order | scope to manage, object registration, write order |
| **Identity Map** | two reads, one or two objects? | two instances, modifications overwriting each other | cache to invalidate, key to choose, scope = transaction |
| **Lazy Load** | when does the data arrive? | whole graph loaded, or N+1 | proxies, identity, ripple loading, dependency on the database |
| **Data Mapper** | who isolates the domain from the schema? | domain coupled to the schema, slow tests | complex layer, to buy rather than build |

**Unit of Work**: one per business transaction, never shared between threads (p. 191). Registration by the object rather than the caller: a silent omission costs more than the mechanics (p. 188). Commit orders writes and can fix a constant table order to reduce deadlocks (p. 191).

**Identity Map**: key = stable primary key, one map per type (p. 197). Scope = transaction; beyond that, it is a cache with freshness problems. It can be placed **inside** the unit of work (p. 193).

**Lazy Load**: four forms — lazy initialization, virtual proxy, value holder, ghost (p. 200-210). The proxy must remain compatible with the Identity Map, otherwise two proxies recreate the identity problem (p. 201). Do not lazily load a field from the same row: it arrives with the rest (p. 202).

## 5. Offline concurrency

```
Does the business transaction fit in one request?
├─ yes → system transaction, nothing more
└─ no
    ├─ concurrency is low and non-scalability is acceptable
    │     → long transaction, accepted
    └─ otherwise
        ├─ rare conflict → Optimistic Offline Lock (version at commit)
        └─ frequent or costly conflict → Pessimistic Offline Lock (immediate lock)
              └─ several objects form a whole → Coarse-Grained Lock (aggregate root)
```

- **Optimistic** = detection at commit; **pessimistic** = prevention (p. 82).
- The optimistic lock also detects **read inconsistencies** if the read objects the decision depends on are versioned (p. 402).
- The pessimistic lock **raises immediately** when unavailable: waiting twenty minutes makes no sense (p. 412).
- The **coarse-grained** lock follows the aggregate boundary; locking each entity contradicts it (p. 420-421).
- The lock must be **implicit** (framework, layer supertype): an omission makes the scheme useless (p. 429-430).

## 6. Structural mapping — identity, links, owned objects, inheritance

The decision tree is in the skill; here is the detail by family.

### Identity

| Decision | Rule | Page |
|---|---|---|
| meaningful or meaningless key | meaningless: human error breaks uniqueness and immutability | 215 |
| simple or composite key | simple by default; composite only if the model requires it | 215 |
| type | long integer; avoid dates | 216 |
| uniqueness scope | whole database, or **the whole hierarchy** in case of inheritance | 216 |
| generation | sequence or block reservation; auto-increment prevents inserting linked objects in the same transaction | 217 |

The key table is read in a **separate transaction**: the lock lasts for the reservation, not the whole business transaction (p. 217).

### Associations

- A collection reverses the direction: the foreign key is **on the child side** (p. 234).
- Updating a collection: delete/reinsert (only if the children are owned), back pointer, or diffing (p. 234-235).
- Many-to-many: link table without identity, composite primary key (p. 245). Loading 100 parents costs 101 queries without a join (p. 252).
- An immutable link simplifies everything: add = insert, remove = delete (p. 236).
- Load cycle: targeted `Lazy Load`, or empty object registered immediately in the `Identity Map` (p. 236).

### Owned objects

| Pattern | Condition | Trap |
|---|---|---|
| `Dependent Mapping` | a single owner, no external reference | incompatible with a `Unit of Work`: dependents escape its control (p. 259) |
| `Embedded Value` | value object, or simple dependent | multiple dependents give unreadable numbered columns (p. 264) |
| `Serialized LOB` | isolated graph, never queried in SQL | class versioning, duplicated data, XML edited by hand (p. 267, 270) |

A modification of a dependent must **mark the owner as modified** (p. 259). Making the dependent immutable simplifies mapping.

### Inheritance

| Form | Strengths | Weaknesses |
|---|---|---|
| `Single Table` | no joins, free refactoring | empty columns, wide table, single namespace (p. 272) |
| `Class Table` | clean schema, direct link | join or multiple queries, costly refactoring (p. 280) |
| `Concrete Table` | self-contained tables, no joins | keys unique across the hierarchy, no integrity to the abstract class, `find` on all tables (p. 287-289) |

**Do not choose a single form for the whole hierarchy**: mixing is explicitly allowed (p. 272, 280, 289).

`Inheritance Mappers` organizes the code, whatever the schema: one mapper per class, `load`/`save` hooks in a chain, and a facade mapper for `find` at the abstract level (p. 296-297). Duplicating the superclass mapping is "a heinous crime" (p. 297).

## 7. Warning signs

| Observed signal | Diagnosis | Action |
|---|---|---|
| `save()` calls scattered through application code | no unit of work | centralize commit, one scope per transaction |
| Two objects modified for the same row | no Identity Map | map per type, primary key, transaction scope |
| SQL queries in a loop | no loading strategy | explicit eager/batch, or Lazy Load with measurement |
| A model that imports the ORM | missing Data Mapper, or Active Record on a rich domain | take persistence out behind an interface |
| A Service Layer that computes rules | anemic model | move the logic into the domain |
| A per-entity lock on an aggregate | contradicted boundary | Coarse-Grained Lock on the root |
| "Optimistic everywhere" while conflicts are frequent | wrong lock choice | Pessimistic Offline Lock, or review the transaction duration |
| An 800-line `Transaction Script` with `if`s per type | disguised rich domain | refactor toward a Domain Model (p. 44) |
| A business key (social security number, customer code) | meaningful key: non-unique and mutable sooner or later | technical key, the business key becomes an attribute (p. 215) |
| An auto-increment on a table of linked objects inserted in the same transaction | the key is not known before commit | sequence or block reservation (p. 217) |
| A collection updated by delete/reinsert without a single owner | `Dependent Mapping` applied outside its conditions | `Foreign Key Mapping` with diffing (p. 234, 259) |
| One table per concrete class, keys not unique across the hierarchy | identity collision between subclasses | global key, or composite key with the table identifier (p. 287) |
| A `find` on the parent class that queries all tables | `Concrete Table Inheritance` without measurement | accept the cost, or switch to `Single Table`/`Class Table` (p. 288) |
| A LOB referenced from outside | non-isolated structure | `Foreign Key Mapping`, or explicit reference scheme (p. 267) |

## 8. Review checklist

- [ ] The style is named and justified by the complexity of the logic, not by tooling.
- [ ] No rule in the persistence code depends on a named framework.
- [ ] The transactional boundary is named: one aggregate per transaction, or explicit exception.
- [ ] One unit of work per business transaction; no mutable global scope.
- [ ] A single instance per record in the transaction.
- [ ] The loading strategy is explicit (eager, batch, lazy) and measured.
- [ ] The repository, if any, is a collection abstraction — not a renamed gateway.
- [ ] The offline lock is chosen (optimistic/pessimistic) and its scope follows the aggregate.
- [ ] The key is technical, meaningless, and unique at the required level (table, database or hierarchy).
- [ ] Key generation makes it possible to insert linked objects in the same transaction.
- [ ] The side that carries the foreign key is the child's, not the parent's.
- [ ] Each owned object meets its conditions: one owner, no external reference.
- [ ] A `Dependent Mapping` is not combined with a `Unit of Work`.
- [ ] The inheritance form is named, justified, and may vary within the hierarchy.
- [ ] Each mechanism has its cost written down: write order, cache, queries, contention.

## 10. Explicit refusals

| Request | Answer |
|---|---|
| "Which ORM should I choose?" | Out of scope: this skill decides the mechanism, not the library. Tool choice belongs to the project. |
| "Put a Unit of Work everywhere, it's cleaner" | Refuse: without a multi-object transaction, it is a layer with no benefit. |
| "Lock all entities" | Refuse: massive contention, and contradiction with the aggregate boundary (p. 412, 421). |
| "It's a Repository" (about a gateway) | Refuse: a gateway translates data; a Repository is an aggregate-oriented collection abstraction. |
| "Add a `save()` after each modification" | Refuse: that is the absence of a unit of work, not a solution. |
| "Load everything eagerly to avoid N+1" | Check the cost: the remedy can be worse than the disease (p. 202). |
| "Use Active Record, it's simpler" | Acceptable if the domain is simple and the schema isomorphic; refuse if the domain is rich (p. 50, 174). |
| "We'll see about concurrency in production" | Refuse: concurrency is hard to test (p. 78); the absence of a choice is an implicit choice. |
| "Use the customer number as primary key" | Refuse: meaningful key, hence mutable; keep a technical key (p. 215). |
| "One table per class is cleaner" | Check: join on load, costly refactoring; `Single Table` may be enough (p. 272, 280). |
| "Serialize the whole graph into one column" | Check: is the graph queried in SQL, or referenced from outside? (p. 267) |
| "Put the children in `Dependent Mapping`" | Check the two conditions: one owner, no external reference; otherwise `Foreign Key Mapping` (p. 259). |
