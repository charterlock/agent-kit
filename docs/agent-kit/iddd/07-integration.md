# Chapter 13 — Integrating Bounded Contexts (p. 449-508)

A context is not integrated because two systems "need to talk to each other". It is integrated because a team has chosen a **relationship** on the map, a **medium** for exchange, and a **carrier** for responsibility over duplicated data. Evans had named the patterns; Vernon goes down one level and shows the code, contracts, and failures. The chapter settles three things: the integration mode is a design decision, autonomy has a price, and any foreign information kept locally creates a synchronization debt.

> Extraction note: the supplied file stops at printed page 507, in the middle of a sentence; the end of page 508 is absent.

---

## 1. Three paths, and only two are retained (p. 449-451)

The chapter starts from a simple observation: "there are always several BOUNDED CONTEXTS in a project of significance" (p. 449). The context map has two forms — the drawing and **the code implementing the relationships**. It is the second that the chapter addresses.

**The three paths considered (p. 450)**:

1. **Remote API in RPC** — SOAP, XML over HTTP (which is not REST), or any other procedural style. Easy to understand for someone who calls methods.
2. **Messaging** — message queue or publish-subscribe. Messaging gateways can be seen as an API, but better call them "service interfaces" (p. 450).
3. **RESTful HTTP** — exchange and modification of resources identified by a URI. GET, PUT, POST, DELETE. It is not RPC: one does not call a procedure with parameters.

Two other paths exist — files and a shared database — and the book sets them aside with one phrase: they can "make you old before your time" (p. 450).

**What is retained**: messaging first, REST next. RPC is set aside for a design reason: it offers "less resilience when the goal is to support autonomous services" (p. 451). A system that goes down and was providing an RPC API prevents its dependents from completing their own operations.

| Path | What it gives | What it costs | Page |
|---|---|---|---|
| RPC | familiar procedural style, explicit contract | strong temporal coupling; cascading failure | 450-451 |
| Messaging | autonomy as long as the broker lives; deferred delivery | order not guaranteed, at-least-once delivery, idempotence to build | 469, 477, 501-502 |
| RESTful | open protocol, unlimited resources, natural OHS | no autonomy: the provider must be reachable | 458 |
| Files / shared database | apparent simplicity | coupling and premature aging | 450 |

---

## 2. Distributed systems are fundamentally different (p. 451)

The diagnosis is behavioral before being technical: problems arise when developers "unfamiliar with the principles of distributed systems" ignore their complexity (p. 451). The typical case is RPC, where one imagines that "a remote call is worth a local call" (p. 451). This assumption produces cascading failures from a single unavailable component, even temporarily.

Vernon reformulates the "fallacies of distributed computing" as **principles**, to insist on what must be worked around and planned for, not on the errors of the naive (p. 451):

- the network is not reliable;
- there is always latency, sometimes a lot;
- bandwidth is not infinite;
- do not assume the network is secure;
- topology changes;
- knowledge and policies are distributed across several administrators;
- transport has a cost;
- the network is heterogeneous.

**Design consequence**: no integration can be judged on the happy path alone. One must decide what happens when the peer is slow, absent, or answers twice. It is the chapter's common thread.

---

## 3. Exchanging information across boundaries (p. 452-458)

The exchanged data are "machine-readable structures"; a contract is needed and, possibly, mechanisms to interpret them (p. 452).

### 3.1 Two structuring strategies

**Native serialization**: objects are serialized into a binary format and deserialized at the consumer. This assumes the same language facilities, compatible architectures, and deployment of interfaces and classes on **every** consumer system (p. 452).

**Intermediate format**: XML, JSON, or Protocol Buffers. Each option trades off richness, compactness, conversion cost, version tolerance, and ease of use; some choices weigh heavily with respect to the principle "transport has a cost" (p. 452).

The second can remain coupled if classes are nevertheless deployed and data injected into them. The advantage is handling objects as in the source system; the price is recompiling the consumer at each version, and above all **letting the foreign model in** (p. 452-453).

> "The convenience of shared objects between systems can lead you down a slippery slope." (p. 453)

Declaring the SHARED KERNEL relationship protects nothing: it is a label, not an exemption from designing the boundary (p. 453).

### 3.2 The contract by media type: a PUBLISHED LANGUAGE

The third way consists in defining a media contract (custom media type, RFC 4288 specification or equivalent) that forms a **PUBLISHED LANGUAGE** (p. 453). The specification binds producers and consumers without sharing interface and class binaries.

