# Chapters 7 to 9 — Services, Domain Events, Modules (p. 265-346)

Three chapters dealing with what **is not an object**: an operation that belongs to neither an ENTITY nor a VALUE OBJECT (SERVICE), a past fact with no natural carrier (DOMAIN EVENT), a container that is not a domain concept (MODULE). Vernon turns Evans's patterns into operational decisions.

What these chapters add to Evans:

- **SERVICE**: Evans gave three criteria; Vernon adds the **refusal test** (when not to create one), the handling of *Separated Interface*, where the implementation goes, and the warning against the mini-layer that produces an **Anemic Domain Model**.
- **DOMAIN EVENT**: "no formal definition of Domain Events" in Evans (p. 285). The pattern was detailed after the book's publication (p. 285), and Vernon installs it as a **full-fledged building block**: past-tense name, timestamp, immutability, publication, store, transport, deduplication. It is the only one of the three with no corresponding named pattern in Evans.
- **MODULE**: Evans set conceptual cohesion; Vernon descends to **physical naming** (`com.org.context.domain.model.aggregate`) and sets a trade-off rule: **MODULE before BOUNDED CONTEXT** when linguistics are unclear.

Common thread: DOMAIN EVENTS make the rule "one AGGREGATE modified per transaction" tenable at scale (p. 287). Without them, SERVICE and MODULE remain questions of style; with them, they become an architecture.

> **Source note.** End-of-chapter pages are present in the reference file (p. 284, 332, and 346): their *Wrap-Up*s are summarized below. Page 346 is blank in the edition ("This page intentionally left blank"); there is nothing to draw from it.

---

## 1. SERVICE — the operation with no carrier

**Operational definition**: "a stateless operation that fulfills a domain-specific task" (p. 265).

**Signal of appearance**: the operation "seems misplaced" as a method of an AGGREGATE or VALUE OBJECT (p. 265). The common reflex — a `static` method on the aggregate root — is treated as a **code smell**: it generally indicates that a SERVICE is needed (p. 265).

### 1.1 What a SERVICE is not

| It is not | Why | Page |
|---|---|---|
| A SOA service | Coarse grain, RPC or middleware, remotely accessible, heavy transactionality. "None of those is a Domain Service" | 267 |
| An Application Service | The Application Service does not carry business logic; it is the **natural client** of the Domain Service | 267 |
| A necessarily remote operation | A Domain Service can be the **client** of an RPC from another context, but does not provide the RPC interface | 267 n.1 |
| A substitute for ENTITY behavior | If the operation can live on the object without discomfort, the SERVICE is a detour | 265, 268 |

### 1.2 The test "do you really need a service?"

Three legitimate uses, stated by Vernon (p. 268):

1. **Fulfill a significant business process.**
2. **Transform a domain object** from one composition to another.
3. **Calculate a Value** requiring input from more than one domain object.

The third case is very frequent: the operation "simply becomes awkward" on a given ENTITY or VALUE (p. 268). Cumulative conditions: **stateless**, interface expressed in the **UBIQUITOUS LANGUAGE** of the BOUNDED CONTEXT (p. 268).

**The counter-test, by example.** Authenticating a user: the operation requires the tenant to be active, the password to be encrypted, and the user to be activated (p. 268-270). If the client must:

- find the `User`,
- call `isAuthentic()`,
- load the `Tenant`,
- test `isActive()`,
- have the password encrypted,

then the client understands the domain in place of the model (p. 269-271). "Purely business knowledge must never leak to clients" (p. 271).

**Decision test**:

| Question | Answer | Page |
|---|---|---|
| Does the operation fit in an ENTITY method without becoming strange? | Keep the method | 265 |
| Must several AGGREGATES or several VALUE OBJECTS be coordinated? | SERVICE | 268 |
| Must the client order business checks to succeed? | SERVICE: the model is incomplete | 269-271 |
| Would the SERVICE only delegate to a single ENTITY? | No SERVICE | 267-268 |
| Does all domain logic move into SERVICES? | Anemic Domain Model: stop | 268 |

**Guardrail**: do not make the SERVICE the "silver bullet". Excessive use produces an **Anemic Domain Model**, where logic lives in services instead of being distributed across ENTITIES and VALUE OBJECTS (p. 268).

### 1.3 Modeling: the authentication example

- **A single operation**: `authenticate(tenantId, username, password)` (p. 272).
- **Return**: `UserDescriptor`, a small, safe, serializable VALUE OBJECT suited to a web session; it carries only email, tenant, and username (p. 272).
- **Interface location**: in the same MODULE as the identity AGGREGATES (`Tenant`, `User`, `Group`), because the service **is an identity concept** (p. 272-273).
- **Implementation location**: can live in the Infrastructure layer (`DefaultEncryptionAuthenticationService`) under Dependency Inversion or Hexagonal (p. 273).

