# Appendix A — Aggregates and Event Sourcing (A+ES) (p. 539-584)

Thesis of the appendix: an aggregate does not need to be stored as a **state**; it can be stored as the **sequence of events** that made it become what it is, and reconstituted by replaying them. That is all of A+ES. The appendix argues that this shift simplifies persistence, preserves the reason for each change, and makes aggregates easier to redesign.

But it is an **appendix**, and Vernon says so plainly: "A+ES is not a silver bullet" (p. 541). The text is contributed by Rinat Abdullin, backed by a C#/.NET example, and dated 2013 — the author himself points to a "lack of tooling and knowledge corpus" (p. 541). It does not ask to replace chapter 10 with what follows: it describes **one** persistence strategy for aggregates, with its costs, conditions, and dependencies (CQRS, strongly consistent event store, experienced team). Sections 1 to 11 set out the mechanism; the tables and lists at the end serve to decide whether the context suits it.

Reading landmark: the appendix's printed pagination runs from 539 to 583; references `(4)`, `(8)`, `(10)` are book chapter references, not footnotes.

---

## 1. What an event-sourced aggregate is (p. 539-540)

**Definition**: event sourcing represents "the entire state of an aggregate as a sequence of events that have occurred since its creation" (p. 539). Events are replayed **in order of occurrence** to rebuild state. A+ES designates jointly this mode of state maintenance and this mode of persistence: the events of an aggregate form an **Event Stream**, append-only, ordinarily identified by the identity of the root ENTITY (p. 539).

Two structural consequences, to retain before everything else:

1. **State is derived, not stored.** The truth is the stream; the in-memory object is only a rebuilt cache. Every operation appends events to the end of the stream (p. 539, Figure A.1).
2. **The stream is the persistence boundary.** One aggregate = one stream = one append unit. You do not save "the aggregate"; you save the events produced by its behavior.

**Why do it** (p. 539-540):

- the reason for each change is never lost. In classic persistence, "we always overwrite the previous serialized state, without ever being able to recover it" (p. 540); in A+ES, the complete history remains, with the benefits listed by the Architecture chapter: reliability, short- and long-term business intelligence, analytical discoveries, complete audit trail, rollback for debugging;
- append-only "behaves remarkably well" and supports several replication options — the cited example is LMAX and very low-latency share trading (p. 540);
- the event-based approach concentrates attention on **behaviors expressed in the Ubiquitous Language** and avoids object-relational mismatch (p. 540).

**What it costs** (p. 541) — the list is explicit and must be read as a prerequisite, not as a polite reservation:

- defining events requires a **deep understanding of the domain**; this effort "is generally justifiable only for complex models from which the organization derives a competitive advantage" (p. 541);
- tooling and know-how are lacking, which increases costs and risks for an inexperienced team;
- the number of experienced developers is limited;
- "implementing A+ES almost certainly requires some form of CQRS", event streams being hard to query — hence additional cognitive load and a learning curve (p. 541).

In other words: A+ES moves complexity. It removes object-relational mapping and destructive updates; it adds an event model to design, a store to operate, projections to maintain, and concurrency control to understand.

---

## 2. The application service and command handlers (p. 541-554)

### 2.1 The basic loop (p. 541-547)

Aggregates live behind **Application Services**, "direct clients of the domain model" (p. 541). The sequence of Figure A.2 holds in five beats:

1. a client calls the application service;
2. the service **loads the state** of the aggregate from its event stream;
3. it calls the aggregate's business method, passing it parameters and, if needed, **Domain Services**;
4. it **commits** the published events, as a unit of work, to the event store — that is what persists state;
5. the new events are published from the event store to all subscribers (p. 541).

The C# example (`CustomerApplicationService`) injects `IEventStore` and `IPricingService` via constructor; each operation loads the stream, builds the `Customer` from events, calls the business method, then appends changes with the version of the stream read (p. 542). The choice of injection (constructor, Service Factory, container) is left to team standards (p. 543).

