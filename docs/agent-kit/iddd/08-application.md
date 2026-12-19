# Chapter 14 — Application (p. 509-538)

A domain model lives at the heart of an application, but it is not the whole application. Around it: an interface that lets one see and act, application services that coordinate use cases, an infrastructure that provides technical capabilities. The chapter settles the boundary between these compartments — and this boundary is not a layer boundary in the strict sense, still less an architectural choice. It is a boundary of **responsibility**: what decides belongs to the domain; what orchestrates, authorizes, and decouples belongs to the application; what displays and captures the gesture belongs to the interface; what talks to the database, the queue, or the mail server belongs to infrastructure.

> "A domain model often lives at the heart of an application." (p. 509)

Vernon refuses to impose an architecture. Figure 14.1 "purposely adheres to no typical architecture" (p. 510): it shows only four concern zones and a dependency principle — infrastructure implements the abstractions of the interface, application services, and model, never the reverse. The term *layer* is kept as a **conceptual place**, not an architectural commitment: "It is difficult not to use the term layer" (p. 511), but application services can just as well be a ring, a hexagon, or a capsule on a bus.

The chapter answers five practical questions: how to render domain objects without delivering their structure; how to write an application service that does not steal the model's logic; how to decouple output and serve heterogeneous clients; how to compose several models; how to wire the infrastructure. It does not address the model itself, referred to the rest of the book (p. 511).

> Extraction note: page 538 (*Wrap-Up*) is present in the reference file and summarized at the end of the chapter; no text gap.

---

## 1. What the chapter calls "application" (p. 509-511)

**Operational definition**: "the finest set of components that are assembled to interact with and support a Core Domain model" (p. 510). Four compartments, variable according to the architecture:

| Compartment | Role in the definition | Page |
|---|---|---|
| Domain model | Business core, invariants, concepts | 510 |
| User interface | Presents the model, captures gestures | 510 |
| Application services | Coordinate use-case tasks, transactions, security | 509-510 |
| Infrastructure | Provides technical capabilities (container, persistence, messaging, database) | 509 |

**Application, system, business service.** Vernon uses the three terms "somewhat interchangeably" (p. 510) and refuses to theorize the moment when an application becomes a system. An application depending on other applications or services through integration can be called a system; so can a business service with many technical entry points. The interest of this accepted blur: speaking of common responsibilities without decreeing a useless ontology. To retain for review: do not base a splitting decision on this lexical distinction, which is not normative.

**An API is a user interface.** When an application opens its services programmatically, the interface expands to an API; it is not intended for humans and falls under chapter 13 on integration. Chapter 14 addresses human interfaces, generally graphical (p. 510).

**The rule structuring the whole chapter** is stated at the application services point, but holds for every section:

> "Keep Application Services thin, using them only to coordinate tasks on the model." (p. 521)

In other words: the chapter does not say "put the code elsewhere"; it says **which elsewhere**. All business logic — decision, invariant, significant process — remains in aggregates, Value Objects, or Domain Services. The application orchestrates; it does not decide.

---

## 2. User interface: rendering the domain without delivering it (p. 512-521)

Vernon ranks human interfaces in three categories, "in order of heaviness factors, not popularity" (p. 512): Web request-response (Struts, Spring MVC, ASP.NET), RIA Web (DHTML/Ajax, GWT, YUI, Ext JS, Flex, Silverlight), native clients (Swing, SWT, WPF), the latter possibly being only an HTTP client. Frameworks have no theoretical interest here. Two priority questions run through all of them: "How do we render domain objects onto the glass? And how do we communicate user gestures back to the model?" (p. 512).

### 2.1 The real problem: one view, several aggregates, a single mutation (p. 512-513)

The interface needs **more data than the immediate task**: context information for deciding, selection options. It therefore often renders the properties of several aggregate instances. Yet in most cases the user completes a task that modifies **a single** aggregate of a single type (p. 512-513, figure 14.2).

This imbalance between broad reading and narrow writing is the source of all the options that follow. It must not be confused with an invitation to widen aggregates: the transactional boundary remains that of chapter 10. The interface reads broad; the transaction writes narrow.

### 2.2 Data Transfer Object (p. 513-514)

