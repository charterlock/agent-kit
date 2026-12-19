# Chapters 11 and 12 — Factories and Repositories (p. 389-448)

Vernon does not rewrite Evans: he shows where the two patterns break in practice. On the factory, he adds a site the blue book left open — the **factory method on the aggregate root** — and a justification Evans had not developed: **multi-tenancy**. Creating a `CalendarEntry` under the wrong `TenantId` is a security fault, not a construction mishap (p. 390). The factory therefore becomes an identity checkpoint. When there is no natural host, it is a **service** that becomes a factory, to translate objects from another context (p. 397-399).

On the repository, he adds a distinction the blue book does not make: **collection-oriented** (you add once, change tracking is implicit) vs **persistence-oriented** (you call `save()` on each creation and each modification) (p. 402, 418). He draws concrete consequences: the repository is not a database abstraction, it is a **useful lie** — an in-memory collection — whose price is paid in performance, serialization, and transactions. And two warnings the pattern alone does not give: multi-aggregate transactions that pass tests can fail in production (p. 437), and type hierarchies produce clients that know the subclasses (p. 438-439).

---

## 1. Factory: what Vernon seeks to correct (p. 389-391)

The chapter starts from Evans's motivation — move complex creation, hide concrete classes, create the whole aggregate while respecting its invariants (p. 389) — then introduces a nuance of status:

> An object with only that role "will not even be considered a first-class citizen of the model. It is only a Factory" (p. 390)

Three situations, three roles:

| Situation | What the factory is | Status in the model |
|---|---|---|
| Object dedicated to instantiating an aggregate type | Standalone Factory | Not a first-class citizen (p. 390) |
| Root producing another aggregate, or its internal parts | Factory method among the root's behaviors | The main behavior remains that of the aggregate (p. 390) |
| Service translating objects from another context | Factory on service | Interface on the domain side, implementation in infrastructure (p. 398) |

Vernon specifies that his aggregates have "mostly non-complex construction" (p. 390). The factory is therefore not there to simplify a technical assembly, but to **protect a correct state**: multi-tenancy, association with the right root, the invariant "a closed forum receives no discussion".

On Abstract Factory, he is deliberately terse: no example of a class hierarchy in his domain, and a reference to chapter 12 — "be prepared for the potential for pain that could result" (p. 391). Hierarchy factories are not forbidden; they are flagged as a costly commitment.

---

## 2. `Calendar.scheduleCalendarEntry()` — the factory guaranteeing the tenant (p. 391-395)

Table 11.1 (p. 391) lists the sites: `Tenant.offerRegistrationInvitation()`, `provisionGroup()`, `provisionRole()`, `registerUser()` (Identity and Access); `Calendar.scheduleCalendarEntry()`, `Forum.startDiscussion()`, `Discussion.post()` (Collaboration); `Product.planBacklogItem()`, `scheduleRelease()`, `scheduleSprint()` (Agile PM).

### The client protocol

The client holds the `Calendar` (hence its `TenantId` and `CalendarId`), asks the repository for a fresh identifier, and calls the factory with nine parameters:

```java
calendarEntry = calendar.scheduleCalendarEntry(
        calendarEntryRepository.nextIdentity(),
        new Owner("jdoe", "John Doe", "jdoe@lastnamedoe.org"),
        "Sprint Planning", "Plan sprint for first half of April 2012.",
        timeSpan, alarm, repetition, "Team Room", invitees);
calendarEntryRepository.add(calendarEntry);
```

Two design points visible in the test (p. 392-393): **the identifier comes from the repository** (`nextIdentity()`, see § 8), not from the factory; and **the client must add the instance to the repository** — "Failing to do so will release the new instance to be swept by the garbage collector" (p. 393). A factory returning an unregistered aggregate returns a doomed object.

### What the method guarantees

The `CalendarEntry` constructor requires 11 parameters; the client supplies only 9 (p. 393, 395). The two subtracted parameters — `Tenant` and `CalendarId` — are injected by the root:

> "This is where we guarantee that CalendarEntry instances are created only for the correct Tenant and in association with the correct Calendar." (p. 395)

This is Vernon's own contribution: the root factory is a **referential consistency check**, not a writing convenience.

### What it costs

Two named costs, not hidden:

1. **A persistence round-trip.** Since the factory is an instance method, the `Calendar` must first be loaded: "the Calendar will have to be acquired from its persistence store before it can be used" (p. 395). The test does so explicitly via `DomainRegistry.calendarRepository().add(calendar)`, then the factory works on the instance.
2. **A protected constructor.** `CalendarEntry` declares its constructor `protected` (p. 395), which **forces** going through the factory. It is a model choice: without it, a client could bypass the tenant guarantee.

### The guards

The factory does not validate its arguments: value objects and the `CalendarEntry` constructor (and the setters it self-delegates) already carry the guards (p. 394). Vernon adds that one *can* add another layer "if you'd like to be doubly cautious" (p. 394). The guard is therefore not misplaced: it is **delegated**, and the factory remains thin.

The name itself is an act of modeling. Domain experts stated "Calendars schedule calendar entries" (p. 394); a public constructor `new CalendarEntry(...)` could not have carried that sentence.

---

## 3. `Forum.startDiscussion()` — the factory that refuses (p. 395-397)

Same mechanics, one additional benefit: the factory **can refuse**.

```java
public Discussion startDiscussion(
        DiscussionId aDiscussionId, Author anAuthor, String aSubject) {
    if (this.isClosed()) {
        throw new IllegalStateException("Forum is closed.");
    }
    Discussion discussion = new Discussion(
            this.tenant(), this.forumId(), aDiscussionId, anAuthor, aSubject);
    // publication de DiscussionStarted, puis retour
    return discussion;
}
```

Three differences from `Calendar` (p. 396):

- **A business rule in the factory**: a closed forum creates no discussion. It is not a technical guard, it is a domain rule, and it is expressed in the right place.
- **An invariant expressed by the language**: "Authors start discussions on forums" (p. 396). The client writes `agilePmForum.startDiscussion(...)`, not `new Discussion(forum, ...)`.
- **A more favorable parameter ratio**: 3 supplied out of 5, `Tenant` and `ForumId` coming from the root (p. 396).

The motif is cumulative: load the root, let the root inject its identity and tenant, publish the event, return the aggregate, let the client register it.

---

## 4. Factory on service: translate, not assemble (p. 397-400)

Different case: there is no natural host in the local model. `CollaboratorService` produces `Author`, `Creator`, `Moderator`, `Owner`, `Participant` from a `Tenant` and a user identity (p. 397):

```java
public interface CollaboratorService {
    public Author authorFrom(Tenant aTenant, String anIdentity);
    public Creator creatorFrom(Tenant aTenant, String anIdentity);
}
```

The `UserRoleToCollaboratorService` implementation lives in the **infrastructure** layer (p. 398). It relies on `UserInRoleAdapter`, which queries the Open Host Service of the Identity and Access context and checks that the user has the requested role, then on `CollaboratorTranslator`, which translates the Published Language response into a local object (p. 398-399).

Four contributions, according to Vernon: a **vocabulary change** — Collaboration does not speak of "users" but of authors, creators, moderators, owners, participants (p. 398); a **separation of life cycles** — "We've managed to separate the life cycles and conceptual terminologies from the two Bounded Contexts by means of a Service-Based Factory" (p. 399); a **complexity boundary** — the adapter communicates, the translator translates, the factory mixes neither the two nor the local model (p. 399-400); and **simple collaborators** — `Author` extends `Collaborator`, which has only `emailAddress`, `identity`, `name`, and subclasses add only `equals`, `hashCode`, `toString` (p. 399).

The service is therefore a *translation* factory, and its place is infrastructure — not the model. It is the chapter's only case where a factory is not on a root.

---

## 5. Table — Factory: where to place it

| Situation | Location | Page |
|---|---|---|
| Add a `CalendarEntry` to an existing `Calendar` | Factory method on the `Calendar` root, aggregate constructor in `protected` | p. 391-395 |
| Open a `Discussion` in a `Forum` | Factory method on the `Forum` root, with the "closed forum" rule | p. 395-396 |
| Add a `BacklogItem`, schedule a release or a sprint | Factory method on the `Product` root | p. 391 |
| Create a tenant, group, role, user | Factory methods on the `Tenant` root | p. 391 |
| Produce a collaborator from a user in another context | Domain Service declared on the domain side, implemented in infrastructure | p. 397-398 |
| Conveniently provide a complex `Set<Invitee>` | Dedicated factory suggested by Vernon, not yet designed by the team | p. 395 |
| Create concrete types of a hierarchy according to parameters | Abstract Factory — no example in the book, explicit warning | p. 390-391 |
| Instantiate an aggregate type, with no other responsibility | Standalone Factory, outside the model in the strong sense | p. 390 |

