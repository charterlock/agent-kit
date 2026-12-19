# Chapter 4 — Architecture (p. 113-170)

Architecture is not a catalog of fashionable styles: it is a **means of reducing a risk**, never of adding one. The chapter starts from a sentence by Gehry — "Architecture should speak of its time and place, but yearn for timelessness" (p. 113) — and draws a rule from it: every style must be justified by a real quality requirement, otherwise it is removed. "we must be able to justify every architectural influence in use, or we eliminate it" (p. 113).

The heart of the chapter is a reversal: **the model stays at the center, the architecture turns around it**. Vernon rejects two symmetrical errors: believing that DDD requires LAYERS (the initial error of the SaaSOvation teams) and stacking styles "just in case". "not a grab bag of cool tools we should apply everywhere possible" (p. 114). Architecture is *risk-driven*: it mitigates the probability of failure, it does not manufacture it.

> Extraction note: printed page 170 is not covered by the file, which stops at p. 169. No essential content is missing from the body of the chapter.

---

## 1. The thesis: no architecture without requirements (p. 113-114)

1. **DDD imposes no architecture.** The CORE DOMAIN lives at the heart of a BOUNDED CONTEXT; one or more architectural influences can surround it, some global, others targeted (p. 113).
2. **It is quality requirements that choose.** Without functional requirements — use cases, user stories, model scenarios — no choice is founded. Hence: "employing a use-case-driven architecture approach […] is still applicable today" (p. 113).
3. **Abusing style is a risk.** A poorly justified style adds complexity, hence probability of failure (p. 113).

Vocabulary is set in a note: a **style** describes how to implement an architecture; an **architecture pattern** addresses a particular concern, broader than a design pattern (p. 113, n. 1). Secondary distinction: the essentials are that DDD resides under several influences at once. The chapter does not claim exhaustiveness — Map-Reduce is explicitly left aside (p. 168).

---

## 2. The CIO interview: chronology as argument (p. 115-119)

The device is narrative and accepted: a leap across a decade, a satirical show, "Ka-ching". The author says so — "That was a bit quirky, but helpful" (p. 119). One should not look for figures there, but for a **sequence**: each style arrives when a constraint makes it necessary.

| Step | Constraint | Architectural response | Page |
|---|---|---|---|
| Start | Desktop, a single application tier + central database | LAYERS | 115 |
| SaaS pivot | Subscription, collaborative tools, need for tests | DIP, REPOSITORY behind interfaces, in-memory persistence | 115-116 |
| Mobile | Mobile explosion | REST | 116 |
| Diversification | Federated identity, security, BI, new customers, NoSQL, messaging, cloud | HEXAGONAL / PORTS AND ADAPTERS | 116 |
| Migration | Bringing legacy tools back | SERVICE-ORIENTED, aggregator at the edge of the service, hexagon preserved | 117 |
| Dashboards | Multi-tenant Scrum views, updates on each command and event | CQRS | 117 |
| Distributed processing | Long tasks, risk of timeout | EVENT-DRIVEN, PIPES AND FILTERS | 117 |
| Growth | User base saturates infrastructure | LONG-RUNNING PROCESSES (Sagas), parallelization | 118 |
| Regulation | Obligation to trace each project change | EVENT SOURCING | 118 |

**What the interview demonstrates, and what it does not.** It nowhere quantifies the cost of a bad architecture. It shows the cost of an architecture **not revised**: the desktop designed for a single tier, then the SaaS turn, mobile that "got all over us", the risk of "drowning in complexity" if the distributed aspect is badly handled (p. 115-117). The remedy is constant: introduce **one** style at the moment it solves the constraint. The CIO's conclusion — "It was our blueprint for success" (p. 117) — is an argument of compatibility, not empirical proof.

---

## 3. LAYERS and the dependency rule (p. 119-123)

A pattern considered by many as the ancestor of all, it structures N-tier web, enterprise, and desktop systems. Four layers: **User Interface**, **Application**, **Domain**, **Infrastructure** (p. 119). The rule is unambiguous: "each layer may couple only to itself and below" (p. 120).

| Variant | Allows | Consequence |
|---|---|---|
| **strict** | coupling only to the immediately lower layer | maximum purity, little practiced |
| **relaxed** | any upper layer to any lower layer | the norm, because UI and Application Services need infrastructure (p. 120) |

A lower layer can go up, but **never by direct reference**: only via OBSERVER or MEDIATOR. The upper layer implements an interface defined by the lower layer and passes it as an argument; the lower layer does not know where the implementation resides (p. 120).