**Mechanism.** The DTO contains "the entire number of attributes that need to be displayed in a view" (p. 513). The application service reads aggregates through repositories, then delegates to a **DTO Assembler** the mapping of attributes. The interface reads each DTO attribute and renders it. Reads and writes go through repositories.

**Advantages.** The DTO solves lazily loaded collections, because the assembler accesses all necessary parts of the aggregates directly. It also solves physical separation: the DTO is serialized on the business tier, transmitted, and deserialized on the presentation tier (p. 513).

**Trap.** The pattern was born for **remote** presentation. If the presentation tier is not remote, it often produces accidental complexity — YAGNI —, classes resembling domain objects without being them, and additional potentially large objects managed by the JVM (p. 514).

> "If your presentation tier is not remote, this pattern many times leads to accidental complexity" (p. 514)

**Consequence for the model.** Aggregates must be designed so that assemblers can query the necessary data without revealing their internal form. Letting a client navigate deeply into an aggregate couples it to a precise implementation (p. 514). This is exactly the problem the next section attacks.

### 2.3 Mediator: publishing internal state without publishing structure (p. 514-515)

**Mechanism.** The aggregate publishes its state through a **Mediator** interface (double dispatch, callback). The client implements the interface and passes its reference to the aggregate as argument; the aggregate double-dispatches to the mediator. Example: `provideBacklogItemInterest(BacklogItemInterest)` informs tenant, product, backlog item identifier, story, summary, type; `provideTasksInterest(TasksInterest)` publishes task count and detail (p. 514-515).

**Design rule.** "The trick is to not wed the Mediator's interface to any sort of view specification" (p. 514): the interface remains centered on the **aggregate states** of interest to rendering, not on a particular screen. The various *interest providers* can be separate classes, like entity validators.

**Accepted controversy.** "Some will consider this approach completely outside the responsibility of an Aggregate" (p. 515); others see it as a natural extension of a well-designed model. Vernon does not decide: it is a team trade-off. The risk is drift: if the Mediator interface starts following mock-ups, the aggregate becomes a presentation component.

### 2.4 Domain Payload Object (p. 515-516)

**Mechanism.** The DPO is the alternative when DTOs are useless. It contains **references to whole aggregates**, not attributes. The application service reads aggregates through repositories, instantiates the DPO, places the references there; the presentation asks the DPO for references, then asks aggregates for their displayable attributes (p. 515). It takes advantage of a single-JVM architecture, where already loaded aggregates can be reused.

**Advantages.** The DPO is simpler to design, has a smaller memory footprint, and exploits aggregates already loaded in memory. It moves clusters of aggregates between tiers or logical layers through a simple container (p. 515).

**Traps.** Two, both structural:

1. The DPO still requires reading aggregate state. To avoid coupling the interface to the model, reuse the Mediator, double dispatch, or a query interface on the root (p. 516).
2. Lazily loaded objects and collections are **not** resolved by merely collecting references. Yet the transaction, even read-only, is generally committed at the end of the application service method: "any presentation component that references unresolved lazy-loaded objects will cause an exception" (p. 516).

**Fixes.** Eager loading, or **Domain Dependency Resolver**: a Strategy per use-case flow, forcing access to all lazily loaded properties consumed by that flow, **before** commit and DPO return. The Strategy can be hand-coded or use a small expression language navigating by introspection/reflection — reflection reaches hidden attributes, but customizing queries to eager is often preferable (p. 516).

**Operational note.** Using Open Session In View to keep the session open until the view is explicitly set aside: "I consider OSIV harmful" (p. 516, note 3), with the YMMV caveat.

### 2.5 State representations for REST clients (p. 516-517)

If the application exposes REST resources, it must produce state representations. The rule is clear: "It is very important to create representations that are based on use case, not on Aggregate instances" (p. 516). Motivation close to DTOs — also adjusted to the use case — but one should perhaps view the set of resources as a **separate model**: View Model or Presentation Model (p. 516-517).

> "Resist the temptation to produce representations that are a one-to-one reflection of your domain model Aggregate states" (p. 517)

The one-to-one reflection, possibly with links to deeper state, forces clients to understand the domain model and the subtleties of its transitions; abstraction is lost. The representation must say what the use case needs to know, not what the aggregate contains.