What is lost, and what is gained:

| Lost | Gained |
|---|---|
| navigation through accessors, type safety on properties | no foreign binary to deploy |
| IDE completion | no recompilation of the consumer at each version |
| functions/methods carried by the `Event` class | inability to call another model's functionality |

Vernon accepts the last point: not having the foreign `Event`'s methods is "not a disadvantage, but a protection" (p. 453). The consumer should care only about **data properties**; its Port Adapters pass them to its model with its own types, and all computation belongs to the producing context, which enriches the event accordingly (p. 453).

### 3.3 The `Notification` structure

SaaSOvation encapsulates each event in a `Notification` (p. 453-454):

- `notificationId` — unique identity;
- `typeName` — fully qualified class name, package included;
- `version` — notification version;
- `occurredOn` — date/time of the contained event;
- `event` — type-specific JSON payload.

The fully qualified name avoids any collision between homonymous events from different contexts (p. 454, 474). Each event type has its specification: `eventVersion`, `occurredOn`, identities (`backlogItemId`, `committedToSprintId`, `tenantId`), then the details.

**Reading without typed deserialization.** A `NotificationReader` reads standard parts in a typed way and specific attributes through XPath-like navigation, properties separated by dots or varargs (p. 455-456). Each attribute is read as a `String` or as its primitive type.

**Versioning.** The notification version and the event version coincide. A consumer can process any notification as if it were version 1; it then never changes when the event evolves. This requires "thinking in terms of version compatibility" and planning intelligent modifications (p. 456). Sometimes impossible, often possible.

**VALUE OBJECTS in events.** Events can carry stable VALUE OBJECTS (`BacklogItemId`, `SprintId`, `TenantId`). Values are frozen in the structure: events are immutable and "eternally fixed", and a new version of a VALUE type does not prevent rereading old notifications (p. 457). Protocol Buffers is more comfortable when versions change often and heavily.

**Honest trade-off.** Deploying classes everywhere and defining a media contract are two defensible options at different stages. The book suggests one can share at startup and move to a decoupled contract in production; in practice, many never make the 180-degree turn (p. 457-458).

---

## 4. Integration through REST resources (p. 458-462)

A context exposing a rich set of REST resources is "a kind of OPEN HOST SERVICE" (p. 458). HTTP methods combined with resources form an open protocol, and the almost unlimited number of uniquely identified resources allows extending the protocol to new needs.

**The limit, stated plainly**: the provider having to be reachable on every operation, this style "does not allow clients to be completely autonomous" (p. 458). If the REST context goes down, its clients can no longer integrate during the outage.

**The partial workaround**: create "the illusion of temporal decoupling" with timers or local messaging (p. 458-459). The system contacts the remote only when a timer expires or on receiving a message; on unavailability, the timer threshold is pushed back, or the message is NAKed so it is redistributed. This shifts to the team the burden of making systems loosely coupled, "but it is a price to pay for autonomy" (p. 459).

### 4.1 Implementing the resource (p. 459-462)

**The initial trap**: exposing the domain model as a graph of linked resources — a tenant, then its users, groups, roles. It seems natural and gives the client maximum flexibility.

**The context-mapping diagnosis**: it is not an OPEN HOST SERVICE. Depending on the size of the shared model, it is "a SHARED KERNEL or a CONFORMIST" (p. 460). These relationships tightly bind the consumer to the consumed model and "run counter to the most fundamental goals of DDD" (p. 460).

**The fix**: think about the integrators' use cases. The OHS definition says "improve and extend the protocol to handle new integration needs" — therefore provide **only what integrators need now**, and understand it by walking through scenarios (p. 460).

The case retained: knowing whether a user plays a given role. Hence a resource `GET /tenants/{tenantId}/users/{username}/inRole/{role}`:

- `200` with representation if the user exists and plays the role;
- `204 No Content` if they do not exist or do not play the role;
- media type `application/vnd.saasovation.idovation+json`.

**The implementation chain** (p. 461-462):

1. `UserResource` is an **Adapter** of the HTTP port provided by JAX-RS, in the Hexagonal architecture.
2. It delegates to `AccessService`, an Application Service, direct client of the model, carrying the task and transaction.
3. `AccessService.userInRole()` loads `User` and `Role` through their repositories, then calls `role.isInRole(user, groupMemberService)`.
4. `GroupMemberService` is a **Domain Service**: it returns to `Role` checks that the role should not carry itself.
5. The response is built from the resolved user and the role name, with a home-made media type.