**What each layer must do.**

- **User Interface**: view and request handling only, no business logic. Interface validation is not deep validation: rules expressing business knowledge remain in the model (p. 120). A PRESENTATION MODEL prevents the view from knowing domain objects; a user may be another system, hence the OPEN HOST SERVICE (p. 120).
- **Application**: APPLICATION SERVICES, distinct from DOMAIN SERVICES and **devoid of business logic**. Transactions, security, notifications, emails, coordination of AGGREGATES; place for expressing use cases (p. 120-121).
- **Domain**: the model, all business logic. **Infrastructure**: persistence, messaging, SMTP, SMS, frameworks (p. 122).

**The thinness test**: load an AGGREGATE through its REPOSITORY, call a command, possibly create via FACTORY and persist. Anything more complex is a symptom: "domain logic is leaking into the Application Services, and […] the model is becoming anemic" (p. 121).

**The accepted friction point.** A REPOSITORY implementation lives in Infrastructure, *below* Domain: the upward reference violates LAYERS. Three outcomes: hide the technical classes in a domain implementation module (p. 122); implement the interfaces in the Application layer — compliant but "may seem a bit distasteful" (p. 122); invert dependencies. It is this conflict, not a debate on elegance, that pushes SaaSOvation out of LAYERS: the code was "difficult to test" (p. 123).

**On DOMAIN EVENTS**: the Application layer registers subscribers, stores, and relays. The model knows only its own concerns; the publisher remains lightweight, with no dependency on messaging infrastructure (p. 121).

---

## 4. DEPENDENCY INVERSION PRINCIPLE (p. 123-125)

> "High-level modules should not depend on low-level modules. Both should depend on abstractions." (p. 123)

Corollary: "Abstractions should not depend upon details. Details should depend upon abstractions." (p. 123)

**Operational translation**: Infrastructure, which provides low-level services, depends on the interfaces defined by high-level components (UI, Application, Domain). It **rises above** the others on the diagram and implements interfaces defined below it (p. 123-124). Domain and Infrastructure then depend on the model's abstractions; Application, the direct client of Domain, accesses technical implementations indirectly (p. 125). Acquisition is by **Dependency Injection**, **Service Factory**, or **Plug In** — the book uses Spring and `DomainRegistry` (p. 125).

**The observation preparing what follows**: if everything depends on abstractions, the stack collapses — "there are actually no longer any layers at all" (p. 125). A sidebar defuses the quarrel: some see in DIP only two layers, infrastructure on top and the rest below. "Don't worry": HEXAGONAL is the destination (p. 123).

---

## 5. HEXAGONAL or PORTS AND ADAPTERS (p. 125-130)

Cockburn codifies a style whose purpose is **symmetry**: "allowing many disparate clients to interact with the system on equal footing" (p. 125). New client? An ADAPTER translates its input to the internal API. New output mechanism? An ADAPTER translates results to that mechanism. The pattern is now called PORTS AND ADAPTERS; ONION ARCHITECTURE is an "unfortunate alternate name" for the same pattern (p. 125, n. 2).

**The spatial reversal**: no more *front end* / *back end*, but **outside** and **inside** (p. 126). The outside gathers clients and output mechanisms; the inside, the application and the model. Each side is a PORT, input or output: three clients can share HTTP, a fourth uses AMQP (p. 127). The port has **no strict definition** — a flexible concept, and deliberately so. In practice it is almost never implemented: the port is HTTP, the adapter is a servlet or a JAX-RS class; or the port is messaging, the adapter is the message listener translating to the API (p. 127).

**The sizing rule, the chapter's most useful**:

> "The application boundary, or inner hexagon, is also the use case (or user story) boundary." (p. 127)

The inside is split according to functional requirements, **never according to the number of clients or outputs**. The published API is a set of APPLICATION SERVICES, direct clients of the model (p. 127). On the output side, REPOSITORIES are persistence adapters — relational, document, cache, memory — and DOMAIN EVENTS go through a messaging adapter, on a distinct port (p. 128-129).

**The decisive argument: testability.** The core is designed and tested **before** clients and stores exist: test clients before wireframes, in-memory REPOSITORIES before choosing persistence (p. 129). "Significant progress can be made on the core without the need for supplementary technical components" (p. 129). The inside does not leak to the outside (p. 129).