### 2.6 Use case optimal repository queries (p. 517)

**Mechanism.** Instead of reading several entire aggregates then composing them into a DTO or DPO, the repository exposes *finders* composing a tailored object, a superset of one or more aggregates. The query dynamically places results into a **Value Object** designed for the use case; the view consumes it directly (p. 517).

**Why a Value Object and not a DTO.** "You design a Value Object, not a DTO, because the query is domain specific, not application specific" (p. 517). The criterion is not transport, it is the nature of knowledge: the query expresses a domain question.

**Relationship to CQRS.** Similar motivations, but the finder queries the unified store through the Repository, not a separate read database in raw SQL. Trade-offs are referred to chapter 12. Warning: "once you start to go down this use case optimal query path, you are so close to CQRS" (p. 517) — it may then be simpler to go all the way to CQRS.

### 2.7 Multiple and disparate clients (p. 517-518)

RIA, thick graphical client, REST services, messaging, test drivers: client types differ, and each wants a different format. The response shown is the **Data Transformer** passed as parameter to the application service; the service double-dispatches on the transformer, which produces the required format (p. 517-518).

Example: `calendarWeek(date, new CalendarWeekXMLDataTransformer())` returns a `CalendarWeekData` whose `value()` gives the format's preferred type — here an XML `String`. Implementations cited cover CSV, DPO, DTO, JSON, text, and XML (p. 518). The text acknowledges that the instance should be injected rather than hard-coded; the example hard-codes it for readability. Another approach, the output port, is announced then addressed with application services.

### 2.8 Rendition Adapters: Presentation Model and user editing (p. 518-521)

Under this title, Vernon groups how to **provide** data (DTO, DPO, state representation) and how to **edit** them. The central pattern is the **Presentation Model** (Fowler), close to Model-View-Presenter / Supervising Controller / Passive View. Its purpose: separate responsibilities between presentation and view (p. 518). It can adapt to any of the previous approaches — DTO, DPO, or Mediator (p. 520).

**Passive views.** The view only handles display and controls. Two ways to render: the view renders itself from the Presentation Model — more natural, with no coupling from the Presentation Model to the view; or the Presentation Model renders the view — more testable, but coupled to the view (p. 519).

**An Adapter, not a veneer.** The Presentation Model hides domain details behind properties and behaviors designed for the view. It does not merely copy attributes: it **derives** indicators from state — enabling a control may depend on several properties, with no one-to-one correspondence. Responsibility for this derivation belongs to it, not to the model (p. 519).

**The concrete gain: getter impedance.** Many Java web frameworks require `getSummary()`, `getStory()`; the model favors fluent, ubiquitous expressions such as `summary()`, `story()`. The Presentation Model adapts one to the other and removes the tension (p. 519-520). It is an example of a technical seam that above all must not contaminate the domain.

**Editions.** The Presentation Model also tracks user changes, in both directions: model to view and view to model. It is not an overload of responsibility, it is its Adapter vocation (p. 520).

**The limit.** It is not a heavy Facade around application services or the domain. When the user clicks "apply", "cancel", or preferably an explicit command, the Presentation Model relays the action — which represents a **minimal Facade** around an application service, not a reimplementation of that service (p. 520-521).

> "we would not want to see several lines of code in the Presentation Model class manage detailed use of the Application Service" (p. 521)

Still less must the Presentation Model "itself act as the Application Service to the domain model" (p. 521): that would exceed its responsibility. The right form is a simple delegation to the Facade doing the bulk of the work, `BacklogItemApplicationService`.

---

## 3. Application services (p. 521-528)

### 3.1 Definition and boundary

> "The Application Services are the direct clients of the domain model." (p. 521)

Their responsibilities come down to four points:

| Responsibility | Content | Page |
|---|---|---|
| Task coordination | One use-case flow, **one service method** | 521 |
| Transaction | ACID transaction control, atomic persistence of transitions | 521, 525 |
| Security | Authorization of use cases | 521, 525-526 |
| Delegation | Entrust the significant process to the model | 526-527 |

> "It is a mistake to consider Application Services to be the same as Domain Services." (p. 521)