**Implementation sequence** (p. 273-274):

1. guards on null parameters;
2. load the `Tenant`, stop if it does not exist or is not active;
3. encrypt the clear password;
4. load the `User` by tenant + username + encrypted password (the repository filters on all three);
5. check that the user is activated, derive the `UserDescriptor`, return `null` on **normal** failure (no business exception).

The service therefore absorbs four rules the client would have had to know. That is the criterion: **what the client no longer needs to know**.

### 1.4 Is a Separated Interface necessary?

| Situation | Verdict | Page |
|---|---|---|
| A single implementation, no technical need | **No** — a simple class suffices | 275 |
| Several implementations planned (security standards per tenant) | Yes, but not yet | 275 |
| Technical implementation (encryption, integration) | Yes: interface in the domain, class in infrastructure | 276 |
| Pure computation service, always executed the same way | No: "computations are always performed the same way" | 277 |
| Goal of decoupling the client | DI, factory, or parameters suffice | 276-277 |

**The implementation name is a diagnostic**: `AuthenticationServiceImpl` is "a very good clue that you do not need a Separated Interface", or that the name needs revisiting (p. 276). Name by **specialty**, not by suffix: the specialty proves it exists in the domain (p. 276).

**Consequences of separation**:

- Interface and implementation in the same package make large packages, poorly split with respect to MODULE objectives (p. 276).
- Testability does not depend on the interface: injection, **Service Factory**, or parameter passing (p. 276-277). `DomainRegistry` serves as factory in the examples, "without indicating a preference"; the published code favors constructors or method parameters (p. 277).

### 1.5 Calculation process

`BusinessPriorityCalculator` (p. 277-279):

- receives a `Tenant` and a `ProductId`;
- asks the repository for **open backlog items** — status `Planned`, `Scheduled`, or `Committed`, never `Done` or `Removed` (p. 279);
- iterates over `BusinessPriorityRatings` (benefit, penalty, cost, risk);
- builds a `BusinessPriorityTotals`, whose `totalValue` **derives** from `benefit + penalty`.

Two clear rules:

- A domain SERVICE may use REPOSITORIES; an AGGREGATE may not (p. 279).
- Computation, even trivial, remains **business logic**: it does not migrate into the Application Service (p. 279). The Application Service (`ProductService`) is only the **client** of the calculator (p. 280).

### 1.6 Transformation services

The most technical implementations — integration, adaptation, translation between contexts — live in **Infrastructure** (p. 280). Vernon refers interfaces, classes, Adapters, and translators to chapter 13. To retain: a transformation service is not a domain service by nature; its **interface** is.

### 1.7 The mini-layer of domain services

- Creating a service layer above ENTITIES and VALUE OBJECTS follows "the precarious path of the Anemic Domain Model" (p. 281).
- Yet it is not forbidden: in **Identity and Access**, the mini-layer genuinely helps (p. 281).
- Boundary never to cross: **transactions and security** are application concerns, handled in Application Services (p. 281).

### 1.8 Tests

- Service tests must reflect **the model's usage by a client**, not only computational correctness (p. 281).
- Four scenarios (p. 281-283): success → non-null `UserDescriptor` with conforming fields; unknown tenant, invalid username, wrong password → `null`.
- The test repository can be complete, in-memory, or mocked; if complete, the transaction must be rolled back at the end of the test (p. 282).
- Methodological admission: "test-first is not an absolute necessity", even though it limits the quality of modeling work (p. 281).

### 1.9 Is failure an exception? (p. 284)

The deciding detail: in all failure scenarios, `UserDescriptor` comes back `null`. It is not negligence — it is a **contract made visible to the client**, who knows exactly what to expect when the user is not authenticated.

The rule behind it: **failing authentication is not an exceptional error, it is a normal possibility of the domain** (p. 284). If it were held to be exceptional, the Service would throw an `AuthenticationFailedException`. Choosing `null` or an exception is deciding whether failure belongs to the normal flow or the degraded flow — and that decision is documented in the test.

Vernon leaves two scenarios explicitly unwritten: the inactive `Tenant` and the disabled `User` (p. 284).

### 1.10 Chapter Wrap-Up (p. 284)

Six takeaways, in the order in which they hold together:

1. **Recognizing a legitimate need for a Service** is the condition for not overusing them — the skill lies in refusal, not creation.
2. **Abusing Domain Services produces an Anemic Domain Model**, a named anti-pattern.
3. The **implementation steps** of a Service follow a general practice, not intuition.
4. *Separated Interface* has **pros and cons**: it isolates, but also adds indirection to maintain.
5. A **complete calculation** in the *Agile Project Management* context serves as running example.
6. The **tests** show the model's usage by a client, not only its correctness.