**Migration cost**: low. SaaSOvation migrates from LAYERS: "It wasn't difficult, actually. It just required adopting a slightly different mindset" (p. 129). **Strategic role**: HEXAGONAL is the foundation supporting SOA, REST, EDA, CQRS, DATA FABRIC, even Map-Reduce (p. 129-130). The rest of the chapter assumes it as a backdrop (p. 130).

---

## 6. SERVICE-ORIENTED (SOA): what is SOA, what is a trap (p. 130-133)

SOA "has different meanings to different people" (p. 130); Fowler speaks of "service-oriented ambiguity" (p. 131). Vernon does not disambiguate, he proposes a reading compatible with DDD.

| Erl principle | Statement | Page |
|---|---|---|
| Service Contract | purpose and capabilities expressed by a documented contract | 130 |
| Service Loose Coupling | dependencies minimized, simple mutual knowledge | 130 |
| Service Abstraction | only the contract is published, logic is hidden | 130 |
| Service Reusability | reuse to compose coarser services | 130 |
| Service Autonomy | the service controls its environment and resources | 130 |
| Service Statelessness | state is carried by the consumer, unless it conflicts with autonomy | 130 |
| Service Discoverability | metadata enabling discovery and understanding of the contract | 130 |
| Service Composability | composition into coarser services, whatever the size | 130 |

**The assembly.** These principles combine with HEXAGONAL: service boundary at the far left, model at the center, consumers in REST, SOAP, and messaging. **One** hexagonal system can serve **several** technical endpoints (p. 131) — that is what interests DDD.

**The distinction that counts.** A **business service** can be rendered by any number of **technical services**: REST resources, SOAP interfaces, message types. But "defining a single business service does not equate to defining a single Subdomain or Bounded Context": a business service includes several (p. 132).

**The trap, named.** If a technical endpoint — a REST resource, a SOAP interface, a message type — dictates the size of the BOUNDED CONTEXT, you get tiny contexts, often one root ENTITY of a small AGGREGATE, and "hundreds of such miniature Bounded Contexts in a single enterprise" (p. 132). Technically defensible, strategically disastrous: the UBIQUITOUS LANGUAGE is fragmented (p. 132).

The SOA Manifesto brings two useful values — "Business value over technical strategy", "Strategic goals over project-specific benefits" (p. 133) — while itself being heavily criticized (p. 131, n. 3). They converge with strategic DDD: technical drivers are **secondary** in splitting models. SaaSOvation's lesson: listen to linguistic drivers (p. 133).

---

## 7. REST (Representational State Transfer) (p. 133-138)

Section entrusted to Stefan Tilkov. "REST has become one of the most used, and abused, architecture buzzwords" (p. 133). Three misconceptions, all false: XML over HTTP without SOAP; HTTP + JSON; arguments as URI parameters. The authoritative source is Fielding's thesis (p. 133).

**7.1 REST as an architectural style.** "An architectural style is to architecture what a design pattern is to a specific design" (p. 133-134). A style abstracts common aspects and **imposes constraints**. REST is a **theoretical extrapolation after the fact** from the Web's architecture (p. 134). The RDBMS analogy holds for any API review: a `key`/`value` table is still a DBMS, but you lose queries, joins, sorting, grouping — "we ignore the underlying architectural style to our peril" (p. 134). If you exploit none of HTTP's benefits, another architecture is more honest.

**7.2 Server side** (p. 135-136).

| Aspect | Content | Page |
|---|---|---|
| Resources | meaningful "things", distinct identity; one URI per resource, individually addressable | 135 |
| Representations | XML, JSON, form, binary — the only interaction medium | 135 |
| Stateless | self-descriptive message, no implicit session context; condition of "massive scalability" | 135 |
| Uniform interface | **fixed** set of methods for all objects: GET, PUT, POST, DELETE | 135 |
| Verbs ≠ CRUD | resources encapsulate behavior, not only persisted entities | 135 |
| GET | "safe" operation: read, potentially cacheable | 135-136 |
| Idempotence | GET, PUT, DELETE replayable without harm | 136 |
| HATEOAS | Hypermedia as the Engine of Application State: embedded links, state transitions discovered by the client | 136 |

**7.3 Client side** (p. 136). The client moves by following links in representations, or by being redirected after sending data. Server and client cooperate to dynamically influence distribution. A URI containing host and port, it can land at another application, another host, another company. Ideal model: start from **one** well-known URI, then follow only hypermedia controls — browser behavior, transposable to a programmatic client (p. 136).

