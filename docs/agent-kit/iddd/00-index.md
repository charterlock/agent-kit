# IDDD — reading map

Working reference for agents that **implement** a DDD model: splitting into contexts, aggregates, events, persistence, integration.

**Source**: Vaughn Vernon, *Implementing Domain-Driven Design*, Addison-Wesley, 2013. **657-page** PDF. The cited page numbers (`p. 354`) refer to this PDF; **printed page = PDF page − 43** (PDF 397 = p. 354). The book is read after Evans: it assumes the patterns are known and puts them to work.

## What this kit contains

| File | Chapters | Content | Pages |
|---|---|---|---|
| `01-strategic-modeling.md` | 1-3 | DDD as an investment, ANEMIC DOMAIN MODEL, UBIQUITOUS LANGUAGE, DOMAIN and SUBDOMAIN, BOUNDED CONTEXT, CONTEXT MAP | 1-112 |
| `02-architecture.md` | 4 | Layers, Dependency Inversion, Hexagonal, SOA, REST, CQRS, Event-Driven Architecture, Event Sourcing, data fabric | 113-170 |
| `03-entities-value-objects.md` | 5-6 | Identity and when to generate it, ENTITY, validation, VALUE OBJECT, persisting values | 171-264 |
| `04-services-events-modules.md` | 7-9 | SERVICE, DOMAIN EVENT (publication, propagation, event store), MODULE | 265-346 |
| `05-aggregates.md` | 10 | The four rules, the four exceptions, the cost of an aggregate, Law of Demeter, optimistic concurrency | 347-388 |
| `06-factories-repositories.md` | 11-12 | FACTORY on root and on service, collection-oriented vs persistence-oriented REPOSITORY, transactions, tests | 389-448 |
| `07-integration.md` | 13 | REST and messaging integration, ANTICORRUPTION LAYER, long-running processes, unavailability | 449-508 |
| `08-application.md` | 14 | Interface, application services, composing contexts, infrastructure | 509-538 |
| `09-aggregates-event-sourcing.md` | A | Event-sourced aggregates, event store, projections, conditions of use | 539-584 |

## The fifteen chapters and what they settle

| Ch. | Title | Question it answers | Page |
|---|---|---|---|
| 1 | Getting Started with DDD | Does this project deserve the cost of DDD? | 1 |
| 2 | Domains, Subdomains, and Bounded Contexts | Where does one model end, where does another begin? | 43 |
| 3 | Context Maps | How do you name and manage relationships between contexts? | 87 |
| 4 | Architecture | Which architectural style keeps the model alive? | 113 |
| 5 | Entities | Who carries identity, and who makes it? | 171 |
| 6 | Value Objects | How do you prevent a value from mutating under your feet? | 219 |
| 7 | Services | Should this operation live outside an object? | 265 |
| 8 | Domain Events | How do you say what just happened, and to whom? | 285 |
| 9 | Modules | How do you name packages without betraying the model? | 333 |
| 10 | Aggregates | Where do you cut, and what must be true at commit? | 347 |
| 11 | Factories | How do you create without exposing construction? | 389 |
| 12 | Repositories | How do you retrieve an aggregate without exposing the database? | 401 |
| 13 | Integrating Bounded Contexts | How do you make two contexts talk without corrupting them? | 449 |
| 14 | Application | Who orchestrates, who decides, who displays? | 509 |
| A | Aggregates and Event Sourcing | When does the history of facts replace state? | 539 |

Bibliography p. 585, index p. 589.

## Where to look for what

| Concrete question | File | Page |
|---|---|---|
| "Is my project complex enough for DDD?" | `01` | 10-12 |
| "Why is my model just a data structure?" | `01` | 13-19 |
| "Does this word mean the same thing in both services?" | `01` | 62-68 |
| "How do you name the relationship between these two contexts?" | `01` | 87-111 |
| "Do we need CQRS here?" | `02` | 138-147 |
| "Where should the identifier be generated, and when?" | `03` | 173-190 |
| "How do you persist this value without polluting the model?" | `03` | 249-263 |
| "What is a Domain Event for, and what goes in it?" | `04` | 285-307 |
| "Where do you cut the aggregate?" | `05` | 353-366 |
| "Am I allowed to modify two aggregates in one transaction?" | `05` | 367-370 |
| "Should the repository expose one query per screen?" | `06` | 401-448 |
| "How do you integrate a legacy system?" | `07` | 458-469 |
| "What do you do when the message does not arrive?" | `07` | 501-507 |
| "What goes in an application service?" | `08` | 521-531 |
| "When is event sourcing justified?" | `09` | 539-558 |

## Three reading paths

**Agent modeling a domain** — `01` (context and subdomain), `05` (aggregates), `03` (values and identity). The rest on demand.

**Agent connecting two systems** — `01` (§ CONTEXT MAP), `07` (integration), `04` (§ Domain Events) for transporting facts.

**Agent reviewing DDD code** — `05` (the four rules) and `06` (§ repository) first; `03` for mutability, `04` for events.

## What the book repeats

1. **An aggregate is a transactional consistency boundary**, not an object graph: "Aggregate is synonymous with transactional consistency boundary" (p. 354).
2. **A context is a linguistic boundary**: terms only have meaning inside it (p. 62). Seeking a global meaning is a trap (p. 62).
3. **Consistency is a choice of model, not of infrastructure**: the deciding question is "whose job is it to make this consistent?" (p. 366-367).
4. **Small aggregate, reference by identity, eventual consistency outside** (p. 355-366): these three rules hold together.
5. **DDD is paid for**: eligibility scale (p. 10-12), anemia (p. 13-19), human cost (p. 29-37). "Use DDD to simplify, not to complicate" (p. 10).
6. **The repository is an illusion of a collection**, not a database abstraction: it speaks "with a collection orientation rather than a data access orientation" (p. 441).

## What the book does not provide

- **No default architectural style.** CQRS, event-driven, event sourcing are conditional and costly: the book presents them with their pitfalls, not as targets (p. 138-163).
- **No reusable code.** The examples are Java/C# and tied to 2013 infrastructures (Hibernate, Coherence, MongoDB, RabbitMQ). They illustrate a reasoning; they are not copied.
- **No answer on event-sourcing edge cases**: cost of an infinite stream, purging, migration of persisted contracts, stream security, accepted projection delay. The appendix (p. 539-584) does not address them — an absence observed in the text, not an omission flagged by the author.
- **No complete discovery method.** Splitting is sought as a team, with business experts; the book shows cases, not an algorithm.
- **No guarantee.** Each chapter documents a team that got it wrong (SaaSOvation) as much as a solution: it is a book of consequences.

## Provenance

657-page PDF, extractable text (Word/PScript conversion), printed pagination present. **No text gaps**: the five pages formerly flagged as missing (284, 332, 346, 388, 538) are present, except 346 which is blank in the edition ("This page intentionally left blank"). The *Wrap-Up*s of chapters 7, 8, 10, and 14 are therefore summarized in the corresponding digests.

Pagination verification: printed page *n* is PDF page *n* + 43. Checked on eight landmarks — p. 10 (ch. 1), 43 (ch. 2), 62 (UBIQUITOUS LANGUAGE), 138 (CQRS), 354 ("transactional consistency boundary"), 366 (consistency), 441 (REPOSITORY), 539 (Appendix A) — all consistent.
