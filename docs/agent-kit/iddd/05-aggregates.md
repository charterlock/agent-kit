# Chapter 10 — Aggregates (p. 347-388)

An aggregate is not a graph of objects gathered under a common parent. It is a **transactional consistency boundary**: everything it contains must be consistent at commit, nothing outside is. Evans set the boundary and the unit of transaction; Vernon draws four rules of thumb from it, a deciding criterion — "whose job is consistency?" — four documented reasons to depart from them, and a method to quantify the cost of an aggregate. The chapter is a textbook case: a team gets it wrong, pays for the error in commit failures, then redoes the model. "Of all the tactical advice in DDD, this pattern is one of the least understood" (p. 347).

> Extraction note: page 388 (*Wrap-Up*) is present in the reference file and summarized at the end of the file; nothing is missing.

---

## 1. The failure of the large-cluster aggregate (p. 348-351)

**Context.** ProjectOvation, Agile Project Management context, Scrum model, multi-tenant SaaS application (p. 348). The team knows Scrum, not DDD. The chapter immediately announces the two symmetrical errors: designing for **composition convenience** and making aggregates too big, or stripping them down to the point of **no longer protecting the real invariants** (p. 348).

**The faulty reasoning.** Five sentences of the common language describe the domain (p. 348-349). The first — "Products have backlog items, releases, and sprints" — is read as a composition. The verb "have" becomes a transaction boundary. Four consistency rules are added to the specification (p. 349):

- a backlog item committed to a sprint can no longer be deleted;
- a sprint carrying committed backlog items can no longer be deleted;
- a release carrying scheduled backlog items can no longer be deleted;
- a backlog item scheduled for a release can no longer be deleted.

**The model produced.** `Product` becomes a root with three collections: `BacklogItem`, `Release`, `Sprint` (p. 349-350). The interface protects all parts from accidental deletion. The intention is good; the mechanism is wrong.

**The failure.** Optimistic concurrency makes commits fail (p. 350):

1. Bill and Joe read the same `Product` at version 1.
2. Bill schedules a `BacklogItem`; the version goes to 2.
3. Joe schedules a `Release` and his commit fails: he was working on version 1.

**Diagnosis.** "Nothing in scheduling a backlog item should logically interfere with scheduling a release" (p. 351). The boundary was built on **false invariants**, "artificial constraints imposed by developers", and not on business rules (p. 351). There are other ways to prevent abusive deletion without being arbitrarily restrictive (p. 351).

| Team belief | What the book answers | Page |
|---|---|---|
| "Products have" implies a composition | a word of the language does not found a transaction boundary | 349 |
| Forbidding deletion requires putting everything in an aggregate | other mechanisms exist, without arbitrary restriction | 351 |
| The persistence mechanism handles atomic commits, hence consistency | it is the central misunderstanding that made the team regress | 348 |

---

## 2. Splitting into multiple aggregates (p. 351-353)

Four distinct aggregates replace the cluster: `Product`, `BacklogItem`, `Release`, `Sprint`. Dependencies are **inferred** through a common `ProductId`, identity of the parent assumed for the other three (p. 351).

**The contract changes.** With the big aggregate, `planBacklogItem`, `scheduleRelease`, and `scheduleSprint` were CQS commands: they modified the internal collection and returned `void`. With four aggregates, they honor a CQS query contract and **act as FACTORIES**: each creates an aggregate and returns its reference (p. 352).

**The transaction changes.** The transactional application service loads `Product`, calls the command, then adds the new aggregate to its own repository (p. 353). "We solved the transaction problem by making it disappear through the model" (p. 353).

| Aspect | Single aggregate | Four aggregates | Page |
|---|---|---|---|
| `planBacklogItem` contract | command, `void` return | query, return of the new aggregate | 352 |
| Write | the root adds to its collection | the service adds to the repository | 353 |
| Concurrency | a single `Product` version for all | independent versions | 350, 353 |
| Client convenience | direct traversal | two objects to handle, an explicit write | 353 |

**The price.** The split is less convenient for the client (p. 353). The temptation is then to disable Hibernate's optimistic lock (`optimistic-lock = false`) to remove the domino effect. It solves nothing: collections grow without bound and the aggregate "could get out of hand" (p. 353).

---

## 3. The four rules

Vernon states them in the order in which they are corrected: the true invariant, small size, reference by identity, eventual consistency outside the boundary.

### 3.1 Rule 1 — Model True Invariants in Consistency Boundaries (p. 353-355)