**7.4 REST and DDD** (p. 136-138). Forbidden: "it is not advisable to directly expose a domain model via RESTful HTTP" (p. 136) — every model change propagates into the interface, which becomes "more brittle than they need to be" (p. 137).

| Approach | Principle | Cost / limit | Page |
|---|---|---|---|
| Separate context for the interface | Dedicated BOUNDED CONTEXT; resources driven by use cases, built from CORE DOMAIN AGGREGATES | mapping to maintain; "classic" approach, preferred | 137 |
| Model per standard media type | one model per media type (e.g. `ical`), reusable by clients/servers | seen by some as an anti-pattern; = SHARED KERNEL or PUBLISHED LANGUAGE | 137-138 |

Choice criterion: **reusability**. Specialized → approach 1; generally useful, up to official standardization → approach 2 (p. 138).

**7.5 Why REST** (p. 138). Loose coupling maintained; resources, links, and formats can be added without breaking; less fragile system; easier understanding because split into testable, debuggable, separately usable units; mature tooling (URI rewriting, caching). A good choice when you need to be **both** loosely coupled and highly scalable.

---

## 8. CQRS (p. 138-147)

**The problem.** REPOSITORIES struggle to serve display, especially when the UX creates views crossing several types and AGGREGATE instances. "The more sophisticated your domain, the more this situation tends to occur" (p. 138). Three workarounds (p. 138-139): have the client assemble a DTO from several REPOSITORIES; add specialized finders; **degrade the UX** to respect AGGREGATE boundaries — a "mechanical and spartan" interface nobody accepts for long.

**The definition**: CQRS (Command-Query Responsibility Segregation) is the architectural scaling up of Meyer's CQS (command-query separation) principle (p. 139) — "asking a question should not change the answer" (p. 139). At object level: a method that changes state is a command and returns nothing; a method that returns a value is a query and changes nothing (p. 139).

| Element | Traditional model | Command model (write) | Page |
|---|---|---|---|
| AGGREGATE | commands **and** queries | commands only, no getters | 139-140 |
| REPOSITORY | many finders, filters | `add()`/`save()` + a single `fromId()` | 139 |
| Display queries | through the model | dedicated query model (read) | 140 |
| Storage | one | two stores | 140 |

The query model is **denormalized**, without domain behavior, only data for display and reporting (p. 141).

**Client and query processor.** Simple components executing a basic query, without complex layers; connection pool rather than per-client licenses. The DTO vs result set question is decided by cost: DTOs and assemblers without necessity = **accidental complexity** (p. 141).

**Query model.** One table per view type, columns possibly a superset, table views per security role (p. 141-142). But "Be practical": 25 traders subject to SEC restrictions do not justify 25 views, a filter suffices (p. 142). Simple table views cost nothing on write; only **materialized views** cost (p. 142). Most useful point: views are **disposable** — if events are stored, they can be replayed to rebuild a view, or even change persistence technology. "both cheap and disposable" (p. 141).

**The client drives the command.** A command is a serialized packet: behavior name + parameters, mapped to the model's contracts (p. 143). The UX must collect the right data and **lead** to an explicit command; task-oriented inductive design is best (p. 143).

| Handler style | Form | Advantage | Cost | Page |
|---|---|---|---|---|
| Categorized | several methods in an APPLICATION SERVICE | simplicity, easy to maintain | mixed responsibilities | 143 |
| Dedicated | one class, one method | single responsibility, targeted redeployment and scalability | more classes | 143 |
| Messaging | asynchronous command to a dedicated handler | temporal decoupling, resilience | more complex design | 143-144 |

Explicit rule: **no messaging by default**. Start synchronous, switch only if scalability requires it (p. 144). And **decouple handlers from one another**, to allow independent redeployment (p. 144). The handler remains thin: create an AGGREGATE and add it to the REPOSITORY, or load and call a command (p. 144).

**The pivot: the domain event.** Each command ends with the publication of a DOMAIN EVENT, which guarantees the query model update; each event must be rich enough to reconstruct state (p. 144-145). EVENT SOURCING is **not** mandatory: an ORM suffices if the business does not require history, but the event must be published in all cases (p. 145). Two cases without publication: "at-least-once" redelivery of an idempotent operation, message ignored; invalid or unauthorized command, rejected (p. 145).