Reading rule: as soon as a parameter can be **deduced from the root** (tenant, parent identifier), it must not be left to the client.

---

## 6. Repository: definition and scope (p. 401-402)

Vernon takes up Evans's definition — "the illusion of an in-memory collection of all objects of that type", with addition, removal, and criterion-based selection (p. 401) — then states the sentence governing the whole chapter:

> "These collection-like objects are all about persistence." (p. 401)

And the scope, as strict as Evans's:

> "Strictly speaking, only Aggregates have Repositories." (p. 402)

Immediate consequences:

- A persistent aggregate has **one** repository; the relationship is generally one-to-one (p. 401).
- Aggregate types sharing a hierarchy can share a repository: that is the exception, addressed in § 12 (p. 401).
- If the context does not use aggregates, or retrieves entities ad hoc, the pattern is "less useful" — Vernon goes so far as to write that one may prefer to do without it (p. 402). It is not a ritual obligation.
- Those using only a few DDD patterns "in a technical way" may prefer a repository to a DAO; others will prefer `Session` or `Unit of Work` directly (p. 402). The repository is a choice, not a dogma.

Two designs, and this is the chapter's real contribution:

| Design | Interface | Prerequisite | When |
|---|---|---|---|
| Collection-oriented | `add`, `addAll`, `remove`, `removeAll` — no `save` | The mechanism must implicitly track changes | ORM with copy-on-read / copy-on-write (Hibernate, TopLink) |
| Persistence-oriented | `save`, `saveAll`, `remove`, `removeAll` | No change tracking | In-memory data grid, key-value NoSQL |

---

## 7. Collection-oriented repository (p. 402-407)

### What "imitating a collection" means

The interface must not "hint in any way that there is an underlying persistence mechanism" (p. 402): no `save`, `flush`, or `commit`. The model to imitate is not `Collection` but **`Set`** (p. 403-404): adding the same aggregate twice is a no-op — the root's global identity guarantees uniqueness; "you don't need to 're-save' modified objects already held by the Repository" (p. 404); modification happens by asking the object to change state. The `CalendarRepository extends HashSet` example (p. 404-405) is pedagogical: `rename()` modifies the object, a later read returns the changed name, without `save()`.

### The technical prerequisite

The mechanism must **detect changes by itself** (p. 406), by **copy-on-read** (copy on load, comparison at commit) or **copy-on-write** (proxy that copies at first invocation, tracks changes, marks *dirty*). TopLink uses a variant of **explicit copy before write**: the client signals its intention (`registerObject`), the clone is created only then (p. 407). To retrieve this clone without naming persistence, Vernon proposes `editingCopy(Calendar)` or `useEditingMode()` (p. 417); the second locks the repository for modification, which matches real usage: "either read-only or read for modification" (p. 417).

### The price

Implicit copying adds "gratuitous overhead, in both memory and execution" (p. 407). In a very high-performance domain with many objects in memory, this is not neutral: measure, do not choose by habit.

---

## 8. Hibernate implementation (p. 407-415)

### Where the interface and implementation live

The **interface** goes in the same module (Java package) as the aggregate type: `CalendarEntryRepository` with `CalendarEntry` (p. 408). The **implementation** goes elsewhere: an `impl` subpackage of the domain module, or the infrastructure layer — `com.saasovation.collaboration.infrastructure.persistence` (p. 410-411). The second applies the Dependency Inversion Principle. It is a Spring bean with no argument constructor, with an injected `SpringHibernateSessionProvider`; each method calls `session()` to get the thread-bound `Session` (p. 411, 435-436).

### Additions and removals

`add()` and `addAll()` use `session().saveOrUpdate()`: adding twice is a no-op, extending `Set` semantics (p. 413). `remove()` and `removeAll()` use `delete()`.

On the return type, Vernon takes a position: no `boolean`.

> "in some cases answering true to an add-type operation does not guarantee success" (p. 408)

`true` may still depend on commit. `void` is more honest.