- **Invariant**: "a business rule that must always be consistent" (p. 353).
- **Two consistencies**: transactional (immediate, atomic) and eventual. When the book speaks of an invariant, it speaks of the first (p. 353-354).
- **Minimal test**: if `c = a + b`, then with `a = 2` and `b = 3`, `c` must equal 5. The boundary surrounds `a`, `b`, and `c` (p. 354).
- **Operational definition**: "the consistency boundary asserts that everything inside adheres to the rules, whatever operations are performed" (p. 354). Consistency outside is unrelated to the aggregate.
- **Equation to remember**: "Aggregate is synonymous with transactional consistency boundary" (p. 354).
- **One aggregate per transaction**: "a well-designed Bounded Context modifies only a single aggregate instance per transaction, in all cases" (p. 354). It is a rule of thumb, but it "goes to the heart of why aggregates exist" (p. 354).
- **No analysis without transaction**: "one cannot reason correctly about aggregate design without applying transactional analysis" (p. 354).
- **Consequence on the UI**: each user request must execute a command on a single aggregate; a request that wants to do too much forces modification of several instances (p. 355).
- **Formula**: "aggregates are first consistency boundaries, not the product of a desire to draw object graphs" (p. 355).

**Whiteboard exercise (p. 355)**: list the "large cluster" aggregates; note for each why it is large and which problems its size poses; list the aggregates modified in the same transaction as others; note whether true or false invariants produced those boundaries.

### 3.2 Rule 2 — Design Small Aggregates (p. 355-358)

Even if **all** commits succeeded, a large cluster limits performance and scalability (p. 355). The canonical scenario: adding a single backlog item to a product several years old, already containing thousands. With lazy loading, thousands of objects are still loaded into memory for one addition (p. 355-356). Without lazy loading, it is worse. Scheduling an item for a release additionally loads all releases or all sprints (p. 356).

"Do not be fooled by `0..*`": the number of associations is almost never zero and it grows (p. 356).

> "This large-cluster aggregate will never be performant or scalable. It will more likely become a nightmare leading to failure." (p. 356)

**What "small" means.** Neither "identity + one attribute" (caricature), nor an arbitrary minimum: the root, a minimal number of attributes and VALUE-typed properties. "The right minimum is everything necessary, and nothing more" (p. 357).

**What is necessary.** What must stay consistent with the rest, **even if business experts do not state it as a rule**. Example: `name` and `description` of `Product` cannot be inconsistent; it is an implicit invariant (p. 357).

**VALUE rather than ENTITY inside.** Ask the question: must the part change over time, or can it be entirely replaced? If it is replaceable, it is a VALUE (p. 357). Advantages: serialized with the root, no separate storage or join, smaller objects, safer, easier to test; immutability facilitates proof of correctness (p. 357). An internal VALUE does not make the aggregate immutable: the root mutates when it replaces the value (p. 357).

**Order of magnitude.** Niclas Hedhman reports about **70%** of aggregates reduced to a root with VALUE properties; the remaining 30% fit into two or three entities in total (p. 357). It is not a distribution law, only an indication that a high proportion of aggregates can be limited to the root (p. 357).

**Evans's exception.** The purchase order with an approval limit and lines is cited as a case where several entities are justified (p. 358). "Most of the time, business model invariants are simpler to manage than that example" (p. 358). Entities or a collection should be added only when a real consistency rule requires it, and size should continue to be pushed down (p. 358).

**Transactional benefit.** Small aggregates are "biased toward transactional success": conflicts that prevent a commit are rare, so the system is more usable (p. 358).

| Cost of a large aggregate | Mechanism | Page |
|---|---|---|
| Loading | adding an element loads thousands of objects | 355-356 |
| Memory | several collections loaded for one operation | 356 |
| Contention | each write conflicts with all others on the same version | 350-351 |
| Growth | `0..*` does not mean "rarely populated" | 356 |

### 3.3 Rule 3 — Reference Other Aggregates by Identity (p. 359-364)

The pattern's motivation is not to allow deep traversal of the graph (p. 359). Evans allows an aggregate to hold a reference to the **root** of another; this does not place the referenced aggregate inside the referrer's boundary. "The reference does not form a single aggregate whole. There are always two (or more)" (p. 360).

**Three implications** (p. 360-361):

1. The referrer and the referenced must not be modified in the same transaction; only one or the other.
2. Modifying several instances in one transaction is a "strong sign" that boundaries are wrong — often a missing concept of the common language, "waving its hands and shouting".
3. If applying point 2 leads to a large-cluster aggregate, it is probably because eventual consistency is needed.