| Synchronization | Mechanism | Guarantee | Cost | Page |
|---|---|---|---|---|
| Synchronous | same database or schema, same transaction | full consistency | processing time, SLA (*service-level agreement*) threatened | 145-146 |
| Asynchronous | after commit | eventual consistency | unpredictable latency, UX to adapt | 146 |

**Initializing a view** (p. 146): replay history if the Event Store contains the right events; otherwise populate as commands flow; otherwise ETL (*extract, transform, load*) from the command store.

**Eventual consistency, accepted**: "assume not and design for the worst case, where the user interface is never consistent" (p. 146). Three answers: temporarily display the submitted parameters — "a bit of a trick", sometimes the only way (p. 146); display the last-update timestamp of each record (Dahan), "lauded by some […] heavily criticized by others as a hack or artifice", to be validated by acceptance tests (p. 147); push the update (Comet/Ajax Push, OBSERVER, cache subscriptions) or announce that the request is accepted (p. 147).

**The verdict**:

> "CQRS is the right choice when it removes a risk that has a high probability of causing failure if ignored." (p. 147)

If the UI is not complex or does not cross several AGGREGATES, CQRS introduces **accidental** complexity (p. 147). A sidebar targets career motivations: "not to tack on as a cool new style that will strengthen your résumé" (p. 140).

---

## 9. EVENT-DRIVEN ARCHITECTURE (p. 147-163)

Definition retained: an architecture that promotes the production, detection, consumption of, and reaction to events (p. 147). HEXAGONAL is a convenient representation of it — inputs and outputs via messages — and a choice to consider on greenfield (p. 147). Events enter through a PORT distinct from that of other clients, and leave through another, for example AMQP/RabbitMQ rather than HTTP (p. 148).

Among system, enterprise, monitoring, or logging events, it is **DOMAIN EVENTS** that carry the facts to model (p. 148). A received event may have a precise meaning in the receiving context, or none; if it is of interest, its properties are adapted to the API, a command is executed, the model reacts (p. 149). Decoupling is real, **except** for the dependency on the messaging mechanism and the subscribed event types (p. 148): it is the honest limit of the style.

### 9.1 PIPES AND FILTERS (p. 149-153)

The analogy comes from the shell: `cat | grep | wc -l`. Each utility receives a data set, processes it, emits another; initial input and final output have nothing in common anymore (p. 149-150).

| Characteristic | Description | Page |
|---|---|---|
| Pipes are channels | a FILTER receives on an input pipe, emits on an output pipe | 150 |
| Ports connect | which makes HEXAGONAL a natural hosting style | 150 |
| Filters are processors | they can process **without filtering** | 150 |
| Separate processors | granularity obtained through careful design | 150 |
| Low coupling | independent composition, possibly by configuration | 151 |
| Interchangeable | order rearrangeable according to use case | 151 |
| Multi-pipes | reading/writing on several pipes, hence parallelism | 151 |
| Identical filters in parallel | duplicate slow filters for throughput | 151 |

> "an EDA Filter doesn't need to actually filter anything" (p. 150)

**The synthetic example** (p. 151-152): a publisher emits `AllPhoneNumbersListed`; a finder filters on `303` and emits `PhoneNumbersMatched`; a counter emits `MatchedPhoneNumbersCounted`; an executive logs. Each filter has a single responsibility and knows only the events it consumes and produces. Vernon accepts the example's weakness — "ideally not" (p. 153): real use is to break a big problem into manageable steps and let each system do only what it does well. In DDD, step 1 publishes an event from the behavior of an AGGREGATE; the following steps live in other BOUNDED CONTEXTS and modify their own AGGREGATES (p. 153).

Reminder: DOMAIN EVENTS are not mere notifications. "these are not just paper-thin technical notifications" — they model occurrences of business processes and carry identity and meaningful properties (p. 153). Cost: the pipeline is flexible, but not as supple as a command line; in practice it is not reordered often (p. 153).

### 9.2 LONG-RUNNING PROCESSES, called SAGAS (p. 153-159)

The name "Saga" collides with a pre-existing pattern (Garcia-Molina & Salem); Vernon chooses **LONG-RUNNING PROCESS**, abbreviated **Process** (p. 153).

**Mechanism**: add a filter in parallel; an **executive** starts the process, tracks its progress, and knows when it is finished (p. 154). In the example, it must receive **two** completion events before merging results (p. 155).

**Three designs** (p. 155): **composite task** tracked by an executive persisting steps and completeness (the approach developed); **partner AGGREGATES** collaborating, one serving as executive (Helland); **stateless process**, each handler enriching the message, global state living only in the messages.