Nothing of the internal graph is published: only an answer to an integration question.

### 4.2 Implementing the client with an ANTICORRUPTION LAYER (p. 463-469)

The JSON representation is useful, but it will not be consumed as is. In the Collaboration Context, one is not interested in "primitive users and their roles": one is interested in business roles. The fact that another model has `User` and `Role` "is really not in the Collaboration sweet spot" (p. 463).

**The ACL triad** (p. 464):

| Element | Role | Location |
|---|---|---|
| `CollaboratorService` | separated interface, operations `authorFrom`, `creatorFrom`, `moderatorFrom`, `ownerFrom`, `participantFrom` | inner hexagon, domain |
| `TranslatingCollaboratorService` | technical implementation, creates the VALUE OBJECTS | Infrastructure |
| `UserInRoleAdapter` | specialized Adapter: calls the remote resource | Infrastructure |
| `CollaboratorTranslator` | translator: representation → `Collaborator` | Infrastructure |
| `HttpClient` | provided by JAX-RS (`ClientRequest`, `ClientResponse`) | Infrastructure |

The `CollaboratorService` interface "completely abstracts the complexity of remote access and translations" (p. 464). A Separated Interface and an implementation class are used because the implementation is technical and must not reside in the Domain layer.

**The flow**:

1. `ForumService.startDiscussion()` asks for `authorFrom(tenant, identity)`.
2. `TranslatingCollaboratorService` delegates to `UserInRoleAdapter.toCollaborator(tenant, identity, "Author", Author.class)`.
3. The Adapter builds the request, obtains a `200`, or accepts a `204` as absence; any other status throws an `IllegalStateException`.
4. `CollaboratorTranslator` reads `username`, `firstName`, `lastName`, `emailAddress` with `RepresentationReader`, then instantiates the `Collaborator` subtype by reflection.
5. `Author` is an immutable VALUE OBJECT: `identity`, `name`, `emailAddress`.

**The synchronization choice**: no effort is made to keep `Collaborator`s synchronized with Identity and Access. They are immutable and can only be replaced as a whole (p. 468). A name or email change upstream does not propagate. Such changes being rare, the team chose simplicity. The Agile PM context will make the opposite choice and accept the synchronization burden (see §6).

**Variant**: an ACL can be implemented by a REPOSITORY. But REPOSITORIES normally serve to persist and reconstitute AGGREGATES; creating VALUE OBJECTS this way "seems misplaced" (p. 469). To produce an AGGREGATE, a REPOSITORY can on the other hand be a natural source.

---

## 5. Integration through messaging: staying informed (p. 469-476)

Messaging allows a higher degree of autonomy: "as long as the messaging infrastructure remains operational, messages can be sent and delivered even when a system is unavailable" (p. 469). The medium carries delivery; participants do not have to be simultaneously available.

**The case**: Agile Project Management must manage a pool of product owners and team members per tenant. It will not do so alone. Identity and Access creates two `Role`s — `ScrumProductOwner`, `ScrumTeamMember` — and assigns `User`s to them.

**Publication**: `Role.assignUser()` checks non-nullity, membership of the same tenant, adds the user to the group, then publishes `UserAssignedToRole`, enriched with first name, last name, and email (p. 470-471). Every event is added to the context's Event Store before being transmitted to interested parties via RabbitMQ (p. 485).

**The listening foundation**: `ExchangeListener` is an abstract class attaching a queue to a fan-out exchange and registering a consumer. A subclass implements three methods (p. 472-473):

- `exchangeName()` — the exchange to listen to;
- `listensToEvents()` — the desired notification types, as fully qualified names;
- `filteredDispatch(type, textMessage)` — processing, with possible filtering before dispatch.

`TeamMemberEnablerListener` keeps only events whose `roleName` equals `ScrumProductOwner` or `ScrumTeamMember`, extracts attributes, and calls `TeamService.enableProductOwner()` or `enableTeamMember()` with a command (p. 474-475).

**The detail that counts**: `enableProductOwner()` first looks for the `ProductOwner`. If it exists, it activates it; otherwise, it creates it and adds it to the repository (p. 475-476). A user can be assigned, unassigned, reassigned: creation cannot be assumed unique.

---

## 6. "Can you take responsibility for it?" (p. 476-481)