**Contracts** (p. 543): `IEventStore` exposes two reads — the whole stream, or a slice `(skipEvents, maxCount)` — and an append `(id, expectedVersion, events)`. `EventStream` carries `Version` and the list of events. Identity is typed through an `IIdentity` interface (here `CustomerId`) for expressiveness.

**Reconstitution** (p. 544): the aggregate constructor replays all events via `Mutate()`, which routes to the `When(...)` handler matching the event type. After replay, the instance has "a completely reconstructed state" (p. 545). A reusable load operation (`LoadCustomerById`) fits in three lines.

**Executing behavior** (p. 545-546): the business method decides, then calls `Apply(event)`. `Apply` does two things in this order: add the event to `Changes` (for persistence) and call `Mutate` (to update state immediately). Order matters: if the behavior has several steps, each subsequent step works on an up-to-date state (p. 546).

**Recommended variant** (p. 547): separate **two classes**, one for state, one for behavior, the second holding the first, and collaborating **only** through `Apply()`. This guarantees state is mutated only by events. It is an option for clarity, not an obligation.

### 2.2 Commit and publication (p. 547-549)

Once behaviors are finished, `Changes` are appended to the store passing the version read on load: it is this `Load`/`Append` pair that detects conflicts (p. 547). The simplest implementation entrusts publication to a **background processor** that catches up appended events and pushes them to a messaging infrastructure (RabbitMQ, JMS, MSMQ, cloud queues) (p. 547).

Two replication strategies to a clone (p. 548):

- **write-through**: the master considers an event saved only after successful replication to the clone — safer, costlier in latency;
- **write-behind**: replication by a separate thread after saving; the clone may be inconsistent, especially on crash or network latency.

The complete eight-step sequence is recapped on p. 548-549: service call, obtaining Domain Services, retrieving the stream, reconstitution, behavior execution, possible double dispatch to services or other aggregates, append with the stream version as guard, publication. Using a REPOSITORY to encapsulate the store and reconstitution is presented as an **optional improvement** (p. 549).

### 2.3 Command handlers (p. 549-553)

A **Command** is the serializable representation of an application operation's name and its parameters: a class named for the operation, properties carrying the parameters (p. 549-550). Command contracts follow the same semantics as events and can circulate between systems.

A **Command Handler** is the message handler receiving the command; it "effectively replaces the application service method" (p. 550), while remaining roughly equivalent.

What messaging buys, according to the text (p. 550-553):

| Benefit | Mechanism |
|---|---|
| Load distribution | several identical handlers on N servers, distribution by the queue (round-robin or finer) |
| Concurrent consumers, partitioning | the queue distributes commands to one of the listening handlers |
| Temporal decoupling | the client is no longer blocked if the service is unavailable; commands wait in a persistent queue |
| Cross-cutting aspects | audit, logging, authorization, validation grafted before dispatch |
| Uniform recovery | contention errors are handled in one place, by retry with capped exponential back-off |

The price is named: the command is a serialized object, the handler must be discovered and routed, and a queue is introduced where a method call sufficed. The standard `IApplicationService.Execute(ICommand)` interface and the `LoggingWrapper` illustrate decoration (p. 552-553) — note that `Execute` resembles `Mutate`, routing by type being the common mechanics.

### 2.4 Syntactic sugar: lambdas (p. 553-554)

An `Update(id, Action<Customer>)` method factors load, execution, and append; the handler becomes `Update(c.Id, customer => customer.LockCustomer(c.Reason))` (p. 553-554). The real interest is not concision: the anonymous function can be **captured and replayed on other instances**, which prepares re-execution on conflict (§ 3) and executable specifications (§ 11).

---

## 3. Concurrency control (p. 554-558)

**Problem**: several threads can read the same stream simultaneously. Without a guard, "a random number of invalid aggregate states" becomes possible (p. 554-555). Figure A.10 shows two threads loading events 1-3; the first appends 4-5 after 3; the second tries the same and must fail.