**The central problem.** If several Processes run in parallel and completions arrive out of order, the executive does not know what to attach them to (p. 155-156). Solution: a unique **Process identity** (UUID) carried by each associated DOMAIN EVENT; it concludes only on equal identities. The executive is itself an ephemeral subscriber (p. 156).

**The tracker.** A state object is created at startup, carrying identity and possibly a timestamp (p. 157), with `isCompleted()`, `hasTimedOut()`, and the counters. A sidebar recommends **merging executive and tracker into an AGGREGATE**: a separate state machine is avoided, and the simplest Process is implemented this way (p. 156).

**Duplicates** (p. 157-158): check the completion record and ignore while acknowledging, or make the state object idempotent. Both support idempotent messaging.

| Timeout | Trigger | Advantage | Named defect | Page |
|---|---|---|---|---|
| Passive | checked on each received completion | no dedicated resource | process active well beyond threshold if an event is missing | 158 |
| Active | external timer (`TimerMBean` JMX) | reliable detection | resources, **race condition** with the late event | 158 |

**The nature of the pattern**: it has "nothing to do with distributed transactions" (p. 159). Each participant therefore remains inconsistent with the others until the final notification:

> "Every system participating in a single instance of a Long-Running Process must be considered inconsistent with all other participants" (p. 159)

Error recovery is essential; if compensation is mandatory, "it could surpass the complexity of designing the success path" (p. 159). Hence the alternative to consider: business procedures tolerating failure, or a workflow (p. 159). Use: legacy integration with high latency, and more generally scalability and availability through distribution and parallelism (p. 159). NServiceBus implements it natively under the name Sagas, MassTransit too (p. 159).

### 9.3 EVENT SOURCING (p. 160-163)

**The gradation of need** (p. 160): creation / last modification / author; then operations and their duration; then an audit log — which remains limited, because it does not show the state **before and after** a given change.

**The guiding analogy**: a version control system. You go back to the first revision, then advance revision by revision. Applied to an ENTITY, then to an AGGREGATE, then to all: you know what caused an instance's creation and everything that happened to it (p. 160).

**Definition**: "every operational command executed on any given Aggregate instance […] will publish at least one Domain Event" describing the result; each event is stored in an EVENT STORE in order; reconstitution replays from oldest to newest (p. 161). Vernon notes that the definition is "a moving target", still debated (p. 161).

**Performance and snapshots.** Replaying hundreds of thousands of events is untenable. A background process serializes the AGGREGATE state at a point in history; you instantiate from the snapshot then replay later events. The threshold (50, 100) is a team heuristic (p. 161-162).

**What it changes** (p. 162): it is a **technical** solution, not a DDD obligation — DOMAIN EVENTS can be published without EVENT SOURCING; it **replaces** the ORM; events, often binary, are not queryable; the REPOSITORY keeps only one read by identity; AGGREGATES having no getters, CQRS is needed, "hand-in-glove". Decisive nuance in a note: CQRS is practicable **without** EVENT SOURCING; "the opposite is not usually practical" (p. 162).

**Technical justifications**: debugging through explicit history; very high throughput (append to a single table); scaling and replication of the query model (p. 162). **Business justifications** (p. 163): **patching** the Event Store with corrective events, built-in audit trail; **undo / redo** by replaying event sets; answering **"what if?"** questions by replaying real history on modified AGGREGATES — another path to BI.

---

## 10. DATA FABRIC and distributed grid (p. 163-168)

Section entrusted to Wes Williams. Relational databases become bottlenecks at very large scale and for "big data" (p. 163). Data Fabric and Grid Computing are not identical but often confused, including by marketing; the chapter retains **Data Fabric**, richer (p. 163, n. 12).

**Fit with the model.** Distributed caches naturally host domain objects and serve as **AGGREGATE STORES**: key = global identity of the AGGREGATE, value = serialized state (p. 164). "their distributed caches easily accommodate the persistence of domain objects" (p. 164) — hence shortened development cycles. Some NoSQL stores play the same role (p. 164, n. 15).

**Replication.** A single-node cache is a single point of failure; a replicated multi-node cache is reliable. Redundancy is chosen according to the probability of simultaneous failure, and you **arbitrate between redundancy and performance** — the number of replicas before full commit weighs on latency (p. 165). Primary and secondaries; primary failure → failover and promotion; return → replication to the former primary, now a secondary (p. 165). Fail-over nodes ensure **guaranteed delivery** of events: updates and events are never lost (p. 165).