This is the chapter's pivot. By modeling `ProductOwner` and `TeamMember` as AGGREGATES that **retain** information from the foreign `User`, the team took on a burden it poorly measures: "did you realize how much responsibility we just took on?" (p. 476).

The contrast with the Collaboration Context is explicit: there, immutable VALUE OBJECTS, never to be updated, but never updated either. Here, the team chose the opposite trade-off: the AGGREGATES must stay up to date (p. 476).

### 6.1 Disorder is not a theoretical hypothesis

Scenario (p. 476-477): a manager unassigns Joe Johnson by mistake, reassigns him, then unassigns Joe Jones. If the notifications arrive in the order `UserAssignedToRole` then `UserUnassignedFromRole`, Joe Johnson's `TeamMember` remains **stuck in disabled state**. One must fix the database or hack to reactivate it.

The cause: arrival order is assumed to be the order of facts. It is not guaranteed.

### 6.2 The workaround: time in the command

Each command carries `occurredOn`. `TeamMember.disable(asOfDate)` and `enable(asOfDate)` consult a `MemberChangeTracker` (p. 478):

- `canToggleEnabling(asOfDate)` permits the operation only if the last toggle is **earlier** than the requested date;
- if the operation passes, a new tracker is created with `enablingOn(asOfDate)`;
- the same mechanism exists for `PersonNameChanged` and `PersonContactInformationChanged` (`nameChangedOn`, `emailAddressChangedOn`).

An additional detail for email: one also checks that the address actually changed. Otherwise, an out-of-order event carrying a real change would be ignored (p. 479).

**Two benefits in one**: the tracker makes operations **idempotent**; redundant deliveries are ignored (p. 479). An implementation detail remains hidden inside the AGGREGATE boundary: the client only knows the obligation to provide `occurredOn` (p. 480).

**External justification**: Vernon links this choice to Pat Helland, "Activities: Coping with Messy Messages", section 5 (p. 480).

### 6.3 What duplication forces you to monitor

For the only attributes kept in `Member`, one must already react to (p. 480):

- `PersonContactInformationChanged`
- `PersonNameChanged`
- `UserAssignedToRole`
- `UserUnassignedFromRole`

And others just as important exist:

- `UserEnablementChanged`
- `TenantActivated`
- `TenantDeactivated`

Hence the rule: "it is preferable to minimize, or even completely eliminate, duplication of information between BOUNDED CONTEXTS" (p. 480). SLAs can make remote reading on each need impractical — that is a legitimate motivation for keeping name and email locally. But the goal remains to reduce the foreign scope for which one becomes responsible: "it is integrating with a minimalist mindset" (p. 481).

**What can be duplicated without remorse**: tenant and user identity. It is necessary to any integration, and "identity can be shared safely because it is immutable" (p. 481). Soft delete and AGGREGATE deactivation guarantee that referenced objects never disappear.

**Important nuance**: enriching events is not forbidden. They must carry enough information for the consumer to know what to do. The distinction is between **computing a state from the event** and **keeping that state by synchronizing it** with the system of record (p. 481).

---

## 7. Long-running processes and responsibility avoidance (p. 481-493)

The metaphor is that of the teenager: they want the parents' car, but refuse insurance, gas, and the mechanic. Here, one plays with a **Long-Running Process** while refusing the "painful responsibilities" of duplication: "let the system of record manage its own information" (p. 481).

### 7.1 The "Create a Product" case

Precondition: collaboration is enabled. The user enters product information, requests a discussion, then creation. The system creates the Product with a Forum and a Discussion (p. 481-482).

The chapter notes that the `Discussion` concept was refined into two VALUE OBJECTS — `ProductDiscussion` and `BacklogItemDiscussion` — for local type safety. It is **not** to distinguish the homonymous aggregate in the Collaboration Context: the context sufficed. The decision comes from the needs of the isolated local model (p. 482).

### 7.2 Availability states

`DiscussionAvailability` is (p. 484):

- `ADD_ON_NOT_ENABLED`;
- `NOT_REQUESTED`;
- `REQUESTED`;
- `READY` — completion state, forbidden at construction.

`ProductDiscussion.fromAvailability()` refuses `READY` and creates an undefined `DiscussionDescriptor`. If the state is `REQUESTED`, the `ProductDiscussion` is born in `PENDING_SETUP` (p. 484).

The `Product` constructor publishes `ProductCreated` with an `isRequested()` boolean. `requestDiscussion()` publishes `ProductDiscussionRequested`, with the same properties, which lets the same listener handle both (p. 485-486).