**The rule.** "Prefer references to external aggregates only by their global identity, never by a direct object reference (or 'pointer')" (p. 361). In code, `private Product product` becomes `private ProductId productId` (p. 362).

**Mechanical effect.** Inferred references are never eagerly loaded: the aggregate is smaller, loads faster, consumes less memory, and weighs less on allocation and garbage collection (p. 362).

**Navigation.** Three ways, in this order of preference (p. 362-363):

| Way | Description | Verdict |
|---|---|---|
| Disconnected Domain Model | a Repository called from inside the aggregate | disguised lazy loading, "generally less favorable" (p. 362, 387) |
| Resolution before the call | the application service loads dependencies then passes them to the command | recommended (p. 362) |
| Domain Service passed to the command | double dispatch for very complex resolutions | possible, but to be distinguished from permanent injection (p. 363, 387) |

"Referencing several aggregates in a query does not give the right to modify two or more" (p. 363).

**Read-side price.** UI views may require several repositories, theta joins, or CQRS; if that is not possible, a balance must be found between inferred reference and direct reference (p. 363).

**Scalability.** Because state is referenced by identity, it can be continuously repartitioned — the "almost infinite scalability" described by Pat Helland (p. 363-364). Distributed contexts associate "from afar" through Domain Events carrying identities; distributed transactions are not atomic (p. 364).

### 3.4 Rule 4 — Use Eventual Consistency Outside the Boundary (p. 364-366)

Vernon quotes the Evans sentence he considers most neglected: "any rule that crosses AGGREGATES will not necessarily be up to date at all times"; event processing, batch, or other mechanisms resolve dependencies within a given delay (p. 364, citing Evans p. 128).

**When to apply it.** As soon as a command on an aggregate requires rules to be executed on one or more other aggregates (p. 364).

**The argument to make to developers.** Business experts are often more comfortable with delay than developers, "steeped in an atomic-change mindset". They accept delays of a few seconds, minutes, hours, or days (p. 364-365).

**The mechanism.** The command method publishes a Domain Event; one or more asynchronous subscribers receive it, each loads the corresponding aggregate and executes behavior, **each in its own transaction**, only one aggregate modified (p. 365).

**On failure.** Without acknowledgment, the message is redelivered: new transaction, new attempt, until consistency or a limit. On complete failure, compensation or notification for intervention is needed (p. 365). The book suggests capped exponential back-off (starting at 1 s, doubling up to a 32 s cap) (p. 365, note 6).

**Example.** `BacklogItemCommitted` makes it possible to create later a `CommittedBacklogItem` on the `Sprint` side, with an order of its own within the sprint, distinct from that of `Product` and `Release` (p. 366).

---

## 4. Table of the four rules

| # | Rule | What it forbids | What it allows | Page |
|---|---|---|---|---|
| R1 | **Model True Invariants in Consistency Boundaries** | Grouping by composition or by a word of the language; placing several aggregates in one transaction | Guaranteeing all invariants in a single transaction; naming the boundary by the business rule | 353-354 |
| R2 | **Design Small Aggregates** | Making the root carry unbounded collections; confusing "small" with "identity + one attribute" | Root + minimal attributes + VALUE properties; adding entities only on a true invariant | 355-357 |
| R3 | **Reference Other Aggregates by Identity** | Holding an object pointer to another aggregate; believing the reference merges boundaries; modifying both in one transaction | Reference by global identity; resolving dependencies before the call; distribution and repartitioning | 359-362 |
| R4 | **Use Eventual Consistency Outside the Boundary** | Requiring immediate consistency for a rule crossing several aggregates | Domain Events, asynchronous subscribers, recovery on failure, delay accepted by experts | 364-365 |

---

## 5. Whose job is consistency? (p. 366-367)

The "transactional or eventual" debate is often decided by technical preference: classicists lean transactional, CQRS practitioners lean eventual. "Neither of these tendencies gives a domain-clean answer, only a technical preference" (p. 366).

**Evans's criterion, reported by Vernon**: ask whether it is the work of the user executing the use case to make the data consistent.

- If yes → transactional, "but only while respecting the other aggregate rules" (p. 367).
- If it is the work of another user or of the system → eventual (p. 367).

This criterion "exposes the true invariants of the system: those that must be maintained transactionally" (p. 367). It is a model reasoning, not an infrastructure one.