The difference must be "stark" (p. 521). A Domain Service carries significant business logic; an application service triggers it and manages the transactional and security envelope. The instruction is to push all business logic into aggregates, Value Objects, or Domain Services, and keep application services thin (p. 521).

### 3.2 Example: `TenantIdentityService` (p. 522-525)

The example interface exposes six operations: provision a tenant, activate it, deactivate it, offer a limited or open invitation, and query a tenant (p. 522). Signatures use model types (`TenantId`, `FullName`, `EmailAddress`, `PostalAddress`, `Telephone`). Direct consequence: the user interface must know these types and depend on them (p. 522).

**Three contract styles**, with explicit trade-offs:

| Style | Advantage | Cost | Page |
|---|---|---|---|
| Domain types | Strong typing, free guards and validations from Value Objects | The UI depends on the model | 522-523 |
| Primitives, `String`, DTO | The UI is blind to the model | Loss of typing and validations; extra DTOs, memory and GC | 522-523 |
| Command objects | Explicit contract, named by operation, serializable | One more class; does not dispense with validation | 523, 527-528 |

Vernon sanctifies no style: "There is not necessarily a right or wrong way. It mostly depends on your tastes and goals." (p. 523). What matters is seeing the cost of coupling and that of artificial types.

**Implementation.** `activateTenant()` and `deactivateTenant()` are annotated `@Transactional`, `tenant()` in `@Transactional(readOnly=true)`. A helper `nonNullTenant()` delegates to `tenant()` and throws `IllegalArgumentException` if the tenant does not exist; it serves as guard for all methods needing an existing tenant (p. 524). The container starts a transaction on invocation, commits on normal return, and generally rolls back on exception depending on configuration (p. 525).

**Security.** `@PreAuthorize("hasRole('SubscriberRepresentative')")` on sensitive methods: activation, deactivation, provisioning. It is declarative security at method level. The interface would hide navigation from an unauthorized user, but "that wouldn't stop a malicious attacker" (p. 526); only the declaration on the service side stops the call. Interface security is comfort, not a boundary.

### 3.3 What the application service must not do: proof through `provisionTenant()` (p. 526-527)

The application service delegates to `TenantProvisioningService`, a Domain Service. The latter:

1. instantiates a new `Tenant` aggregate and adds it to its repository;
2. assigns an administrator to the tenant — which includes the `Administrator` role and publication of `TenantAdministratorRegistered`;
3. publishes `TenantProvisioned` (p. 526).

> "If the Application Service were to do more than step 1, we would be seriously leaking domain logic out of the model." (p. 526)

Steps 2 and 3 are not its responsibility; the three therefore go into the Domain Service. The application service applies Evans's definition — "significant process . . . in the domain" (p. 527) — and limits itself to "managing the transaction, security, and the task of delegating this significant tenant provisioning process to the model" (p. 527).

This is the chapter's most operational boundary test: if an application service method contains a rule, a decision, or a business step beyond simple loading and delegation, logic leaks.

### 3.4 Command objects (p. 527-528)

Nine parameters in `provisionTenant()`: "probably at least a few too many" (p. 527). The answer is the **Command**: encapsulate a request as an object, which allows parameterizing clients, queueing, or logging. Vernon retains everything except *undo*: a Command is practically a serialized method invocation (p. 527).

`ProvisionTenantCommand` uses only primitive types, with a multi-argument constructor and a no-argument constructor plus public setters, to be populated by form-object mappers of JavaBean or CLR frameworks (p. 528). It is not a DTO: it is named after the operation, hence more explicit. It can be passed directly to a service method, or sent to a queue for a **Command Handler**.

> "Consider a Command Handler to be semantically equivalent to an Application Service method, but temporally decoupled." (p. 528)

The gain is throughput and scalability of command processing (p. 528). The cost is temporal decoupling: no synchronous return, no local transaction in the same place.

---

## 4. Decoupled output: the output port (p. 528-530)

The Data Transformer parameterizes output by client. A more radical variant asks the question: what if application services were **always `void`**, with no data return? The answer comes from hexagonal architecture, Ports and Adapters style: a **standard output port**, with as many adapters as client types (p. 529).