**Why publish even if the request cannot be satisfied?** Because the request took place. It is up to listeners to decide whether to act; an `isRequestingDiscussion` at `false` can signal a problem or an add-on being installed, and justify intervention, for example an email to the administrator (p. 487).

### 7.3 Who listens to what

- `ProductDiscussionRequestedListener` listens to `ProductCreated` and `ProductDiscussionRequested` on the Agile PM exchange; it sends `CreateExclusiveDiscussion` to the Collaboration Context (p. 487-489).
- `ExclusiveDiscussionCreationListener` receives the command and calls `ForumService.startExclusiveForumWithDiscussion()` (p. 489-490).
- `DiscussionStartedListener` listens to `DiscussionStarted` on the Collaboration exchange and calls `ProductService.initiateDiscussion()` (p. 490-491).
- `Product.initiateDiscussion()` transitions only if the state is `REQUESTED`; it moves to `READY` with the `DiscussionDescriptor` (p. 492).

No response message: the response is an **event** (`ForumStarted`, `DiscussionStarted`) published by the downstream context. The conversation is asymmetric, carried by facts.

### 7.4 The design question the book asks

Why does the Agile PM context listen to a **local** event rather than letting the Collaboration Context listen to `ProductCreated`? The factors (p. 489):

- should an upstream context listen to a downstream context, and do these notions make sense in event-driven architecture?
- does `ProductCreated` have meaning for Collaboration?
- how many other contexts will want the same support with their own events?
- do we want to burden Collaboration with supporting any foreign event as a creation command?

The practical answer comes later: keeping local listening makes it possible to **install process management** in the context that needs it, and to decouple `ProductCreated` from `CreateExclusiveDiscussion` (p. 495-496).

### 7.5 Idempotence before refinement

`initiateDiscussion()` is idempotent through state: if the discussion is already `READY`, it is no longer transitioned. "The simple fact that the discussion is `READY` tells us everything we need to know" (p. 493). No `ProductChangeTracker` is needed here. The explicit assumption: a repeated command is probably a redelivery, since the medium delivers at least once.

---

## 8. Process state machines and timeout tracking (p. 493-503)

A process depending on a medium may remain unfinished. The chapter then introduces a reusable object: `TimeConstrainedProcessTracker`.

**Its nature**: it is not part of the CORE DOMAIN; it is a reusable technical subdomain (p. 493). It monitors processes whose allotted time expires, allows retries at fixed intervals, and may end in a full timeout after zero retries or after a set number.

**Its persistence**: trackers are isolated, in a one-to-one relationship with their process, hence little subject to concurrency conflicts. On conflict, messaging retries help: an exception during delivery causes a NAK, hence RabbitMQ redelivery (p. 493).

**The event**: at each retry interval or on full timeout, the tracker publishes a `ProcessTimedOut` subtype — here `ProductDiscussionRequestTimedOut`. The listener queries `hasFullyTimedOut()`, `allowsRetries()`, `retryCount()`, `totalRetriesPermitted()`, `totalRetriesReached()` (p. 494).

### 8.1 The setup

1. `ProductService.startDiscussionInitiation()` creates a `TimeConstrainedProcessTracker`: 5 minutes between retries, 3 retries, timeout event name (p. 495-496).
2. The tracker is persisted; its `processId` is set on `Product.discussionInitiationId`.
3. A background timer calls `ProcessService.checkForTimedOutProcesses()`, which selects `allTimedOut()` and calls `tracker.informProcessTimedOut()` (p. 496).
4. `ProductDiscussionRetryListener` receives the event: full timeout → `timeOutProductDiscussionRequest()`; otherwise → `retryProductDiscussionRequest()` (p. 497).
5. The retry finds the `Product` by `discussionInitiationId` and requests the discussion again (p. 499-500).
6. On success, `initiateDiscussion()` finds the tracker and calls `completed()`. The tracker will no longer be selected (p. 501).

**Compensation**: on full timeout, an email is sent to the product owner, then `Product.failDiscussionInitiation()` resets `discussionInitiationId` to `null` and moves the discussion to `FAILED` — a state added for the occasion (p. 498-499).

**Acknowledged defect**: `failDiscussionInitiation()` does not publish `DiscussionRequestFailed`. The team notes that emails should perhaps result from such an event, especially if email sending fails in turn (p. 499).

### 8.2 The design flaw, in three points (p. 501-502)

The book explicitly lists three problems:

1. **Retries duplicate the command.** At-least-once delivery guarantees that `CreateExclusiveDiscussion` arrives; a single retry causes several sends, hence several attempts to create the same Forum and Discussion. Uniqueness constraints prevent actual duplicates, but "benign" errors pollute logs. Should periodic retries be disabled while keeping the full timeout?
2. **The real remedy is idempotence.** RabbitMQ can deliver the same message several times even if it was sent once. Collaboration Context operations must be made idempotent, which removes repeated attempts and log noise.
3. **Sending can fail.** If sending `CreateExclusiveDiscussion` fails, creation will never be requested. You must retry until success: throw an exception from `filteredDispatch()` to cause a NAK and redelivery of the event, or retry sending — possibly with "Capped Exponential Back-off". An offline broker can fail for a long time: combining NAK and retries is probably the best compromise.

**The fix**: `ForumService.startExclusiveForumWithDiscussion()` first looks for the Forum and Discussion by their unique `exclusiveOwner` attribute, and creates them only if absent (p. 502-503). "A few lines of code" suffice to make event processing much better.

---

## 9. Designing a more sophisticated process (p. 503-506)

When several completion steps are needed, a more elaborate state is required. The `Process` interface exposes (p. 503-504):

- `ProcessCompletionType`: `NotCompleted`, `CompletedNormally`, `TimedOut`;
- `allowableDuration()`, `totalAllowableDuration()`, `currentDuration()`;
- `canTimeout()`, `isCompleted()`, `isTimedOut()`, `didProcessingComplete()`;
- `informTimeout(Date)`, `processCompletionType()`, `processId()`, `startTime()`, `timedOutDate()`;
- `timeConstrainedProcessTracker()`, `totalRetriesPermitted()`.

`totalAllowableDuration()` equals the simple duration if no retry is permitted, otherwise the duration multiplied by the number of retries (p. 504).

**Key point**: a `Process` can have several steps. The test `TestableTimeConstrainedProcess` requires `confirm1()` **and** `confirm2()` before marking completion. `completenessVerified()` is the local definition of "finished"; `completeProcess()` does nothing while it is false (p. 505-506).

**The role of `AbstractProcess`**: it implements `Process` and serves as an **Adapter**, which makes developing a sophisticated process much simpler. Since it extends `Entity`, an AGGREGATE can be a `Process` — for example `Product` could inherit from `AbstractProcess`, even if the present case does not need it (p. 506).

**What this shifts**: responsibility for completion moves from the listener to the process model. The listener no longer decides "it is over"; it transmits a fact, and the Process object knows whether all its steps are confirmed.

---

## 10. When messaging or your system is unavailable (p. 507-508)

"No approach is a panacea" (p. 507). Messaging sometimes goes down. Three situations, three workarounds.

**The broker is offline.** Publishers can no longer send. Attempts must be backed off until return, spaced further apart than in normal operation — "up to 30 seconds or a minute between retries" (p. 507). If the system has an Event Store, events continue to be queued and will leave when the medium returns.

**Consumers are not re-registered.** On recovery, will listeners be automatically reactivated, or will one have to resubscribe? If automatic recovery is not supported, consumers must be re-registered. Otherwise, the context "no longer receives the necessary notifications" and this is "a type of eventual consistency that must be avoided" (p. 507).

**Your system has been unavailable for a long time.** Durable exchanges and queues have accumulated undelivered messages. On restart, processing the backlog can take a long time. Few remedies: target limited downtime objectives, a "live" deployment scheme, and redundant clustered nodes so that losing a node does not make the system unavailable (p. 507).

> The text stops here in the supplied file ("Still, there…"), page 507. The end of page 508 is missing.

---

## 11. Decision table — which mode for which map relationship

The chapter does not prescribe one mode per map pattern; it shows the mode **once the relationship is chosen**, and points out disguises. The rows below do not go beyond what it says.