**Corollary on use cases.** A use case that modifies several aggregates in one transaction must be received with skepticism (p. 358). It may reveal a missed invariant, to the point of giving birth to a new concept — but if that concept leads to a large cluster, one must return to eventual consistency (p. 359). The use case may need to be rewritten to specify "eventual consistency and the acceptable update delay" (p. 359). A user goal is not synonymous with a transaction (p. 358, note 5).

---

## 6. The four reasons to break a rule (p. 367-370)

"An experienced DDD practitioner may decide to persist changes to several aggregates in one transaction, but only with a good reason" (p. 367). Four reasons are documented.

| Reason | When it is legitimate | What degrades | Page |
|---|---|---|---|
| **1. Interface convenience** | Creating a batch of aggregates whose batch creation is semantically identical to successive creations; each aggregate keeps its invariants | Nothing on invariants; the transaction lengthens and creations are coupled in time | 367-368 |
| **2. No technical mechanism** | No messaging, no timer, no background thread, and no way to change the model | Performance and scalability; risk of falling back to a large cluster; possible contention, mitigated by user-aggregate affinity | 368-369 |
| **3. Global transactions** | Enterprise policy or legacy imposing two-phase commit, impossible to challenge in the short term | Scalability: the system "will probably never scale" as it could | 369 |
| **4. Query performance** | The repository is too slow and a direct object reference facilitates reading; size/performance trade-off is weighed | Aggregate size and overall performance; it is a balance, not an acquired right | 369-370 |

**Nuance on reason 2 — user-aggregate affinity.** If workflows mean a single user concentrates on a set of aggregates at a given moment, modifying several aggregates in one transaction is more defensible: it reduces collisions and invariant violations (p. 369). Each aggregate remains protected by its optimistic concurrency, and a rare conflict is easily recovered (p. 369).

**Nuance on reason 3.** Even under global transactions, nothing requires modifying several aggregates **in the local context**: contention can be avoided in the Core Domain and rules obeyed "as much as possible" (p. 369).

**Framework reminder.** "We are certainly not looking for excuses to break the rules of thumb. In the long term, respecting them benefits projects" (p. 370).

---

## 7. Case study: the true `BacklogItem` / `Task` invariant (p. 370-380)

### 7.1 Returning to the deep model (p. 370-372)

After the split, `BacklogItem` stands alone, with a collection of `Task`s inside. All external associations are inferred: `ProductId`, `ReleaseId`, `SprintId` (p. 370). A concern remains: the `story` attribute can weigh thousands of bytes (p. 370).

The common language then states the invariant (p. 371):

- when progress is made on a task, the member estimates the remaining hours;
- when a task's estimate reaches zero, the backlog item checks all its tasks; if no hours remain, its status automatically changes to *done*;
- if an hour or more remains and the status is already *done*, the status automatically regresses.

The backlog item's status therefore depends entirely on the total remaining hours of its tasks. "It seems that figure 10.7 does state the right consistency boundary" (p. 372).

### 7.2 Estimating cost before deciding (p. 372-375)

The book quantifies the aggregate with a "back of the envelope" (BOTE) calculation, before any decision (p. 372).

| Assumption | Value retained | Page |
|---|---|---|
| Sprint duration | 12 days (range 10-15) | 372 |
| Hours per task | 12 | 372 |
| Re-estimations per task | 12, one per day | 372 |
| Tasks per backlog item | 12 | 373 |
| Objects collected in total | 144 (12 × 12) | 373 |
| Objects loaded in the worst case, with lazy loading | 25 (1 backlog item + 12 tasks + 12 logs) | 375 |

**The calculation is not enough: usage scenarios are needed** (p. 373-374):

| Scenario | Contention? | Root modification? | Page |
|---|---|---|---|
| Task creation in sprint planning | yes if two members add at the same time | yes | 373 |
| Daily re-estimation | no: a single member per task | no | 374 |
| Last estimate at zero | no | yes: status transition | 374 |

Each entity type carries its own optimistic concurrency version; the status invariant is managed on the root, whose version is incremented only on a status change (p. 373). Task changes are therefore independent. The book notes that the analysis would need redoing with document storage, where the root is modified on each part change (p. 373).

**Memory.** Estimates are logged by date as VALUE OBJECTS; a re-estimation the same day replaces the previous one (p. 374). With lazy loading, a maximum of 25 objects fits in memory, and this maximum is reached only on the last day of the sprint. "That is not much; it is a small aggregate" (p. 375). Remaining cost: two lazy loads (tasks, then logs), to be measured (p. 375). Moving to story points reduces logs to one per task and almost removes the memory overhead (p. 375).