**Event-driven fabrics.** Warning: cache-level technical events (reset) or entry events (creation, update) "should not be confused with Domain Events" (p. 165). To publish real DOMAIN EVENTS from AGGREGATES, you often must inherit from a framework type (`EntryEvent`) — "a small price to pay" (p. 165). The publisher places events in a dedicated region, delivered synchronously or asynchronously; the entry is removed once fully acknowledged, which supposes publication to a queue/bus and/or refresh of the CQRS model (p. 166). Subscribers can synchronize other AGGREGATES: eventual consistency is then **guaranteed by the architecture** (p. 166).

**Continuous Queries.** The client registers a query; the Fabric notifies it of changes satisfying it. Natural use: UI components listening to changes affecting the current view (p. 166). The coupling with CQRS is direct: if the query model lives in the Fabric, views no longer have to chase updates, they are refreshed just in time (p. 166) — a direct answer to the latency problem left open in section 8.

**Distributed processing.** The Fabric distributes processing over its replicated caches and aggregates results. The executive of a Process can be a **GemFire Function** or a **Coherence Entry Processor**, executed in parallel and serving as command handlers, with an optional filter on targeted AGGREGATES (p. 167). The client launches execution with filter, arguments, and collector; the aggregator accumulates responses and returns a single response (p. 167-168). Final nuance: "a Process is not of necessity an Event-Driven concept" — it works with other concurrent and distributed approaches (p. 168).

---

## 11. Comparative table of styles

| Style | What it guarantees | What it costs | When the book retains it | Page |
|---|---|---|---|---|
| LAYERS | separation of concerns, downward dependencies | rule violated as soon as a technical REPOSITORY is implemented; code hard to test | simple N-tier systems, one tier + database; a starting point, not a destination | 119-123 |
| DIP | domain and infrastructure depend on domain abstractions | infrastructure *above*; injection/factory to wire; the notion of layers dissolves | as soon as the core must be tested without UI or persistence | 123-125 |
| HEXAGONAL | input/output symmetry, inside that does not leak, testability before any technical choice | boundary discipline, adapters to write, ports with a vague vocabulary | default foundation; greenfield; varied clients | 125-130 |
| SOA | interoperable services, contract, autonomy, composability | semantic ambiguity; tiny contexts if the endpoint dictates the size | several technical services for the same business service | 130-133 |
| REST | loose coupling, scalability, addressable resources, cache, HATEOAS | style to genuinely respect; interface to decouple from the model | many heterogeneous clients; durably exposed system | 133-138 |
| CQRS | optimized views, clean write side, disposable views | two models, two stores, eventual consistency, UX to adapt | complex UI or views crossing several AGGREGATES | 138-147 |
| EDA / PIPES AND FILTERS | message decoupling, parallelism, replaceable steps | dependency on the bus and event types; not very flexible pipeline | distributed processing, collaboration between BOUNDED CONTEXTS | 147-153 |
| LONG-RUNNING PROCESS | completion tracking, distributed parallelism, recovery | eventual consistency, compensation, idempotence, timeouts | long tasks, high-latency legacy, scale-up | 153-159 |
| EVENT SOURCING | complete history, replay, audit, write throughput | replaces the ORM, non-queryable events, snapshots, CQRS almost mandatory | business or legal requirement to trace every change | 160-163 |
| DATA FABRIC | natural persistence of AGGREGATES, replication, guaranteed events, distributed computing | specialized infrastructure, redundancy/performance trade-off | very large scale, big data, Continuous Queries | 163-168 |

---

## 12. CQRS / EDA table