| Map relationship | Appropriate integration mode | What the book says about it | Page |
|---|---|---|---|
| **OPEN HOST SERVICE** (upstream) | RESTful resources with URIs, operations derived from GET/PUT/POST/DELETE | "A rich set of REST resources is a kind of OPEN HOST SERVICE"; open and extensible protocol | 458 |
| **OPEN HOST SERVICE** (upstream) | Event notifications on an exchange, subscription by type | Each event is published to interested parties via messaging; the fully qualified type avoids collisions | 469, 474 |
| **ANTICORRUPTION LAYER** (downstream, REST source) | HTTP client + ACL: Separated Interface, Adapter, Translator | The `CollaboratorService` / `UserInRoleAdapter` / `CollaboratorTranslator` triad translates the representation into local VALUE OBJECTS | 463-467 |
| **ANTICORRUPTION LAYER** (downstream, messaging source) | Listener + `NotificationReader` + local Application Service | The listener filters, extracts attributes, dispatches a command to the local model | 473-476 |
| **PUBLISHED LANGUAGE** | Custom media type + specification of `Notification` and events | The contract binds producers and consumers without sharing binaries | 453-455 |
| **SHARED KERNEL** | Classes and interfaces deployed in each system | Possible, but "slippery slope"; the label does not protect against the foreign model | 453 |
| **CONFORMIST / SHARED KERNEL** (undergone) | Direct exposition of the domain model as linked resources | It is not an OHS: it is a SHARED KERNEL or a CONFORMIST, to avoid if possible | 460 |
| **CUSTOMER/SUPPLIER, PARTNERSHIP, SEPARATE WAYS** | Not addressed by this chapter | The chapter addresses the technical "how", not negotiation nor the absence of relationship | — |

**Reading rule**: an OHS exposes **integration use cases**, not a model graph. A REST client without ACL consumes a representation, not a model. A listener without idempotence assumes an ideal medium.

Vocabulary note: Vernon explicitly calls the REST exposure "a kind of OPEN HOST SERVICE" (p. 458). For messaging, he describes the same upstream role — publishing facts to interested parties — without using the term; the corresponding row is therefore a reading, not a quotation.

---

## 12. Table of responsibilities in a long-running process

| Responsibility | Carrier in the book | What it holds | Page |
|---|---|---|---|
| Decide that a discussion is requested | `Product` (constructor or `requestDiscussion()`) | publishes `ProductCreated` / `ProductDiscussionRequested` with `isRequested()` | 484-486 |
| Start tracking and set parameters | `ProductService.startDiscussionInitiation()` | creates and persists the tracker, sets `discussionInitiationId` | 495-496 |
| Execute the remote creation | `ForumService.startExclusiveForumWithDiscussion()` | creates Forum and Discussion if absent (idempotence) | 490, 502-503 |
| Track process state | `Product` + `TimeConstrainedProcessTracker` | `DiscussionAvailability` state, `processId`, deadlines | 493-496 |
| Decide retry or abandon | tracker (`informProcessTimedOut()`), listener (`hasFullyTimedOut()`) | number of retries, full timeout | 494, 496-497 |
| Retry the request | `ProductService.retryProductDiscussionRequest()` | finds the `Product` by `discussionInitiationId` | 499-500 |
| Compensate failure | `Product.failDiscussionInitiation()` + email to product owner | `discussionInitiationId = null`, `FAILED` state | 498-499 |
| Declare completion | `ProductService.initiateDiscussion()` | `tracker.completed()` after `DiscussionStarted` | 501 |
| Carry the truth | system of record of each context | `User`/`Role` on Identity side, `Discussion` on Collaboration side | 480-481 |
| Decide to keep a foreign datum | the downstream context's team | accepts synchronization, or chooses immutability | 468, 476, 480-481 |

**The row to retain**: the downstream context can decide not to copy (immutable VALUE OBJECT) or to copy (synchronized AGGREGATE). In the second case, it becomes responsible for order, duplicates, and completion.

---

## 13. Table of failures

| Failure | Consequence | Workaround named by the book | Page |
|---|---|---|---|
| An RPC system goes down | dependents can no longer complete their own operations; cascade | messaging for autonomy; avoid RPC between autonomous services | 451 |
| The REST provider is unavailable | clients can no longer integrate during the outage | timer or local messaging to simulate temporal decoupling; back-off; NAK | 458-459 |
| Notifications arrive out of order | a `TeamMember` stays stuck in the wrong state | `occurredOn` + `MemberChangeTracker` (temporal comparison) | 477-479 |
| The medium delivers several times | operations replayed, duplicates or benign errors | idempotence; change tracker; `READY` state guard | 479, 493 |
| Process retries duplicate the command | several attempts to create the same Forum/Discussion | make the operation idempotent (`startExclusiveForumWithDiscussion`) | 501-503 |
| Sending the command fails | creation is never requested | exception in `filteredDispatch()` → NAK → redelivery; retry; Capped Exponential Back-off | 502 |
| The process remains unfinished | product without discussion, silence | tracker, fixed-interval retries, full timeout | 493-497 |
| Full timeout occurs | the product would remain waiting indefinitely | email to product owner + `failDiscussionInitiation()` → `FAILED` | 498-499 |
| The broker is offline | publishers blocked | back-off up to 30 s or 1 min; Event Store keeps the queue | 507 |
| Consumers do not re-register | the context receives nothing more, undergone eventual consistency | explicit re-registration of consumers on return | 507 |
| The system was stopped for a long time | durable message backlog to process | limited downtime objectives, "live" deployment, redundant cluster | 507 |