The announcement of the next chapter names the DOMAIN EVENT as "one of the most recent tactical tools" of DDD (p. 284) — it is the hinge of the book.

---

## 2. DOMAIN EVENT — the past fact as object

**Contemporary definition**: "something happened that domain experts care about" (p. 286). The event is a **full-fledged domain object**, a representation of what occurred (p. 286).

### 2.1 When and why

**Listen to the experts' phrases** (p. 286):

- "When…"
- "If that happens…"
- "Inform me if…", "Notify me if…"
- "An occurrence of…"

It is not the notification that constitutes the event: it is the **fact** someone wants to be informed about (p. 286). Experts can also rank: "if this happens, it is not important; if that happens, it is" (p. 286).

**Four motivations**:

| Motivation | Effect | Page |
|---|---|---|
| Eventual consistency | Removes the need for global transactions (2PC) and respects the one-AGGREGATE-per-transaction rule | 287 |
| Integration between contexts | Events cross BOUNDED CONTEXTS, not only the local model | 302 |
| Replacing batches | Each captured occurrence avoids complex catch-up queries; processing spreads over short sequences | 288 |
| Traceability and analysis | The command history becomes usable | 307-308 |

**Limit**: not all command results deserve an event. Knowing how to **ignore** unimportant facts is as important as knowing how to name them (p. 288). Event Sourcing legitimately makes events more prolific than experts require (p. 288).

### 2.2 Modeling: the past-tense name

The name derives from the **command** that succeeded (p. 289):

| Command | Event |
|---|---|
| `BacklogItem#commitTo(Sprint)` | `BacklogItemCommitted` |
| — | `BacklogItemCommittedToSprint` (acceptable, more verbose) |

Why the short name suffices: in Scrum's UBIQUITOUS LANGUAGE, a backlog item is never "committed" anywhere other than to a sprint (p. 289). The name must say the past: "it is not happening now: it happened previously" (p. 289).

**Properties** (p. 289-291):

- `occurredOn`: mandatory timestamp, imposed by the `DomainEvent` interface (p. 290);
- the identity of the AGGREGATE on which the event occurred, and the identities of the aggregates involved — here `SprintId`, because the requirement says the sprint must be notified (p. 291);
- the useful command parameters and the resulting state, if it helps subscribers;
- `TenantId`, even if it was not a command parameter, because multi-tenancy requires it locally **and** remotely (p. 291).

**Behavior**: an event is **immutable**; constructor with full initialization, read-only accessors (p. 291). Any additional operation must be **side-effect-free**, to protect this immutability (p. 294).

### 2.3 Characteristics borrowed from the AGGREGATE

An event can be created **at a client's direct request**, without resulting from aggregate behavior (p. 294). It is then modeled as an AGGREGATE:

| Borrowing | Consequence | Page |
|---|---|---|
| Boundary and own REPOSITORY | The event is found by query, like a root | 294 |
| Deletion forbidden | It represents a past fact: the repository refuses removal | 294 |
| Generated identity | Recommended to survive changes of form | 295 |
| `equals()` / `hashCode()` | Required when it is a persisted AGGREGATE | 296 |

**Identity: two regimes.**

- *Event_value*: identity can be carried by properties — type, aggregate identities, timestamp (p. 295).
- *Event_aggregate*: unique generated identity, or identity needed for comparison, or publication outside the local context (p. 295-296).

**Why a unique identity outside the local context**: a message can be delivered several times if the sender crashes before acknowledgment (p. 296). Identity allows remote subscribers to **deduplicate** (p. 296). Middleware may provide this identifier in the header; otherwise the sender assigns it (p. 296).

### 2.4 Publication from the model

**Founding prohibition**: never expose the model to messaging infrastructure; it lives in Infrastructure and the model does not couple to it (p. 296).

**Mechanism retained**: a lightweight Observer, called **Publish-Subscribe** (p. 296). Properties:

- no network; subscribers and publisher in the **same process**, on the **same thread**;
- **synchronous** notification, one subscriber after another, all in the **same transaction**, controlled by the Application Service (p. 296).

**Publisher** (p. 297-299):

| Element | Role |
|---|---|
| `DomainEventPublisher` | Lives in a model MODULE without modeling the domain; a simple service provided to AGGREGATES |
| `ThreadLocal` subscriber list | One set of subscribers per request thread |
| `publishing` flag | Prevents nested publication and adding subscribers during dispatch |
| `reset()` | Purges subscribers from a previous request on a recycled thread |
| `subscribedToEventType()` filter | A subscriber answering `DomainEvent.class` receives **all** events |
| `handleEvent()` | Actual delivery |