`provisionTenant()` becomes a pure command: it obtains the `Tenant` from the Domain Service and writes `this.tenantIdentityOutputPort().write(tenant)`. With Spring, the port is an injected bean; several readers register on it before using the service; each `write()` signals them, and each transforms output with its mechanism — for example a Data Transformer (p. 529-530).

> "Each component only needs to understand the input it reads, its own behavior, and the Port to which it writes output." (p. 530)

It is the same benefit as in any Ports and Adapters, software or hardware. The text links this mechanism to two neighbors: a pure aggregate command method publishing a Domain Event — the publisher is then an output port of the aggregate; and double dispatch on Mediator to read state (p. 530).

**The cost.** Naming query methods becomes difficult. `tenant()` is no longer an appropriate name since it no longer returns the tenant; `provisionTenant()` remains correct because it has become a pure command. `findTenant()` is proposed: finding does not necessarily imply answering (p. 530). Pragmatic conclusion: "each architectural decision we make leads to positive and negative consequences" (p. 530).

---

## 5. Composing several Bounded Contexts (p. 531-532)

A screen may need to compose two or more models: Products, Discussions, Reviews. It is not the same as translating upstream concepts into the downstream model; it is bringing several models together in a unified presentation (p. 531, figure 14.3).

> "The user interface should not be aware that it is composing multiple models." (p. 531)

Two strategies:

| Strategy | Operation | Difficulty | Page |
|---|---|---|---|
| Several Application Layers | Independent UI components per layer, portal-portlet style | Harmonize layers and components along use-case flows | 531 |
| A single Application Layer | It aggregates model objects into cohesive objects for the UI | Risk of becoming an anemic model / Transaction Script | 531-532 |

The second is presented as simpler, because the application layer already handles use cases. Its services are "devoid of business domain logic"; it only aggregates "objects from each model into cohesive ones that the user interface needs" (p. 531). Presentation and application Modules are named according to the **purpose of the composition**, that is, a named context: `com.consumerhive.productreviews.presentation` and `.application` (p. 532).

**The diagnosis that reverses the perspective.** This application layer is in reality "a new domain model with a built-in Anticorruption Layer" (p. 532) — a discount Bounded Context. Its application services merge DTOs imitating an anemic model; it is a Transaction Script approach to the core domain. Hence the real question:

> "Where do we draw the line between composing multiple Bounded Contexts into a single user interface…" (p. 532)

…and creating a clean new Bounded Context, with a unified model? If the unified model is chosen, Modules become `domain.model.product`, `.discussion`, `.review` (p. 532). The decision criterion refers back to Bounded Context criteria and, ultimately, to business benefit; each case must be examined, without arbitrary choice (p. 532).

---

## 6. Infrastructure (p. 532-537)

> "The job of the infrastructure is to provide technical capabilities for other parts of your application." (p. 532)

**Dependency principle.** Infrastructure depends on the abstractions of the interface, application services, and model — never the reverse. When an application service looks for a Repository, it depends only on the model interface and uses the infrastructure implementation (p. 533, figure 14.4). Lookup can be implicit by dependency injection or go through a Service Factory.

Example: `TenantIdentityService.tenant()` calls `DomainRegistry.tenantRepository().tenantOfId(...)`. The service knows only `TenantRepository`; `HibernateTenantRepository` lives in infrastructure (p. 533-534).

**What infrastructure must provide:**

| Capability | Why it is not in the model | Page |
|---|---|---|
| Repository implementations | Storage is not a model responsibility | 534 |
| Messaging, message queues, email | Technical, not business | 534 |
| Special UI components (generated graphics, maps) | Technical rendering, not model | 534 |
| Component container, transaction management, injection | Runtime support | 534-537 |
| Security integration | Authorization mechanism | 526 |

> "Implementations of Repositories are kept in the infrastructure because they deal with storage" (p. 534)

### 6.1 Enterprise component containers (p. 534-537)

Application servers have become a commodity; innovation there is low. One can use EJBs as Session Facades or simple JavaBeans hosted by an inversion-of-control container such as Spring to facilitate use of application services (p. 534). Frameworks have converged; some JEE servers are implemented with Spring — a WebLogic stack trace bears witness, without those classes being part of the application deployment (p. 534). "There are minimal logical differences among the various containers" (p. 534), and the Spring examples transpose.