**Verdict.** Performance tests are "inconclusive": too many variables to decide (p. 375).

### 7.3 The alternative: `Task` as a separate aggregate (p. 376-378)

The split removes 12 composition objects and eliminates part of the lazy loading; it even allows eagerly loading logs (p. 376). In return, the status invariant can no longer be transactional: the developers agree never to modify `Task` and `BacklogItem` in the same transaction, then ask the business experts. They accept a delay between the last estimate at zero and the transition to *done* (p. 376).

**Implementation.** `Task` publishes a `TaskHoursRemainingEstimated` event (date, tenant, backlog item, task, remaining hours). A subscriber delegates to a Domain Service that reloads `BacklogItem`, retrieves `Task`s, and executes `estimateTaskHoursRemaining()` (p. 376-377). Optimization: ask the repository for the **sum** of hours in the database rather than loading all tasks — 143 times out of 144, full loading is unnecessary (p. 377).

**The UI price.** The status may be outdated. Putting logic in the view would be a SMART UI anti-pattern. Ajax polling is massively redundant (143 unchanged requests out of 144). Comet is a new technology for the team. The simplest solution: a visual marker "status uncertain", or displaying status on the next render (p. 377-378).

### 7.4 The deciding question and the decision (p. 378-380)

"Whose job is it to make status consistent with remaining hours?" (p. 378). If another actor — product owner, continuous integration — validates completion, then neither transactional nor eventual is needed: `Task` can be detached. If the team members cause the transition, tasks must remain composed in the backlog item. "There is no clear answer here either, which probably indicates that it should be an application preference" (p. 378).

**Modeling consequence.** Keeping tasks in the backlog item solves the consistency problem and supports both modes, automatic and manual (p. 379). The exercise brings out a missing concept: a **workflow preference** configurable per team (p. 379).

**Decision.** The team does not detach `Task`: the aggregate remains small (25 objects, 50 at worst), the risk of leaving the invariant unprotected is real, and the split remains "in the back pocket" (p. 379-380). A discovery session of this kind costs 30 to 60 minutes (p. 380).

---

## 8. Implementation (p. 380-387)

### 8.1 A root with a unique identity (p. 380-382)

Only one entity is the root. `Product` extends `ConcurrencySafeEntity`, a *Layer Supertype* managing surrogate identity and the optimistic concurrency version (p. 380). The root carries a **global** identity modeled as a VALUE: `ProductId`, distinct from surrogate identity (p. 381). `ProductRepository.nextIdentity()` generates a UUID; the application service instantiates `Product` with that identity then persists it (p. 381-382).

### 8.2 Favoring VALUE parts (p. 382)

"Choose to model an aggregate part as a VALUE OBJECT rather than as an ENTITY whenever possible" (p. 382). Criterion: a part **entirely replaceable**, if replacement is cheap in model or infrastructure (p. 382).

The final `Product` has two simple attributes (`name`, `description`) and three VALUE properties: `productId`, `tenantId`, `productDiscussion` (p. 382). `TenantId` is a stable identity, and `Tenant` belongs to another Bounded Context: reference by identity mandatory. `ProductDiscussion` is a VALUE with eventual consistency, created in the Collaboration Context (p. 382).

`ProductBacklogItem` remains an ENTITY for an infrastructural reason: Hibernate requires modeling a collection of VALUES as entities in the database, and a reordering could delete then recreate a large number of elements (p. 382). With key-value storage, the part could become a VALUE (p. 382).

### 8.3 Law of Demeter and Tell, Don't Ask (p. 382-384)

| Principle | Navigation into parts | Modification | Scope |
|---|---|---|---|
| **Law of Demeter** | forbidden beyond the root: a client must not reach an internal part to command something of it | carried by the root's surface | "much more restrictive" (p. 384) |
| **Tell, Don't Ask** | allowed, but for querying only | reserved for the aggregate, never the client | "more broadly applicable" (p. 384) |

The Law of Demeter allows a method to call only: (1) itself, (2) its parameters, (3) objects it instantiates, (4) parts it directly contains (p. 383).

Application: `Product.reorderFrom()` delegates to each `ProductBacklogItem.reorderFrom()`, declared `protected`. The client can read the collection through `backlogItems()`, but cannot execute the reordering command: "clients can never execute commands modifying the state of `ProductBacklogItem` instances" (p. 384). The root limits knowledge of its structure, is better tested, and better maintained (p. 384).

### 8.4 Optimistic concurrency: where to put the version (p. 385-387)