**What the table does not say**: there is no single workaround. NAK, retry, and back-off shift the pressure; they remove neither duplication nor the need for idempotence.

---

## Warning signals

| Observed signal | What the book says about it | Page |
|---|---|---|
| A remote call is treated as a local call | basic assumption of cascading failures | 451 |
| Two autonomous services integrate via RPC | "less resilience"; an outage blocks dependents | 451 |
| The other context's classes and interfaces are deployed everywhere | recompilation at each version and "slippery slope" of the foreign model | 452-453 |
| Class sharing is justified by the SHARED KERNEL label | the label does not compensate; design matters | 453 |
| A REST API exposes the model graph (tenant → users → groups → roles) | not an OHS: it is a SHARED KERNEL or CONFORMIST | 460 |
| The REST client consumes the representation as is | the foreign model enters without translation; no ACL | 463 |
| The REST client assumes the provider will always be there | no autonomy; plan for timer, back-off, or messaging | 458-459 |
| A local AGGREGATE keeps foreign attributes "just in case" | accepted synchronization burden; "integrate with a minimalist mindset" | 476, 480-481 |
| A listener assumes the arrival order of notifications | a user can remain stuck in the wrong state | 477 |
| A listener is not idempotent | redeliveries produce errors, even "benign" | 479, 502 |
| A long-running process has neither tracker nor timeout | it may never finish, without anyone knowing | 493 |
| A timeout compensates nothing | the object remains waiting for a discussion that will not arrive | 498-499 |
| A command send failure is not retried | the remote request is never made | 502 |
| After a broker outage, no one checks consumers | the context becomes deaf to its dependencies | 507 |
| A restart is assumed sufficient after a long outage | durable backlog to consume, uncontrolled delay | 507 |

---

## What the book forbids

- **Exposing one's domain model as an integration API.** A REST resource publishing the model graph is a disguised SHARED KERNEL or CONFORMIST, "to avoid if possible" (p. 460).
- **Confusing remote call and local call.** It is the illusion that produces failure cascades (p. 451).
- **Choosing RPC as the default medium for services meant to be autonomous.** It offers "less resilience" and a dead system blocks its dependents (p. 451).
- **Believing that a SHARED KERNEL label makes class sharing safe.** "Convenience… can lead you down a slippery slope" (p. 453).
- **Calling methods of foreign objects.** The consumer should care only about data properties; foreign model functions are a danger, not a service (p. 453).
- **Assuming messages arrive in order.** The Joe Johnson case is the demonstration; `occurredOn` and a tracker are needed (p. 477-479).
- **Assuming single delivery.** The medium delivers at least once; any operation behind a listener must be idempotent (p. 479, 501-502).
- **Leaving a non-idempotent operation in the downstream context.** Process retries will replay it; it is the "design flaw" the book fixes in `ForumService` (p. 501-503).
- **Copying foreign information without accepting its synchronization.** Identity duplication is necessary and safe; attribute duplication is a responsibility (p. 480-481).
- **Counting on consumers reappearing automatically.** Without re-registration, the context stops receiving its notifications (p. 507).
- **Believing a long-running process finishes because the message left.** Without tracker, retry, or timeout, completion is not guaranteed (p. 493).

---

## What the chapter adds to reading Evans

Evans gave the patterns and the map. Vernon adds three operational things:

1. **The medium is a choice of relationship.** OHS does not mean "expose the model"; ACL does not mean "wrap a call"; PUBLISHED LANGUAGE does not mean "XML schema".
2. **Responsibility is the duplication criterion.** Identity: shareable because immutable. Attributes: copyable only if one accepts order, duplicates, and synchronization.
3. **Autonomy is built, not declared.** Timer, NAK, retry, tracker, idempotence, re-registration: these are named mechanisms, each with its page and cost.

The phrase summarizing the chapter is not a pattern definition: "it is integrating with a minimalist mindset" (p. 481).