`addAll()` / `removeAll()` are a convenience, not a policy. Removing them cannot prevent a client from looping on `add()`; truly forbidding it would require one repository per transaction, "a potentially costly proposal" (p. 408).

### Physical or logical deletion

Some aggregates must never be deleted: referential, historical, legal reasons (p. 408-409). In that case, either expose no deletion method, or implement `remove()` as a transition to a *disabled* / *logically removed* state. Implicit rule: a public method will be used; if physical deletion is forbidden, do not expose it.

### Finders and identity

Three typical finders (p. 409): by identity (`calendarEntryOfId`), by parent aggregate (`calendarEntriesOfCalendar`), by business criterion (`overlappingCalendarEntries`, on a `TimeSpan`). Hibernate implementations use HQL and return a single result or a list (p. 414-415).

`nextIdentity()` belongs to the repository (p. 410): it is what knows how to generate a unique identifier — here an uppercase `UUID` (p. 415), sometimes a MongoDB `ObjectId` (p. 427).

### Exceptions

Hibernate exceptions must not leak — "we want to insulate clients from all such details, including exceptions" (p. 413):

```java
try { this.session().saveOrUpdate(aCalendarEntry); }
catch (ConstraintViolationException e) {
    throw new IllegalStateException("CalendarEntry is not unique.", e);
}
```

### The one-to-one case

`User` contains a `Person` one-to-one. Hibernate does not cascade deletion: `Person` must be deleted **then** `User`, otherwise the `Person` row is orphaned (p. 413-414). Vernon accepts this painful mapping, implemented deliberately, and generally recommends "a constrained singular many-to-one unidirectional association" (p. 414). He refuses *ORM life cycle events* for cascading: "I am a strong opponent of Aggregate-managed persistence" (p. 414). Persistence belongs to the repository, not the aggregate.

---

## 9. Persistence-oriented repository (p. 418-430)

### Why switch

Three triggers (p. 418):

1. The mechanism does not detect changes — in-memory data fabric, key-value NoSQL. `save()` is needed on each creation **and** each modification.
2. A change of mechanism is planned. Moving from an ORM to a key-value store would require rewriting the whole application layer to insert `save()` calls; better design a flexible interface right away.
3. The reverse trade-off: with an ORM, one risks **omitting** necessary `save()` calls, and discovering it only after the disappearance of the `Unit of Work` (p. 418).

The price of flexibility is explicit: a persistence-oriented interface exposes `save`, hence persistence, hence part of the collection lie collapses.

### Coherence

`ProductRepository` gains `save` / `saveAll` (p. 420). The `CoherenceProductRepository` implementation obtains a `NamedCache` per tenant, with a three-level namespace — `agilepm` (context), `Product` (aggregate), `TenantId` (tenant) (p. 421-422); `save()` does a `put(key, product)` and `saveAll()` groups into a local `HashMap` then a single `putAll()`, because each `put()` is a network request (p. 424); `removeAll()` loops over `remove()`, for lack of bulk deletion in `java.util.Map`, which can leave the collection partially deleted on failure (p. 424); and `allProductsOfTenant()` has **no query** to formulate, the cache already being partitioned by tenant (p. 425).

Fundamental warning: a data fabric introduces **distribution** into the system, hence serialization as a new design force (p. 419). Standard Java serialization is costly in bytes and slow; it also limits clients to Java. A format like POF avoids both defects (p. 419-420).

### MongoDB

Four needs (p. 425-426): a BSON serializer, an identity generated by MongoDB, a reference to the node/cluster, a collection per aggregate type.

`MongoProductRepository` extends `MongoRepository<Product>` and delegates to `BSONSerializer` (p. 426). Two interesting choices:

- **Direct field access**, without JavaBean getters/setters — which avoids pushing toward an *Anemic Domain Model* (p. 426).
- **Lazy migration**: a renamed field (`description` → `summary`) is resolved by an overrides table on deserialization; documents never read again keep the old name (p. 427). It is an accepted compromise, not a complete migration.

Identity is an `ObjectId` converted to `ProductId`, then remapped to the `_id` key on serialization (p. 427-428). The collection is named `product` + tenant identity, in the `agilepm` database (p. 429).

---

## 10. Additional behavior: `size`, parts, *use case optimal query* (p. 430-432)

Three legitimate additions, with clear limits.

### `size()`