**Two configuration files**: `applicationContext-application.xml` for application services, `applicationContext-domain.xml` for the model. The `tenantIdentityService` bean can be injected into the UI; the `applicationServiceRegistry` bean offers lookup access to all services. `DomainRegistry` plays the same role for Repositories and Domain Services (p. 535-537). Both paths — Service Factory and injection — are available; the choice is referred to chapter 7 (p. 537).

**Point of vigilance.** The container must not dictate the model. The examples use Spring, but they "would easily carry over to other enterprise container platforms" (p. 534): what matters is the logical symmetry between containers, not the choice of one of them.

### 6.2 Chapter Wrap-Up (p. 538)

Only two takeaways, and they close the loop opened in chapter 4:

1. **DIP applied to the whole application** makes clients depend on abstractions and not on implementation details — which makes the model independent of the container, UI, and storage.
2. **Application servers and component containers have become commodities**: they give the application legs without imposing its structure.

The closing sentence is the book's thesis: one must now be "on solid footing to implement DDD from the carefully crafted domain model all the way to the components of the entire application" (p. 538). Chapter 14 is therefore the junction between the model (ch. 1-12) and infrastructure (Appendix A included): it models nothing, it wires.

---

## 7. Where does this code go?

| Need | Layer | Why | Page |
|---|---|---|---|
| Change a tenant's state (activate, deactivate) | Domain (aggregate) | State transition and invariant | 521, 524 |
| Provision a tenant: create, name an admin, publish events | Domain (Domain Service) | Significant process, three business steps | 526-527 |
| Open and commit a use-case transaction | Application | One flow, one method, one transaction | 521, 525 |
| Check the `SubscriberRepresentative` role | Application (declarative) | Method security; the UI does not protect | 525-526 |
| Find an aggregate by identity | Domain (interface) + Infrastructure (impl.) | DIP; storage is technical | 533-534 |
| Build a screen DTO | Application (assembler called by the service) | The service reads aggregates and delegates mapping | 513 |
| Instantiate a DPO | Application | After reading aggregates, before return | 515 |
| Write an optimal query for a use case | Domain (interface) + Infrastructure | Value Object specific to the business question | 517, 533-534 |
| Adapt `summary()` into `getSummary()` | Interface (Presentation Model) | Framework impedance, not model | 519-520 |
| Track user edits | Interface (Presentation Model / tracker) | View-model round-trip | 520 |
| Publish `TenantProvisioned` | Domain | Business event | 526 |
| Write to an output port | Application | Decoupling output from client | 529-530 |
| Serialize for an XML/JSON/CSV client | Interface / output adapter | Format chosen by client | 517-518, 528-530 |
| Send an email or message | Infrastructure | Technical capability | 534 |
| Generate a chart or map | Infrastructure | Technical UI component | 534 |
| Wire beans, injection, transaction manager | Infrastructure | Container | 535-537 |
| Compose three models for a screen | Application (single layer) | Aggregation without business logic | 531-532 |
| Hide an unauthorized button | Interface | Comfort only, not security | 526 |

---

## 8. Rendering options from aggregate to UI

| Option | Advantage | Trap | Page |
|---|---|---|---|
| DTO + DTO Assembler | Carries all useful attributes; solves lazy loading; crosses a remote tier | Accidental complexity if presentation is not remote; twin classes of the domain; memory/GC | 513-514 |
| Mediator / double dispatch | Publishes state without revealing structure; no deep navigation | The aggregate carries a debated publication responsibility; risk of sticking to views | 514-515 |
| Domain Payload Object | References to whole aggregates; simpler, lighter; reuses existing | Lazy loads not resolved after commit; still requires state reading | 515-516 |
| Use case optimal query | A single Value Object, adjusted to the question; no programmatic assembly | Multiplies finders; very close to CQRS, which may become the better choice | 517 |
| REST state representation | Use-case-oriented contract, suited to clients | 1:1 reflection of the model forces the client to understand aggregates | 516-517 |
| Data Transformer | One format per client, a single service contract | Double dispatch to wire; injection preferable to hard-coding | 517-518 |
| Presentation Model | Adapts the model to the view, derives indicators, tracks edits | Must not become a heavy Facade nor the application service | 518-521 |