**Mechanism**: expected version is carried from `Load` to `Append`. If the store has advanced, it throws `EventStoreConcurrencyException`, carrying the events actually present (`StoreEvents`) and the actual version (`StoreVersion`) (p. 555).

**Three responses, from simplest to finest**:

1. **Propagate** the exception to the end client, who manually relaunches the operation (p. 555). Acceptable, but puts the burden on the user.
2. **Retry automatically**: a `while(true)` loop that reloads the stream, rebuilds the aggregate, re-executes the delegate, then appends; on conflict, loop again with an optional brief delay (p. 555-556). Thread 2 then reloads 1-5 and produces 6-7, appended after 5.
3. **Resolve the conflict without re-executing**: if re-execution is too costly or impossible — the example given is a call to a third-party system to place an order or charge a card (p. 556) — each produced event is compared with each concurrent event via `ConflictsWith`. On a real conflict, a `RealConcurrencyException` is thrown; otherwise, append to the version actually present in the store (p. 556-557).

The default rule, valid for "the majority of aggregates" (p. 557): **two events of the same type always conflict; two events of different types never conflict** (p. 558). It is a policy per aggregate root, to be defined according to the behaviors actually supported.

**Design point**: re-execution is safe only if behavior is **deterministic** and free of an already-consumed side effect. That is precisely why costly Domain Services are mentioned as an obstruction: a payment is not replayed. The choice between retry and conflict resolution is therefore a business trade-off, not an infrastructure setting.

---

## 4. Structural freedom (p. 558)

Central argument of the appendix: "whatever the complexity of an aggregate's structure, it can always be represented by a sequence of serialized events" (p. 558). A stream is only an **append-only list of messages serialized as byte blocks**, with the serializer of one's choice; it persists equally well in relational, NoSQL, file systems, or cloud storage — **provided the store offers strong consistency guarantees** (p. 558).

Three advantages, presented as decisive for long-lived Bounded Contexts (p. 558):

1. **Adapt the internal implementation** of the aggregate to any representation needed by new behaviors discovered by experts;
2. **Move the infrastructure** between hosting providers, to absorb cloud outages and offer credible fail-over;
3. **Download the stream** of an instance to a development workstation and replay it to reproduce a bug.

This is where the difference with object-relational mapping is played out: adding a concept does not require a new table, a mapping schema, and repository methods; it requires an event and a behavior. The persistence schema no longer moves when the model moves. In return, **the events schema becomes the stable contract**: it is what will have to be versioned, serialized, and understood ten years from now (§ 11).

---

## 5. Performance (p. 558-561)

The problem is named plainly: loading an aggregate from a very long stream can be costly, "especially when a stream exceeds hundreds of thousands of events" (p. 558-559). Three remedies, combinable:

**a. In-memory stream cache** (p. 559). Events being immutable once written, streams can be kept in memory and only events after the last known version requested from the store. Performance gain, memory cost.

**b. Snapshots** (p. 559-560). A snapshot is a **serialized copy of the aggregate's complete state** at a given instant, recorded as a particular version of the stream. On load: find the last snapshot, then replay only later events. The **stream version must be recorded with the snapshot**; it is what bounds replay. A minimal `ISnapshotRepository` suffices (`TryGetSnapshotById`, `SaveSnapshot`).

Explicit trap, to retain as a prohibition: `Apply()` cannot be reused to replay from a snapshot, because `Apply` also adds the event to `Changes`; re-appending events already present "would cause serious bugs" (p. 560). A dedicated `ReplayEvents()` method that only calls `Mutate` is needed.

Snapshot generation can be delegated to a background thread, triggered every N events since the last snapshot; the threshold is set **per aggregate type**, their characteristics differing (p. 561).

**c. Partitioning by identity** (p. 561). Distribute aggregates across processes or machines by identity hashing, combinable with cache and snapshots.

**What the section does not say**: no latency figures, no benchmark, no cost comparison among the three options. The reader must measure in their own context; the claim "behaves remarkably well" (p. 540) refers to LMAX, not to a reproducible measurement.