Counting aggregates is a common need. Rather than `count()`, Vernon advises `size()`, which imitates `java.util.Collection` (p. 431) — a trivial method returning an integer.

### Queries on internal parts

One may want to query the internal elements of an aggregate without loading the root — useful when the internal collection is large (p. 431) — but "You wouldn't design a Repository to provide access to parts that the Aggregate Root would not otherwise allow access to" (p. 431). Therefore: only what the root already lets through, never as a convenience shortcut, and only for a performance problem where traversal would be a bottleneck. "Use with caution" (p. 432).

### *Use case optimal query*

A use case can compose pieces from several aggregates for a screen. Rather than loading N aggregates and assembling them, you query persistence and populate a dedicated **value object** (p. 432). A repository returning a value object is not incongruous: `size()` already returns an integer.

The alarm signal is statistical: many of these finders across several repositories —

> "Repository masks Aggregate mis-design" (p. 432)

Either aggregate boundaries are poorly judged, or CQRS is needed (p. 432).

---

## 11. Transactions: where they live (p. 432-437)

### The rule

> "The domain model and its encompassing Domain Layer is never the correct place to manage transactions." (p. 432)

Reason: model operations are too fine to carry a transaction, and the model must not know that a transaction exists (p. 432-433).

### The place

The **application** layer, via a Facade per large group of use cases, with coarse methods — one per flow (p. 433). The facade opens the transaction, acts as client of the model, commits; on exception, rolls back (p. 433). Declarative or explicit, the logical scheme is the same.

The critical wiring point: repository implementations must share the **same** `Session` / `Unit of Work` as the transaction opened by the application (p. 434). Otherwise domain changes are neither committed nor rolled back together. Spring does this by injection and `ThreadLocal` (`SpringHibernateSessionProvider`, p. 435-436); the same principles hold for TopLink and JPA (p. 437).

### The warning

> "what works well in development and test can fail severely in production because of concurrency issues" (p. 437)

The sin is not using a multi-aggregate transaction: it is **validating it because it passes in tests**. A single-threaded test proves nothing about consistency boundaries. If one starts committing several aggregates together "because it works", one must return to aggregate design.

Note: for Coherence and many NoSQL stores, transaction management is absent or non-ACID; this warning does not apply as is (p. 432, note 5).

---

## 12. Type hierarchies (p. 437-440)

Vernon distinguishes two uses of inheritance and addresses only one: the **Layer Supertype** for the whole model (common state and behavior) remains out of scope (p. 438, note 7); only the **business hierarchy** of a few interchangeable types, with polymorphism, counts.

For a hierarchy `ServiceProvider` → `WarbleServiceProvider`, `WonkleServiceProvider`, a **single repository** is consistent with Liskov substitution: the client handles `serviceProviderRepository.providerOf(id).scheduleService(...)` without knowing the subclass (p. 438).

But the pattern degrades quickly:

- Finders return the **superclass**. If they are specialized by type, the client must know which identifier leads to which class — otherwise `ClassCastException` (p. 438-439).
- Encoding the type in identity (discriminator) moves resolution to the client and couples it to distinct operations: `if (id.identifiesWarble()) ... else if (id.identifiesWonkle()) ...` (p. 439). If this is the norm rather than the exception, it is a code smell.
- Trade-off: **few** subclasses → separate repositories; **many** genuinely interchangeable → shared repository (p. 439).
- Better outcome: a **Standard Type** carried as an aggregate property, not in identity, with a `scheduleService()` that dispatches internally (p. 439-440). The type can itself be a State. An alternative: role interfaces (`SchedulableService`) implemented by several aggregates (p. 440).

The lesson is the same as for the hierarchy factory (p. 391): inheritance is a commitment, and the repository reveals its cost on the client side.

---

## 13. Repository vs DAO — the distinction Vernon states (p. 440-441)

The starting point is a refutation: an ORM is also an abstraction over persistence, and yet —

> "an object-relational mapping tool also provides an abstraction over a persistence mechanism, but it is neither a Repository nor a DAO" (p. 440)

So "abstraction over persistence" is not enough to define the pattern. One must look at **what the interface expresses**.

The difference comes down to one sentence:

> "a DAO is expressed in terms of database tables, providing CRUD interfaces to them" (p. 441)

The repository, for its part, is expressed in terms of **aggregates** and behaves like a **collection of objects**. The contrast, line by line:

| | DAO | Repository |
|---|---|---|
| Unit of the interface | Table, row, column | Aggregate, root |
| Vocabulary | CRUD (`create`, `read`, `update`, `delete`) | Collection (`add`, `remove`, `find`) or persistence (`save`) |
| Granularity | Fine, can reach the parts of an aggregate | Coarse, one root at a time |
| Associated patterns (Fowler) | Table Module, Table Data Gateway, Active Record — rather Transaction Script | Repository, Data Mapper — rather rich domain |
| Effect on the model | Risk of anemia, logic migrating into queries | Keeps the model as a model |

Vernon draws a practical consequence: a DAO allows fine CRUD on what should be internal to an aggregate, and that is precisely what must be avoided — "you want the Aggregate itself to manage its business logic and other internals and keep everyone else out" (p. 441).

On stored procedures, he is nuanced: a data grid Function/Entry Processor written in Java, in the Ubiquitous Language, is not disruptive — only the execution location changes; prolific use of stored procedures is, because the language is poorly understood by the team and the code is "safely" hidden — the opposite of DDD's goal (p. 441).

Operational conclusion:

> "design your Repositories with a collection orientation rather than a data access orientation" (p. 441)

That is: start from the model and its aggregates, not from tables. A persistence-oriented repository remains a repository if it exposes aggregates, not rows.

---

## 14. Testing a repository (p. 441-447)

Two different tests, two different strategies (p. 441-442):

| What is tested | Implementation to use |
|---|---|
| The repository itself (mapping, finders) | The production implementation, obligatorily |
| The client code using the repository | Production **or** in-memory |

"For the first kind of test you must use the full production-quality implementations. Otherwise you won't know if your production code will work" (p. 442).

### Testing the production implementation

The Coherence test (p. 442-443):

- `setUp()` creates the repository and a dummy `TenantId`;
- `tearDown()` deletes **all** products from the cache — critical step: without it, instances persist between tests and falsify counts (p. 443);
- a test saves a product, reads it back via `productOfId`, and compares tenant, identifier, name, description;
- a test saves three products via `saveAll`, reads them back one by one, then checks that `allProductsOfTenant` returns three (p. 443-445). A returned collection is never `null`, even when empty.

### Testing with an in-memory implementation

When infrastructure is slow, unavailable, or the schema does not exist yet (p. 445). The principle is simple: a `HashMap` with global identity as key, the aggregate as value. `InMemoryProductRepository` does that in a few lines (p. 445-446).

The only non-trivial case is the finder by identity: after `get(productId)`, you must check that the product's `TenantId` matches the requested tenant, otherwise return `null` (p. 446). It is the reminder that multi-tenancy is part of the contract, not only of storage.

The in-memory test is an almost identical copy of the Coherence test: only the `setUp()` line changes (p. 447). It is a sign of a good interface — the client test does not depend on the mechanism.

Two advanced uses: **complex finders**, pre-populating the repository in `setUp()` with the instances that will satisfy the search and making the finder return exactly those instances; and **counting `save()` calls**, implementing `save()` as an invocation counter, then checking after the test that the client saved the required number of times (p. 447). It is a direct way to test the exhaustiveness of `save()` calls in a persistence-oriented interface — and it answers the omission risk flagged on p. 418.

---

## 15. Table — Repository: what it does / does not do

| Does | Page | Does not | Page |
|---|---|---|---|
| Gives the illusion of an in-memory collection of aggregates | p. 401 | Expose storage, SQL, or mapping | p. 402 |
| Adds, removes, finds by identity | p. 403-404 | Add the same aggregate twice (`Set` semantics) | p. 404 |
| Tracks modifications without `save` (collection-oriented) | p. 404 | Require `save` unless the mechanism tracks nothing (persistence-oriented) | p. 418 |
| Requires `save()` on each creation and modification (persistence-oriented) | p. 418 | Guess changes when the store does not track them | p. 418 |
| Generates an identifier via `nextIdentity()` | p. 410 | Let the client manufacture the identity of a persisted aggregate | p. 410 |
| Returns fully instantiated aggregates | p. 401 | Return internal parts that the root forbids | p. 431 |
| May return a value object (`size()`, *use case optimal query*) | p. 431-432 | Become a view assembler with multiple finders | p. 432 |
| Shares a repository for interchangeable types (LSP) | p. 438 | Impose one repository per subclass when interchange is real | p. 439 |
| Fits into a transaction opened by the application | p. 434 | Manage the transaction itself | p. 432 |