`reset()` is called by a web filter at the entry of each request (p. 299). Without it, a pool thread would keep the subscribers of the previous request.

**Subscribers** (p. 300-302):

- They are **generally the Application Services**, sometimes Domain Services (p. 300). They subscribe before executing the behavior that publishes, on the same thread (p. 300-301).
- A subscriber can send an email, store the event, or forward it to messaging (p. 301).
- For storage and transmission, prefer **a single specialized component** rather than one Application Service per use case (p. 301).

**Golden rule of the handler**: the Application Service controls the transaction; notification must not serve to modify a **second** AGGREGATE (p. 302). Consistency of other aggregates goes through asynchrony (p. 302).

**Scope**: an event is a **domain-wide** concept, not limited to a BOUNDED CONTEXT; the publication contract must be able to cover the entire enterprise (p. 302).

#### Complete journey of a Domain Event

1. An AGGREGATE executes a command and **creates** the event (past-tense name, `occurredOn`, immutable).
2. It **publishes** via `DomainEventPublisher`; local subscribers are notified **synchronously**, in the same transaction.
3. A subscriber (often an aspect on Application Services) **stores** the event in the **Event Store**, in the same local transaction as the model.
4. A **forwarder** reads unpublished events and builds `Notification` / `NotificationLog`.
5. **Two paths**: a REST resource queried by polling, or a message pushed to a middleware exchange.
6. The remote subscriber **deduplicates** (message identity or last applied notification) and executes **idempotent** behavior on its own model, in its own transaction.
7. The Event Store can then be used to reconstitute aggregates (Event Sourcing), analyze, or undo blocks of changes.

### 2.5 Propagation to remote contexts

The lightweight mechanism stops at the process boundary. Beyond it, an **enterprise mechanism** is needed: ActiveMQ, RabbitMQ, Akka, NServiceBus, MassTransit, commercial products, or home-made REST resources (p. 303). All belong to Publish-Subscribe, with different trade-offs depending on budget, taste, functional and non-functional requirements (p. 303).

**Consistency of the messaging infrastructure.** Two stores must remain **always** consistent: the model's store and the messaging store (p. 303). Three ways (p. 304):

| Mechanism | Advantage | Cost | Page |
|---|---|---|---|
| Shared store | Single local transaction, good performance | Messaging tables live in the same database/schema as the model; sometimes impossible | 304 |
| Global transaction XA / 2PC | Separates the two stores | Special support, cost and mediocre performance, uncertain compatibility | 304 |
| **Event Store** in the model's store | Model/event consistency guaranteed in local transaction; REST stream possible; messaging store private | Forwarder to develop; clients required to deduplicate | 304 |

Vernon chooses the third, without denying the value of the others (p. 304).

**Service autonomy.** An *autonomous service* is a coarse-grained business service, largely independent, possibly with several technical entry points (p. 305). Independence is obtained by **avoiding in-band RPC**: an unavailable or slow RPC makes the caller fail, and the risk multiplies with the number of dependencies (p. 305).

- Asynchronous messaging replaces direct calls (p. 305).
- You do not execute a copy of the distant object: you execute behavior that gives the event **its local meaning** (p. 305).
- Copied data is limited to a few identities; "well designed, Events almost never carry entire objects" (p. 305).
- If the event does not carry enough information for a subscriber, **change the contract**: new version or different event (p. 305).

**When RPC remains necessary**: a legacy system exposing only that; translation of foreign concepts so difficult that extrapolating from several events becomes more complex than the call (p. 305-306). "Do not give in to RPC too easily"; otherwise, accept RPC or have the distant model simplified (p. 306).

**Latency tolerance** (p. 306-307):

- The question is not "is it consistent?" but "**how long** is inconsistency acceptable?".
- Domain experts are best placed to answer (p. 306).
- "Several seconds, minutes, hours, or even days between consistent states are often tolerable" (p. 306).
- Useful test: how did the business work **before computers**? Paper is never immediately consistent (p. 306).
- `TeamActivityApproved` example: the activity is approved weeks before it begins; a delay of a few hours, or a few seconds in normal operation, is acceptable (p. 306-307).
- Some services require high throughput: maximum tolerances must be **known**, and the architecture must meet them, even exceed them; high availability and scalability are designed (p. 307).

### 2.6 Event Store

Six benefits (p. 307-308):

1. **Publication queue** to messaging: the book's main use.
2. **REST stream** of notifications for polling clients.
3. **History** of every executed command: aid to diagnosis. "An Event Store is not just an audit log" — an audit log does not carry the complete result of each command (p. 307).
4. **Trends, forecasts, analytics**: without a store from the start, history is missing when the need appears.
5. **Aggregate reconstitution** (Event Sourcing): apply events in chronological order, with snapshots in blocks (for example 100).
6. **Undoing blocks** of changes: remove, mark obsolete, patch, or insert events.