---

## 6. Implementing an event store (p. 561-569)

### 6.1 Two contract levels (p. 561-563)

Implementations vary, contracts do not. `IEventStore` remains high-level: full or partial read of a stream, append with expected version. Below, `IAppendOnlyStore` is **generic and reusable**: it handles `byte[]` and stream names (strings), not typed events or identities. The `EventStore` class converts between the two worlds: serialization, strong typing, translation of concurrency exceptions (p. 561-563).

`IAppendOnlyStore` exposes `Append(name, data, expectedVersion)`, two `ReadRecords` — one filtered by stream name, one on the whole store — and `Close()`. Both reads must **always return events in persistence order** (p. 563). The second `ReadRecords` serves replication, publication **without a two-phase commit**, and rebuilding persistent read models (p. 563).

**Serialization**: the example uses .NET `BinaryFormatter` to convert an array of events into bytes and back (p. 563-564). The actual append delegates to the low-level store; on `AppendOnlyStoreConcurrencyException`, the server stream is reloaded and an `OptimisticConcurrencyException` is thrown, enriched with the server version, expected version, identity, and present events (p. 565).

### 6.2 Relational persistence (p. 565-567)

It is the least costly option for an already-equipped enterprise: strong consistency and available skills, "little or no cost or learning curve" (p. 565). The MySQL example creates an `ES_Events` table with an auto-incremented identifier, the **stream name**, the **version** (incremental integer), and the **binary payload** (`LONGBLOB`) (p. 565-566).

The append is transactional in four beats (p. 566):

1. open a transaction;
2. read `MAX(Version)` for the stream and compare to expected version; if different, throw the concurrency exception;
3. otherwise, insert the event at `version + 1`;
4. commit.

Reading a stream is a simple query filtered by name, `Version > afterVersion`, ordered by version, limited (p. 567). An equivalent implementation is provided for SQL Server.

**What this choice buys and costs**: the database handles concurrency, fragmentation, caching, and consistency; in exchange, one remains dependent on a fixed schema (one table, four columns) and a relational engine. The text discusses neither indexes, table partitioning, nor purging — the table grows indefinitely, which is consistent with append-only but must be operated.

### 6.3 BLOB persistence (p. 568-569)

Without a database, one must take on "concurrency management, file fragmentation, caching, and data consistency" (p. 568). Azure Blob and the file system are cited, with implementations in the example project.

Six design rules (p. 568-569):