---

## 16. Table — Persistence warnings

| Warning | Consequence | Page |
|---|---|---|
| Creating an aggregate without adding it to the repository | The instance is garbage-collected, never persisted | p. 393 |
| `add()` returning `boolean` | `true` does not guarantee commit; `void` is more honest | p. 408 |
| `addAll`/`removeAll` as policy | The rule is not applicative: a client can loop on `add()` | p. 408 |
| Physical deletion when deletion is forbidden | Loss of referential, historical, or legal data | p. 409 |
| Bidirectional one-to-one without explicit cascade | Orphan internal row in the database | p. 413-414 |
| Cascading by *ORM life cycle events* | Persistence driven by the aggregate; practice Vernon refuses | p. 414 |
| Data fabric without compact serialization | Byte cost, slowness, clients limited to Java | p. 419-420 |
| `removeAll` on Coherence on failure | Partial deletion of the collection | p. 424 |
| BSON field migration never reread | Documents never rewritten keep the old field name | p. 427 |
| Finder specialized by subclass | `ClassCastException` or empty-result finder | p. 438-439 |
| Type encoded in identity | The client resolves the type and couples to distinct operations | p. 439 |
| High number of *use case optimal queries* | "Repository masks Aggregate mis-design"; consider CQRS | p. 432 |
| Finder on internal parts by convenience | Violation of the aggregate contract | p. 431 |
| Business logic in a stored procedure | Code outside the Ubiquitous Language and outside the team's view | p. 441 |
| Multi-aggregate transaction validated in tests | Severe failure in production under concurrency | p. 437 |

---

## Warning signals

- An aggregate created by `new` directly in the application layer, with a `TenantId` provided by hand.
- A public aggregate constructor when a factory on the root exists.
- A factory returning an aggregate without anyone adding it to the repository.
- A root factory called in a loop, without caching the root: one load per element.
- A repository with `save()` **and** an interface claiming to be a "collection": the lie is no longer held.
- A `save()` after every setter, or a `save()` in a loop over different aggregates.
- A `boolean` returned by `add()`, or an `Optional` masking the absence of commit.
- A repository method returning an entity **internal** to an aggregate.
- A finder `warbleOf(id)` / `wonkleOf(id)`: the hierarchy leaks into the interface.
- A `count()` on each repository, or finders "for the screen" scattered around.
- A transaction opened in an aggregate, an `@Transactional` on an entity, a `commit()` in a domain.
- A repository test that does not clean the store between runs: counts become false.
- An in-memory implementation that does not check the tenant in `productOfId()`.

## What the book forbids

- **Managing transactions in the domain.** "The domain model and its encompassing Domain Layer is never the correct place to manage transactions" (p. 432). The transaction belongs to the application facade.
- **A repository for anything other than an aggregate.** "Strictly speaking, only Aggregates have Repositories" (p. 402). Internal entities are reached by traversal.
- **Exposing an aggregate's internal parts through the repository.** If the root does not allow them by navigation, the repository must not allow them (p. 431).
- **Letting an aggregate drive its persistence.** "DDD experts avoid Aggregate-managed persistence as a rule of thumb" (p. 414). No cascade through ORM life-cycle events.
- **Accepting the same aggregate twice in a collection-oriented repository.** Semantics are those of a `Set`: the second addition is a no-op (p. 404).
- **"Re-saving" a modified object already held by a collection-oriented repository.** It is the mechanism that tracks changes (p. 404).
- **Exposing persistence framework exceptions.** They are translated at the repository boundary (p. 413).
- **Doing fine CRUD on the parts of an aggregate.** It is the DAO's own, and is to be avoided in a rich model (p. 441).
- **Putting business logic in a stored procedure** when no non-functional requirement imposes it (p. 441).
- **Validating a multi-aggregate transaction boundary on the sole faith of a test.** The test does not reproduce production concurrency (p. 437).

What the book does not forbid, and which must be read as a nuance: a persistence-oriented repository remains legitimate; a repository may return a value object; a data grid function executed in the store is not a betrayal; and if the context does not use aggregates, one can do without repositories (p. 402, 418, 431-432, 441).