**Implementation** (p. 308-310):

- An **aspect** intercepts all Application Service methods and subscribes to **all** events (`DomainEvent.class`).
- `EventStore.append()` serializes the event, creates a `StoredEvent`, and saves it.
- `StoredEvent` carries: serialized body, auto-generated sequential identifier, timestamp, concrete type name.
- The example serialization is JSON; the table reserves a lot of room for the body.

The Event Store replaces neither the model nor messaging: it **decouples** the durability of the fact from its dissemination.

### 2.7 Transfer styles

Two styles to make stored events available (p. 312):

**A. REST notification resources** (pull):

- The producer maintains **no subscribers**; nothing is pushed (p. 313).
- The client does `GET` on a known URI and retrieves the **current log**, capped at 20 notifications (p. 313).
- The client interprets each event according to its type, translates it into its context, loads its aggregates, and executes its commands (p. 313).
- **Chronological order mandatory**: applying a recent event before an older one produces bugs (p. 313).
- The current log contains at most 19 notifications; at 20, it is archived (p. 313).
- An **archived log** is immutable: same content on each request; events already added never change (p. 313-314).
- The client tracks the **last applied notification** itself; responsibility lies with the client, not the server (p. 314).
- Navigation through hypermedia links `rel=self`, `rel=previous`, `rel=next` (p. 314-315).
- The current log URI covers the **complete** range (61-80) even if it contains only 61-65: the resource must stay stable for caching (p. 315).
- Cache: current log `max-age=60`, archived `max-age=3600`; the client can use `max-age` as a sleep threshold (p. 316).

**When REST fits**: many consumers interested in the same events from a single producer — it is Publish-Subscribe in *pull* mode (p. 312).

**When REST fails**: one or a few consumers must pull from several producers an ordered sequence of tasks. That is a **Queue**; polling is not suited to it (p. 312-313).

**B. Messaging middleware** (push):

- RabbitMQ, *fanout* exchange (p. 317).
- Required sequence (p. 317):
  1. query unpublished events on this exchange, sorted by increasing identity;
  2. send them one by one;
  3. when the middleware confirms, mark the event as published on this exchange.
- We do **not** wait for subscriber acknowledgment: they may be stopped; each processes in its own time (p. 317).
- Middleware guarantees delivery, not uniqueness (p. 317, 329).

### 2.8 Implementation

**NotificationService** is an **Application Service** (p. 318-319):

- it manages transactional scope in its own data source;
- it asserts that notification is an **application concern**, even though events are born in the model;
- a single implementation, hence no Separated Interface (p. 318).

| Method | Role | Page |
|---|---|---|
| `currentNotificationLog()` | Computes the current log identifier, then builds it | 319-320 |
| `notificationLog(id)` | Rebuilds an archived log from its range | 319-320 |
| `publishNotifications()` | Publishes notifications not yet emitted | 319, 324 |

**NotificationLogId and current computation** (p. 320-321):

- the identifier encodes a range `low,high`, for example `21,40`;
- the current one is computed by `count % 20`; a zero remainder counts as 20;
- `low = count - remainder + 1`, `high = low + 19`: a complete identifier is generated even if the log is not full;
- a log is archived if `high < count`.

**Construction**: `findNotificationLog()` reads `StoredEvent`s between the bounds, builds the `Notification`s (simple type, identifier, timestamp, deserialized event), and fills in self/next/previous links as well as the archive flag (p. 321-322). No `Notification` or log is persisted: they are **built on demand**, hence the importance of caching (p. 322).

**Publication by messages** (p. 324-328):

| Component | Role |
|---|---|
| `PublishedMessageTracker` | Application, not domain: identity, topic/exchange type, last published `StoredEvent` |
| `listUnpublishedNotifications()` | `allStoredEventsSince(lastId)` → events with higher identity |
| `MessageParameters` | Type, notification identifier used as message ID, timestamp |
| `MessageProducer` | Send on the fanout exchange |
| `TimerMBean` + `NotificationListener` | Recurrent triggering of `publishNotifications()` |

Details that matter:

- Message parameters let the subscriber know type, identifier, and date **without parsing** the JSON body (p. 327).
- The producer is not kept open: the connection is re-established on each publication to avoid a permanently inoperative publisher; monitor the cost if reconnection becomes a bottleneck (p. 327-328).
- The timer survives exceptions: administration fixes the infrastructure, publication resumes (p. 328).

**Deduplication** (p. 329-331):