**Reading the table.** No option is declared a winner. The choice depends on three variables the text makes explicit: is presentation remote or local; is the read specific enough to deserve a Value Object; are clients single or heterogeneous. DTO remains relevant for a remote tier; it is for a single-JVM application that it is most debated. DPO assumes explicit resolution of lazy loading. The optimal query moves complexity from assembly code to the Repository.

---

## 9. Trade-offs left open

Vernon settles the responsibility boundary, not implementation choices. Five files remain explicitly open:

| Question | What is said | Page |
|---|---|---|
| DTO, DPO, optimal query, or REST representation? | No winner; depends on tier, use case, clients | 513-517 |
| Domain types, primitives, DTO, or Command in signatures? | "Not necessarily a right or wrong way"; tastes and goals | 523 |
| One or several Application Layers to compose? | A single one is simpler, but can become an anemic model | 531-532 |
| Compose or create a new Bounded Context? | Each case is to be examined according to criteria and business benefit | 532 |
| Spring, EJB, other container? | Minimal logical differences; examples transpose | 534 |

The chapter's coherence is elsewhere: whatever the option, **the domain must not depend on rendering, transport, or the container**. It is the only invariant.

---

## 10. Warning signals

- **An application service contains a business `if`, a decision, or a second process step.** It has stopped coordinating; it decides. Test: beyond loading and delegation, logic leaks (p. 526-527).
- **An application service resembles a Domain Service.** The confusion is named as a mistake (p. 521).
- **The interface navigates deeply into an aggregate** to build a DTO or a screen. Coupling to internal implementation (p. 514).
- **A DTO reproduces an aggregate field by field**, or exists while presentation is local. Accidental complexity (p. 514).
- **A DPO is returned then the view touches a lazy collection.** Exception after transaction commit (p. 516).
- **A REST representation mirrors the aggregate**, with links into the interior. The client must learn the model (p. 517).
- **OSIV is used to "fix" lazy loads.** Vernon considers it harmful (p. 516, note 3).
- **The Presentation Model orchestrates several calls, contains rules, or replaces the application service.** It exceeds its Adapter and minimal Facade role (p. 520-521).
- **The interface hides a button without server authorization.** An attacker will call the service directly (p. 526).
- **The composition application layer fills with merged DTOs and transaction script logic.** It has become a discount Bounded Context, with an anemic model (p. 532).
- **Repository implementations, SQL, or mapping live in the domain.** Storage is not a model responsibility (p. 534).
- **The domain imports a container, web framework, or client class.** DIP is inverted (p. 533).

---

## 11. What the book forbids

The chapter formulates few absolute prohibitions; it distinguishes clear prohibitions, strongly discouraged practices, and choices left open. Confusing them would betray the text.

| Verdict | Practice | Formulation and page |
|---|---|---|
| **Forbidden** | Putting business logic in the application service | "seriously leaking domain logic out of the model" (p. 526) |
| **Forbidden** | Confusing Application Service and Domain Service | "It is a mistake" (p. 521) |
| **Forbidden** | Relying on the UI for authorization | "wouldn't stop a malicious attacker" (p. 526) |
| **Forbidden** | Letting the UI know it is composing several models | "should not be aware" (p. 531) |
| **Forbidden** | Putting Repository implementations in the model | "kept in the infrastructure because they deal with storage" (p. 534) |
| **Strongly discouraged** | OSIV | "I consider OSIV harmful" (p. 516) |
| **Strongly discouraged** | One-to-one REST representation of the aggregate | "Resist the temptation" (p. 517) |
| **Strongly discouraged** | Making the Presentation Model a heavy Facade or the application service | "would go well beyond the responsibility" (p. 521) |
| **Strongly discouraged** | DTO by default in local presentation | "accidental complexity" (p. 514) |
| **To decide** | DTO / DPO / optimal query / representation | no winner (p. 513-517) |
| **To decide** | One or several Application Layers | depends on harmonization (p. 531) |
| **To decide** | Compose or create a new Bounded Context | business benefit (p. 532) |

**The positive rule that remains** when everything else is open: the application service is a thin, transactional, secured coordinator; the domain carries decisions; the interface adapts; infrastructure implements behind interfaces. It is this asymmetry — and not an architectural style — that the chapter asks to maintain.