| Location | Advantage | Problem | Page |
|---|---|---|---|
| Root alone, incremented on each internal command | maximum protection of the whole boundary | Hibernate does not see part modification; manual increment dirties the root even without effect and introduces infrastructure into the model | 385 |
| Each ENTITY part carries its version | no useless root version; the last commit fails | does not protect an invariant carried by the root | 386 |
| A legitimate root property modified by the part | automatic increment through mapping | requires a real business effect (e.g. status change) | 386 |
| Aggregate persisted as a single value | the root is always the single conflict-detection object | depends on the store (MongoDB, Riak, Coherence, GemFire) | 387 |

Two named dead ends: dirtying the root by hand "always, even when reordering has no effect" (p. 385); going through persistence hooks, which require bidirectional associations — which Evans discourages, especially when they exist only for an infrastructural concern (p. 386).

**Splitting signal.** When modifying the root becomes very difficult and costly, "that may be a strong indication that the aggregate should be reduced to a root containing only simple attributes and VALUE properties" (p. 386). In that case, the root is always modified when a part changes.

### 8.5 Avoiding dependency injection (p. 387)

"Injecting a Repository or Domain Service into an aggregate should generally be considered harmful" (p. 387). The motivation is to find a dependent object from inside; the right practice is to resolve it **before** calling the command and pass it as parameter (p. 387).

Two arguments: the Disconnected Domain Model is "generally less favorable" (p. 387); in a high-traffic domain, each injected reference weighs on memory and the garbage collector (p. 387).

Scope is limited: injection remains "entirely appropriate" elsewhere, notably for injecting Repository and Domain Service into **application services** (p. 387).

### 8.6 Chapter Wrap-Up (p. 388)

The conclusion is a consistency test for the whole chapter: if the rules are held, you get **consistency where it is needed**, **performant and scalable** systems, and a model capturing the common language. The six takeaways, in the chapter's order:

1. The **negative consequences** of large-cluster aggregates, lived before being corrected (p. 348-351).
2. Modeling the **true invariants** in a consistency boundary (p. 351-353).
3. The **benefits of small aggregates** (p. 355-358).
4. Referencing other aggregates **by identity** (p. 359-360).
5. **Eventual consistency outside** the boundary (p. 361-363).
6. Implementation techniques, including *Tell, Don't Ask* and the Law of Demeter (p. 363-366, 380-387).

---

## Warning signals

| Observed signal | What the book says about it | Page |
|---|---|---|
| Two users modify the same aggregate for unrelated reasons and the second commit fails | "Nothing […] should logically interfere": false invariant | 351 |
| A command loads thousands of objects to add one element | thousands of objects loaded "just to add a new element" | 355-356 |
| A `0..*` collection is assumed rarely populated | "Do not be fooled by `0..*`" | 356 |
| A use case requires several aggregates in one transaction | better be skeptical; possible missed invariant | 358-359 |
| The model navigates from root to root by pointer | "that is not the motivation of the pattern" | 359 |
| An aggregate calls a Repository to find a dependent | Disconnected Domain Model, "generally less favorable" | 362, 387 |
| The view computes status or displays it outdated without a marker | SMART UI anti-pattern; polling redundant 143 times out of 144 | 377-378 |
| The root is dirtied on every command to force the version | "always dirties `Product`, even when reordering has no effect" | 385 |
| A bidirectional association exists only for optimistic concurrency | Evans discourages bidirectional associations, especially for an infrastructural concern | 386 |
| A Repository or Domain Service is injected into the aggregate | "should generally be considered harmful" | 387 |
| The transactional/eventual choice is made by technical preference | "only a technical preference" | 366 |
| An aggregate is reduced to its identity and one attribute | that is not the recommendation; the minimum is "everything necessary" | 357 |

---

## What the chapter forbids

- **Splitting according to composition convenience** rather than the business invariant (p. 348, 356).
- **Modifying several aggregates in one transaction** without invoking one of the four documented reasons (p. 354, 367-370).
- **Letting a client hold an internal part and command a state modification on it**; reading is allowed, commanding is not (p. 384).
- **Referencing another aggregate by object pointer** without a query-performance justification (p. 361, 369-370).
- **Injecting a Repository or Domain Service into an aggregate** (p. 387).
- **Putting in the view the logic that compensates for an eventually outdated status**: it is the SMART UI anti-pattern (p. 378).
- **Maintaining a bidirectional association for the sole need of versioning** (p. 386).
- **Incrementing the root version by hand on every command**, when an ENTITY part can carry its own version (p. 385-386).