- Causes: subscriber crashes before acknowledgment; publication from the Event Store without shared store or XA (p. 329).
- Typical scenario: three notifications sent, the broker receives them, the service crashes before committing the tracker, recovery resends all three (p. 329-330).
- Solution 1: make the **model operation** idempotent. Often difficult, impractical, or impossible; making the event carry idempotence is also risky (p. 330).
- Solution 2: make the **receiver** idempotent — it refuses an already processed message (p. 330).
- First check whether the middleware provides the function; otherwise track the topic and unique identifier of each processed message (p. 330).
- This tracking does **not** belong to the model: it is a technical workaround (p. 330-331).
- Do not settle for storing only the last identifier: messages can arrive **out of order**; a query "id lower than last" would ignore valid messages, and stale entries must be cleaned up (p. 331).
- In REST, deduplication is simple: keep the last applied notification, logs being in descending order (p. 331).
- In both cases, tracking must be **committed with** the local model changes (p. 331).

### 2.9 Table — a well-formed DOMAIN EVENT

| Characteristic | Rule | Page |
|---|---|---|
| Name | In the **past tense**, derived from the command that succeeded | 289 |
| Language | Terms of the UBIQUITOUS LANGUAGE of the origin context | 289 |
| Timestamp | Mandatory `occurredOn()`, contract of the `DomainEvent` interface | 290 |
| Properties | Identities of the aggregates involved + useful parameters + useful resulting state | 290-291 |
| Multi-tenancy | `TenantId` present even outside command parameters | 291 |
| Immutability | Constructor with complete state, read-only accessors | 291 |
| Behaviors | Side-effect-free, never mutation | 294 |
| Enrichment | Additional state if the subscriber needs it, to avoid the return query | 293-294 |
| Identity | By properties by default; generated if AGGREGATE or comparison | 295 |
| Equality | `equals()` / `hashCode()` if the local context uses them, or if persisted AGGREGATE | 296 |
| Remote publication | Unique message identity for deduplication | 296 |
| Scope | **domain-wide** concept, not only local | 302 |
| Payload | Limited state, never the entire object | 305 |
| Deletion | An Event-AGGREGATE cannot be deleted from its repository | 294 |

### 2.10 Table — the two remote publication paths

| Mechanism | Guarantee | Cost | Page |
|---|---|---|---|
| **REST notification resources** (pull) | Immutable archived logs; descending order by identity; the client applies in chronological order and resumes at the last applied notification | Polling traffic (mitigated by cache), navigation between logs, tracking of the last applied notification on the client side | 312-316 |
| **Messaging middleware** (push, fanout exchange) | Delivery guaranteed by the broker; publication sorted by increasing identity; no waiting for acknowledgment | Middleware to operate, publication tracker, subscriber-side deduplication, reconnections, out-of-order messages | 317, 324-331 |
| *Synchronous RPC* (path refused by default) | Immediate response or caller failure | Temporal coupling; the risk multiplies with each dependency; reserved for legacy or impossible translations | 305-306 |

### 2.12 Chapter Wrap-Up (p. 332)

Four takeaways, covering exactly the chapter's decisions:

1. **Who publishes, who subscribes** — the component map is drawn before the code.
2. **Why and how to develop an Event Store**, and how it is used (p. 316-323).
3. **Two publication paths outside the Bounded Context**: REST notification and messaging middleware — the second being the one carrying guarantees (p. 324-331).
4. **Deduplicating messages** in subscribed systems: delivery is at least once, idempotence is the price (p. 329-331).

---

## 3. MODULE — the named container

**Definition**: "named containers of highly cohesive classes" (p. 333). Java calls them packages, C# namespaces, Ruby modules (p. 333).

### 3.1 Designing with modules

- The goal is **low coupling between classes of different modules** (p. 333).
- The name is a **facet of the UBIQUITOUS LANGUAGE**: "Choose MODULES that tell the story of the system" (p. 334).
- MODULES are "first-class citizens of the model", to be named with as much care as ENTITIES, VALUE OBJECTS, SERVICES, and EVENTS (p. 335).
- Rename boldly; place new concepts in the module that contemporary insight calls for (p. 335).

**Table 9.1 rules** (p. 334-335):

| Rule | Justification |
|---|---|
| Design according to concepts, not types | One module for one or a few cohesive AGGREGATES, if only by reference |
| Name according to the UBIQUITOUS LANGUAGE | DDD's basic goal, and natural consequence of thinking by concepts |
| **Do not** mechanically split by pattern | All AGGREGATES here, all SERVICES there, all FACTORIES elsewhere: that misses DDD's point and stifles creativity |
| Low coupling | Same benefits as for classes; facilitates refactoring and OSGi/Jigsaw splitting |
| **Acyclic** dependencies between peer modules | Make dependency unidirectional: `product` depends on `team`, not the reverse |
| Relax between parent and child | Circularity is tolerable when the parent creates the child and the child references the parent, if only by identity |