| Mechanism | Problem solved | Named trap | Page |
|---|---|---|---|
| Command/query separation | views crossing several AGGREGATES | accidental complexity if the UI is simple | 139, 147 |
| Dedicated query processor | display queries without the model | superfluous DTOs and assemblers | 141 |
| Denormalized query model | display performance and simplicity | one table per view becomes unmanageable (25 traders) | 142 |
| Table views by role | security on visible columns | expensive `materialized views` on write | 142 |
| Categorized command handler | simplicity | mixed responsibilities | 143 |
| Dedicated command handler | targeted redeployment and scalability | multiplication of classes | 143 |
| Messaging command handler | temporal decoupling, resilience | asynchronous style adopted by default | 143-144 |
| DOMAIN EVENT at end of command | query model update | event too poor to reconstruct state | 144-145 |
| Synchronous update | full consistency | processing time, SLA threatened | 145 |
| Asynchronous update | throughput, store independence | unpredictable latency, UI never sure to be up to date | 145-146 |
| Event replay | new view without ETL | impossible if required events are missing | 146 |
| ETL from the command store | view initializable without an Event Store | lag and transformation complexity | 146 |
| Displaying submitted parameters | hide latency on the first screen | "a bit of a trick", valid only for its author | 146 |
| Freshness timestamp | inform other users | "hack or artifice" for some; tests required | 147 |
| PIPES AND FILTERS | split a large processing task into steps | rigid pipeline, less flexible than a shell | 149-153 |
| Process identity | attach completions to the right process | orphan events if identity is missing | 156 |
| Executive + tracker in an AGGREGATE | avoid a separate state machine | Process tracking becomes a domain model responsibility | 156 |
| Deduplication / idempotent state | multiple delivery | complexity if the bus does not guarantee uniqueness | 157-158 |
| Passive timeout | simplicity | zombie process if an event is missing | 158 |
| Active timeout | reliable detection | resources, race with the completion event | 158 |
| AGGREGATE snapshots | too-long replay | threshold to calibrate, extra storage | 161-162 |
| Patch / undo / what-if | correction, simulation, BI | legal and business implications to accept | 163 |
| Continuous Query + CQRS | views refreshed just in time | dependency on the Fabric | 166 |

---

## 13. Warning signals

| Observed signal | What the book says about it | Page |
|---|---|---|
| A style is chosen before functional requirements | without requirements, no architectural choice is founded | 113 |
| A style is present "just in case" | it must be justified or eliminated | 113 |
| The APPLICATION SERVICE contains business decisions | logic leaks, the model becomes anemic | 121 |
| The UI layer validates deep business rules | these validations belong to the model | 120 |
| A domain object references an infrastructure class | forbidden coupling, even under LAYERS | 122-123 |
| A REST endpoint or a message type defines a BOUNDED CONTEXT | language fragmentation, tiny contexts | 132 |
| The REST API exposes domain objects directly | fragile interface, every change breaks clients | 136-137 |
| CQRS is adopted to "modernize" a simple UI | accidental complexity | 140, 147 |
| Commands become asynchronous from the start | reserve it for scalability needs | 144 |
| A command handler calls another handler | coupling that blocks independent redeployment | 144 |
| The team assumes a view is up to date right after a command | design for the worst case | 146 |
| A LONG-RUNNING PROCESS is treated as a distributed transaction | the pattern has nothing to do with them | 159 |
| Compensation is more complex than the success path | consider a business workflow or failure tolerance | 159 |
| Cache events are taken for DOMAIN EVENTS | explicit and costly confusion | 165 |
| An AGGREGATE exposes getters while EVENT SOURCING is used | you must query otherwise, hence CQRS | 162 |
| EVENT SOURCING is adopted without a tracing need | heavy technical solution, to be justified | 162 |

---

## 14. What the book forbids

1. **Choosing an architecture without functional requirements.** "you cannot determine the necessary software qualities without functional requirements" (p. 113).
2. **Keeping an unjustifiable architectural influence.** The rule is binary: justify or eliminate (p. 113).
3. **Putting business logic in the UI or in the APPLICATION SERVICE.** Either signals an anemic model (p. 120-121).
4. **Coupling core domain objects to infrastructure.** "we should absolutely avoid that altogether" (p. 122).
5. **Letting a technical endpoint dictate the size of a BOUNDED CONTEXT.** It fragments the UBIQUITOUS LANGUAGE (p. 132).
6. **Exposing the domain model directly in REST.** The interface breaks on every internal evolution (p. 136-137).
7. **Making CQRS or asynchrony a default choice.** CQRS is justified only by the sophistication of views, messaging by scalability (p. 140, 144, 147).
8. **Treating a LONG-RUNNING PROCESS as a distributed transaction.** It requires eventual consistency, idempotence, timeouts, and recovery (p. 159).
9. **Confusing technical cache events and DOMAIN EVENTS** (p. 165).

---

## 15. Decision: three questions to ask

- **What risk does this style reduce?** Without an answer, it is removed (p. 113).
- **Which use case defines the boundary?** The inside is split by usage, never by client (p. 127).
- **Which business need justifies the cost?** CQRS and EVENT SOURCING are decided by need, not by technical appeal (p. 147, 162).