1. storage is a set of append-only BLOB files; the writer **locks exclusively** during append but allows concurrent reads;
2. three possible strategies: one store for the whole Bounded Context, one store per aggregate type, or one store per instance (an instance's stream in its own file);
3. on append, the writer opens the appropriate store, writes, and **maintains an index**;
4. new events always go at the end; each record carries name, version, and binary data. As fields have variable length, **prefix by byte length** and **add a hash or CRC** to verify integrity on read;
5. enumerating all streams is done by walking all files; to speed up access to a stream, maintain an **in-memory index** and/or cache streams — each append requires refreshing the cache; snapshots and defragmentation help;
6. preallocate large file regions when creating each stream to limit fragmentation.

The model is inspired by **Riak Bitcask** (p. 569). It is the appendix's most "infrastructure" passage: it is not necessary to adopt A+ES, only to free oneself from a database.

---

## 7. Focused aggregates (p. 569-570)

**Problem**: with classic persistence, introducing an entity or enriching an aggregate costs dearly — new table, new mapping, new repository methods. If the team resists this cost, it **enlarges** the existing aggregate rather than creating a new one: "it can be much easier to add to an existing aggregate than to create one" (p. 569).

**A+ES effect**: friction decreases, so the bias reverses. "Aggregates designed with A+ES tend to be smaller", which is one of the book's main empirical rules (p. 569). The SaaS example splits one real customer into three aggregates: `Customer` (billing, invoices, account), `Security-Account` (users and permissions), `Consumer` (actual consumption) — possibly in different Bounded Contexts, with different technologies and scalability requirements (p. 570).

**Immediate guardrail**: "aggregates must never be designed arbitrarily small" (p. 570). They are sized to **protect real business invariants**, which can legitimately make them composed of several entities and value objects. A+ES provides the opportunity to aim for simple and efficient, not permission to fragment.

**Modeling advice** (p. 570): start from the heart of the Ubiquitous Language — incoming commands, outgoing events, behaviors — then group concepts into aggregates according to their similarity, relevance, and business rules. Even as a temporary spike, the exercise deepens understanding of the domain.

---

## 8. Read model projections (p. 570-572)

**Problem**: A+ES does not know how to answer simply "what is the total amount of customer orders for last month?". One would have to load each `Customer`, enumerate its `Order`s for the month and add them up — "extremely inefficient" (p. 570).

**Solution**: **Domain Event subscribers** that project events into a **persistent read model**. On each received event, they compute a query result and store it for later consumption (p. 570-571).

A projection resembles an aggregate: it accumulates state from events. It differs on three points (p. 571):

| | A+ES aggregate | Projection |
|---|---|---|
| Input | Commands | Events |
| Write | `AppendToStream` on a stream | `IDocumentWriter` on a document |
| State | reconstituted to decide | persisted after each update, read by many readers |

The `CustomerTransactionsProjection` example handles `CustomerCreated`, `CustomerChargeAdded`, `CustomerPaymentAdded` and updates a `CustomerTransactions` document (p. 571). The underlying read model is a simple **serializable DTO** (p. 572); it can be stored in a document database, but also in memory cache, CDN, or relational tables (p. 572).

**Decisive property**: projections are **disposable**. They can be added, modified, or replaced at any time; to rebuild, throw away the data and replay the whole stream in the projection classes — an automatable process, and "it is even possible to avoid any downtime" during a complete replacement (p. 572).

It is the point that makes CQRS bearable: the write model stays small and consistent, the read model is optimized, replayable, and independent. The cost is real: two models, a publication infrastructure, and **eventual consistency** between write and read that must be accepted in the interface.

---

## 9. Use with aggregate design (p. 573)

Projections do not only serve screens. They let an aggregate obtain information from another **without tight coupling**.

Scenario: an `Invoice` aggregate needs the customer's name, billing address, and tax number to issue a correct invoice. A `CustomerBillingProjection` maintains a `CustomerBillingView`, exposed to the `Invoice` aggregate by a **Domain Service** `IProvideCustomerBillingInformation`; the latter simply queries the document store (p. 573).

Benefit: if the returned information must change, the **projection** is modified and the read model rebuilt by replaying events, **without touching the `Customer` aggregate** (p. 573). It is an alternative to direct double dispatch between aggregates and to copying data at creation.

**Limit not to miss**: the `Invoice` aggregate consumes a view that is **possibly delayed**. This setup suits reference data (name, address, tax); it does not suit an invariant requiring immediate freshness. The text does not discuss this delay — it is up to the designer to check it.

---

## 10. Enriching events (p. 573-575)

**Problem**: an event has two uses — persisting the aggregate and communicating a business fact. The minimal contract for persistence is often **poor for consumers**.

Example: `ProjectArchived` carries only the project identifier, the author, the date, and an optional comment. Yet an `ArchivedProjectsPerCustomer` projection needs the project name, the customer name, and the project-customer assignment; it must therefore subscribe to `ProjectCreated`, `ProjectRenamed`, `ProjectAssigned`, `ProjectUnassigned`, `ProjectArchived` and recombine (p. 573-574, Figure A.16).

**Remedy**: add to the contract the data useful to consumers — `ProjectName`, `CustomerId`, `CustomerName` — even if they are not necessary for reconstitution (p. 574-575). The projection then reduces to a single event (Figure A.17).

**Empirical rule**: design events with enough information to satisfy **80% of subscribers**, even if many receive more than necessary (p. 575). Typically include:

- the **entity identifiers** owning the fact (`CustomerId` for `Customer`);
- **names and display properties** (`ProjectName`, `CustomerName`).

**Explicit status**: "these are recommendations, not rules" (p. 575). They mainly serve enterprises with many Bounded Contexts; monolith-like contexts benefit less, since they maintain correspondence tables and entity maps. The designer remains judge of what belongs to the event.

**Tension to keep in mind**: enriching freezes data in the contract. A name travels in the event and becomes a historical fact — often intended (the name at archival time), sometimes a mistake (a datum one thought lived elsewhere).

---

## 11. Supporting tools and patterns (p. 576-582)

### 11.1 Serializers (p. 576-577)

"It is wise to choose a serializer that favors versioning and renaming of events" (p. 576), especially at project start, when the model evolves quickly. The example compares `DataContractSerializer`/`JsonSerializer`, which break when a property is renamed (`Closed` → `ClosedUtc`), with **Protocol Buffers**, which identify members by **integer tags** and not by name: renaming remains compatible, the binary is compact and fast (p. 576-577). Other options cited: Apache Thrift, Avro, MessagePack (p. 577).

The criterion is not performance but the **backward compatibility of the contract**: an event stored in 2013 must remain readable after three renames.

### 11.2 Event immutability (p. 577)

"Event streams are immutable by nature" (p. 577). Contracts must be too, to stay consistent with the development model and avoid side effects: `readonly`/`private set` fields, values fixed by the constructor. The `ProjectClosed` example shows conversion from a contract with public setters to an immutable contract.

It is a de facto prohibition: mutating an event after append contradicts the very definition of the stream and makes replay non-deterministic.

### 11.3 VALUE OBJECTS (p. 577-580)

Recall from chapter 6: compose cohesive primitives into a named, immutable type. In A+ES, the contribution is twofold.

**Expressiveness and type safety** (p. 577-578): `ProjectId` rather than `long`; `CustomerId`, `ProjectId` rather than two interchangeable `long`s. The example shows an event constructor where the parameter order is reversed: with `long`s, the compiler says nothing; with value objects, the error is caught at compilation (p. 578). The benefit grows with the number of fields in flat contracts.

**Contract refactoring** (p. 578-579): a `CustomerInvoiceWritten` event with twelve properties is grouped into `InvoiceHeader`, `InvoiceLine[]`, `InvoiceFooter`; `CurrencyType` + `decimal` become a `CurrencyAmount`, VAT becomes a `VatInformation`. The value object can then carry its consistency checks (forbid operations between currencies) (p. 579).

Associated rules:

- "wherever possible, use value objects", for commands, events, and aggregate parts (p. 579);
- no more than **five to seven properties per class** (p. 579, note 2);
- beware of **Shared Kernel**: deploying rich value objects solely to deserialize in a typed way "would probably produce a fragile design" (p. 580). Alternative: two sets of classes (domain core vs contracts), with conversion; or standardize serialized events as a **Published Language** and consume with dynamic typing (p. 580). Each option has its trade-off.

### 11.4 Contract generation (p. 580-581)

"Maintaining hundreds of event and command contracts by hand is tedious and error-prone" (p. 580). A **compact DSL** describes each contract on one line, a generator produces classes at build time (the example uses a `.proto`-like syntax). Benefits announced (p. 581):

- faster modeling iterations;
- fewer human errors;
- all events visible on one screen, which serves as a **terse glossary of the Ubiquitous Language**;
- contracts versionable and distributable as compact definitions, which helps collaboration between teams.

The same tooling applies to commands (p. 581).

### 11.5 Unit tests and SPECIFICATIONS (p. 582)

A+ES offers a natural test format, **Given-When-Expect**:

1. **Given**: past events, which install the aggregate state;
2. **When**: a call to an aggregate method, with arguments and Domain Service mocks;
3. **Expect**: the expected events, or an exception.

The assertion bears on **produced events**, not internal state. Consequence: tests remain "decoupled from the internals of the aggregate state" and become less fragile — the implementation can be rewritten as long as the behavioral contract holds (p. 582).

Next step: express the **When** as a **Command** passed to the application service hosting the aggregate. The test becomes a **specification** entirely formulated in the Ubiquitous Language, in code or DSL, and can be printed as a use case readable by experts (p. 582). The printed example shows an "Add Customer Payment - Unlock On Payment" scenario with Given, When, Expectations (p. 582-583). It is the most direct link between A+ES and chapter 10 of the book: the specification is no longer a document, it is a replayable scenario.

---

## 12. Event sourcing in functional languages (p. 583)

"Event sourcing is inherently functional by nature" (p. 583) and can also be implemented in F# or Clojure, with potentially more concise and performant code. Four shifts (p. 583):

| Object | Functional |
|---|---|
| Mutable aggregate state | **immutable state record** + collection of mutation functions |
| Mutation | `Func<State, Event, State>`: takes a state and an event, returns a new state |
| Current state | **left fold** of all past events |
| Aggregate method | stateless function `Func<..., State, Event[]>`, taking command, services, and state, returning zero or more events |
| Snapshots | **memoization** |

The event store then becomes "a functional database": it persists the **arguments of the functions** that transform state (p. 583).

Modeling argument: an A+ES spike in a functional language accelerates exploration and "diverts attention from the aggregate structure toward the strict reflection of the Ubiquitous Language expressed by its behaviors" (p. 583). It is the clearest formulation of the appendix's intention: less technology, more domain core.

---

## 13. What A+ES changes

| Aspect | Classic model | Event-sourced model | Page |
|---|---|---|---|
| What is persisted | serialized current state | the sequence of events, append-only | 539 |
| Write | overwrite previous state | append; history remains | 540 |
| Load | read a row/document | replay stream (or snapshot + replay) | 541, 559 |
| Concurrency | lock or version on state | `expectedVersion` on stream, dedicated exception | 547, 555 |
| Queries | SQL or object traversal | projections / read models (CQRS) | 570-572 |
| Adding a concept | new table, mapping, repository | new event + behavior | 558, 569 |
| Model/schema coupling | object-relational mapping, impedance mismatch | no state mapping; event contract to version | 540, 558 |
| Debugging | logs, approximate reproduction | download and replay the stream | 558 |
| Publication | after commit, with 2PC possible | from the stream, without 2PC | 563 |
| Aggregate size | tends to grow (friction) | tends to stay small | 569 |
| Tests | assertion on internal state | Given-When-Expect on events | 582 |
| Model evolution | schema migration | internal adaptation, replay, contract versioning | 558, 576 |

---

## 14. Conditions of use

| Condition | If true | If false | Page |
|---|---|---|---|
| The domain is complex and a source of competitive advantage | the effort of defining events is justified | A+ES costs more than it returns; stay classic | 541 |
| The team has experience of the domain and of event sourcing | risk mastered | increased costs and risks; prior training | 541 |
| The context accepts CQRS and its cognitive load | streams remain unqueried directly | plan projections, otherwise the write model will be diverted | 541, 570 |
| The store offers strong consistency | the stream is a reliable truth | the schema is invalid (eventually consistent NoSQL excluded) | 558 |
| Traceability of changes has business value | the complete history is an asset | storage and design cost is not compensated | 540 |
| The Bounded Context is meant to last | the three advantages (structure, portability, debug) materialize | the investment does not have time to pay off | 558 |
| Behaviors can be replayed without a consumed side effect | simple and safe automatic retry | plan conflict resolution by event type | 555-557 |
| Streams remain of reasonable size, or snapshots/cache/partitioning are accepted | performance is tenable | streams of hundreds of thousands of events to process | 558-561 |
| Events can be enriched for ~80% of subscribers | simple and autonomous projections | combinatorial projections, coupling to upstream events | 575 |
| The event contract can be versioned and serialized stably | low-friction model evolution | destructive renaming, impossible replay | 576-577 |
| Aggregates can be split without losing an invariant | focused, small aggregates | do not fragment: keep the invariant-carrying aggregate | 569-570 |

---

## 15. Warning signals

To use in design or A+ES code review.

| Observed signal | What is probably broken |
|---|---|
| An aggregate grows with each new need, "to avoid a new table" | bad reflex inherited from classic persistence; A+ES should facilitate a new aggregate (p. 569) |
| Tiny aggregates with no real invariant to protect | fragmentation; "never arbitrarily small" (p. 570) |
| An eventually consistent NoSQL event store | the strong consistency condition is violated (p. 558) |
| A business query that loads all aggregates to sum | missing read model; CQRS not accepted (p. 570) |
| An aggregate reconstituted from a snapshot via `Apply()` | events re-appended; use `ReplayEvents()` (p. 560) |
| Events with public setters or mutated afterward | immutability violated; non-deterministic replay (p. 577) |
| Renaming an event property breaks consumers | serializer tied to names, not tags (p. 576-577) |
| A projection that must subscribe to five events for a single fact | event too poor; enrich the contract (p. 573-575) |
| Concurrency failures returned raw to the user | no retry or resolution strategy (p. 555-557) |
| A stream of hundreds of thousands of events without snapshot or cache | performance not addressed (p. 558-559) |
| A team discovering A+ES at the same time as the domain | explicitly flagged risk (p. 541) |
| Core value objects deployed in a Shared Kernel solely to deserialize | fragile design; separate contracts and model (p. 580) |
| Events carrying display data without clear intention | undergone enrichment, not decided; the name becomes a historical fact (p. 575) |

---

## 16. What the book forbids

Let us distinguish what is **forbidden** from what is **discouraged**: Vernon is more prescriptive about mechanics than about appropriateness.

**Mechanics prohibitions** (violating them breaks the model):

1. **Do not re-append already persisted events.** Reusing `Apply()` to replay from a snapshot "would cause serious bugs"; state replay goes through a function that does not touch `Changes` (p. 560).
2. **Do not do without version control.** The `Load`/`Append` pair with expected version is what prevents "a random number of invalid states" (p. 554-555).
3. **Do not design arbitrarily small aggregates.** Size is dictated by invariants, not by persistence convenience (p. 570).
4. **Do not use a store without strong consistency guarantee.** It is the explicit condition of validity of the append-only schema (p. 558).
5. **Do not mutate an event.** The stream is immutable by nature; contracts must be too (p. 577).

**Explicitly discouraged** (the appendix argues, but does not formally forbid):

- relying on a serializer that breaks on renaming: the example shows that a misconfigured `DataContractSerializer` "would produce a confusing error or bogus data" (p. 576);
- placing rich value objects in a Shared Kernel solely to deserialize in a typed way: "would probably produce a fragile design" (p. 580);
- letting publication depend on a two-phase commit: the second `ReadRecords` exists precisely to publish without 2PC (p. 563).

**What the appendix refuses to prescribe** (and which it would be wrong to read as mandatory):

- **A+ES is not the default persistence of DDD.** "A+ES is not a silver bullet" (p. 541); the appendix is an appendix, not chapter 10.
- **CQRS is not a free choice**: it is almost certainly required (p. 541), but that remains a consequence, not a dogma.
- **The two state/behavior classes, the Repository over the store, lambdas, contract generation** are **options** for clarity or productivity (p. 547, 549, 553, 580).
- **80% enrichment, identifiers and names in events, snapshots, partitioning** are **recommendations** or conditional remedies, not rules (p. 561, 575).
- **Value objects are not mandatory everywhere**, but "wherever possible" (p. 579) — with the warning about Shared Kernel (p. 580).

**What the book does not settle**: the storage cost of an infinite stream, purging/archiving, migration of already persisted contracts, stream security, and the acceptable delay of a projection consumed by an aggregate. These points are absent from the text: to be treated as architecture decisions, not as answers from the appendix.