**Culinary metaphor** (p. 335): a drawer where knives, screwdrivers, and hammers are mixed is unusable; you organize by use — cutlery together, tools together — never by mechanical property ("everything solid here, everything fragile there"). A module `placesettings` contains `Fork`, `Spoon`, `Knife`, and even `Serviette`; modules `pronged`, `scooping`, `blunt` would help no one (p. 336).

**Do not freeze**: a MODULE is not a static concept; if concepts change shape or name, modules must be created, renamed, deleted (p. 335). The pain of refactoring is less than that of badly named modules (p. 335).

**Deployment modularity**: OSGi bundles and Jigsaw modules are another level — packaging cohesive segments into versioned units. They complement DDD MODULES: it is the well-decoupled DDD modules that make packaging possible (p. 336).

### 3.2 Basic naming conventions

- Hierarchy separated by dots (p. 336-337).
- Root = organization + **reversed** Internet domain name: `com.saasovation` in Java, `SaaSOvation` in C# (p. 337).
- A unique root avoids collisions with third-party modules (p. 337).
- Stay consistent with the convention already adopted by the organization (p. 337).

### 3.3 Conventions for the model

| Level | Form | Comment | Page |
|---|---|---|---|
| Context | `com.saasovation.identityaccess` | Name of the BOUNDED CONTEXT, not the full exact name | 337 |
| Layer | `...identityaccess.domain` | Compatible with Layers and Hexagonal | 337-338 |
| Model | `...domain.model` | Reusable interfaces and abstract classes | 338 |
| Aggregate | `...domain.model.product.backlogitem` | One module per aggregate or cohesive group | 340-341 |
| Services (option) | `...domain.service` | Pair of `domain.model`; risk of Anemic Domain Model | 339 |

**Rejected names**:

- `identityandaccess`, `agileprojectmanagement`: exact, but useless noise (p. 337).
- `idovation`, `collabovation`, `projectovation`: brand names, unrelated to the context, and obsolete at the first marketing change (p. 337-338).

**Why `domain.model` rather than `domain.<concept>`**: we do not develop a domain — that is business know-how — but a **model** of that domain (p. 340). Removing the `model` level saves one line, but cleanly prevents a `domain.service` later (p. 339).

Typical content of `domain.model` (p. 338): `ConcurrencySafeEntity`, `DomainEvent`, `DomainEventPublisher`, `DomainEventSubscriber`, `DomainRegistry`, `Entity`, `IdentifiedDomainObject`, `IdentifiedValueObject`.

### 3.4 Modules of the Agile Project Management context

Three top-level modules: `tenant`, `team`, `product` (p. 340-341).

| Module | Content | Dependencies | Page |
|---|---|---|---|
| `tenant` | `TenantId` (VALUE OBJECT) | None: all depend on it, it depends on none | 340 |
| `team` | `MemberService` + `ProductOwner`, `Team`, `TeamMember` | `TenantId`; `MemberService` is the facade of an ACL to Identity and Access | 340-341 |
| `product` | `Product` + child modules `backlogitem`, `release`, `sprint` | `TenantId`, `TeamId`; `ProductId` in bidirectional relationship with children | 341-342 |

**Details that decide the split**:

- `Team` holds a `ProductOwner` and a collection of `TeamMember`s, all created by `MemberService` (p. 340).
- `MemberService` synchronizes in the background, outside the user request, proactively and eventually consistently; it updates names and emails (p. 340-341).
- The four Scrum aggregates — `Product`, `BacklogItem`, `Release`, `Sprint` — could have fit in `product`. No: with internal entities (`ProductBacklogItem`, `Task`, `ScheduledBacklogItem`, `CommittedBacklogItem`), VALUE OBJECTS, and events, one approaches **60 classes and interfaces** (p. 341).
- Accepted choice: "organization rather than coupling between MODULES" (p. 341).
- The `BacklogItem → ProductId` dependency seems acyclic, but `Product` is the **FACTORY** of `BacklogItem`, `Release`, and `Sprint`: the dependency is bidirectional. Since these are **child** modules of `product`, the rule is relaxed (p. 341-342).
- Alternative discarded: a generic `Identity` type to decouple everything. The coupling gain would open indistinction bugs between identities (p. 342).

### 3.5 Modules of the other layers

| Layer | Modules | Rule | Page |
|---|---|---|---|
| Interface (REST) | `...resources`, `...resources.view` | Resources produce only neutral representations (XML, JSON, HTML); layout comes from another channel | 343 |
| Application | `...application.team`, `.product`, `.tenant` | One module per type of service **if it helps**; otherwise all in `application` | 344 |
| Domain | `...domain.model.*` | See above | 338-341 |
| Infrastructure | Not detailed here | Technical services, adapters, messaging | 273, 280 |

- A resource provider can serve several URIs: sub-splitting waits for the actual inventory (p. 344).
- Identity and Access leaves its few Application Services in the main module; beyond half a dozen, modularize (p. 344).

### 3.6 Module before Bounded Context

- When terminology is **unclear** and one does not know whether a contextual boundary is needed, keep together and separate by **MODULE**, a finer boundary (p. 344).
- This does not mean giving up BOUNDED CONTEXTS: boundaries are justified when linguistics require them (p. 344).
- "A BOUNDED CONTEXT is not a substitute for MODULES" (p. 344).
- Use: modularize cohesive objects, separate the others (p. 344).

### 3.7 Table — naming conventions

| Rule | Counterexample | Page |
|---|---|---|
| Root = organization + reversed domain | No own root: collisions with third-party modules | 337 |
| Segment 2 = name of the BOUNDED CONTEXT | `identityandaccess`: exact but noisy | 337 |
| Never a brand name | `idovation`, `collabovation`, `projectovation` | 337-338 |
| Explicit layer qualifier | `com.saasovation.agilepm.product`: invisible layer | 337-338 |
| `domain.model` as terminal model module | `domain.product`: missing level, `domain.service` impossible later | 339-340 |
| One module per aggregate or cohesive group | 60 classes in `product`: perceived disorganization | 341 |
| Split by concept, not by pattern | `model.aggregates`, `model.services`, `model.factories` | 334 |
| Acyclic dependencies between peers | `team` depending on `product` in return | 334, 340 |
| Circularity tolerated parent/child | Forbidding `product` ↔ `backlogitem` while `Product` creates `BacklogItem` | 341-342 |
| `domain.service` only if justified | Systematic mini-layer: Anemic Domain Model | 339 |
| UI: resources and view separated | Layout in REST resources | 343 |
| Application: module per type of service if useful | One module per class, or all in bulk when there are many | 344 |

---

## Warning signals

| Observed signal | What the book says about it | Page |
|---|---|---|
| A business method "does not know where to go" | Clue of a SERVICE, especially if made `static` on the aggregate | 265 |
| An AGGREGATE calls a REPOSITORY | Practice not recommended; the service may do so | 266, 279 |
| All computations live in services | Anemic Domain Model | 268 |
| The client chains business checks | Business knowledge leaking out of the model | 270-271 |
| An implementation named `XxxImpl` | Either the Separated Interface is useless, or the name is bad | 276 |
| A Domain Service handles transactions or security | Wrong layer: these are application concerns | 281 |
| An event named in the present tense or as a command | The name must state the accomplished fact | 289 |
| An event carries the entire object | Modeling error; contexts copy each other instead of translating | 305 |
| A handler modifies a second AGGREGATE | Violates the one-aggregate-per-transaction rule | 302 |
| A subscriber reloads the source aggregate to know everything | Enrich the event | 293-294 |
| Model and messaging without guaranteed consistency | Incorrect states in one or several models | 303 |
| Publication without deduplication | Duplicates as soon as an acknowledgment fails | 329-331 |
| The Event Store serves only as an audit log | It misses the complete result of each command and analytical uses | 307 |
| Modules split by type of pattern | Modeling creativity goes out | 334 |
| A module named after the brand | Name unrelated to the context, obsolete at the first change | 337 |
| A BOUNDED CONTEXT created because vocabulary is unclear | Try a MODULE first | 344 |
| The last processed message suffices for deduplication | False: messages can arrive out of order | 331 |

## What the book forbids

- **Making a SERVICE the default solution**: excessive use produces an Anemic Domain Model (p. 268).
- **Putting business logic in an Application Service**: it belongs to the Domain Service or the model (p. 267, 279).
- **Calling a REPOSITORY from an AGGREGATE**: the service may, the aggregate may not (p. 266, 279).
- **Letting the client orchestrate rules**: load the tenant, test its state, encrypt the password (p. 271).
- **Naming an implementation with the `Impl` suffix** by reflex (p. 276).
- **Exposing the model to middleware**: it never couples to it explicitly (p. 296).
- **Modifying a second AGGREGATE in an event handler** (p. 302).
- **Publishing without consistency guarantee** between the model store and the messaging store (p. 303-304).
- **Having an event carry the entire object**: the contract must carry meaning, not a copy (p. 305).
- **Confusing Event Store and audit log** (p. 307).
- **Treating REST polling as a queue**: it does not hold a Queue's order (p. 312-313).
- **Tracking only the last processed message** in messaging (p. 331).
- **Splitting modules by type of component**: all aggregates here, all services there (p. 334).
- **Freezing modules**: they are renamed and deleted along with concepts (p. 335).
- **Using a BOUNDED CONTEXT as a substitute for MODULES** (p. 344).
