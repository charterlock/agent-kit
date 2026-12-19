# PoEAA — reading map (persistence slice)

Working reference for **choosing where business logic lives and how to persist it**, without assuming a language or an ORM.

**Source**: Martin Fowler, with David Rice, Matthew Foemmel, Edward Hieatt, Robert Mee and Randy Stafford, *Patterns of Enterprise Application Architecture*, Addison-Wesley, 2002. The file used is a **487-page** PDF, an electronic edition without printed folios, from the kit's source repository; the printed edition has 560 pages.

**This digest is a slice, not the book.** It covers chapters 1, 2, 3, 5, 9, 10, 11, 12 and 16 — PDF 30-213, 214-298 and 399-432, i.e. 268 pages. Chapters outside the scope are listed below with the reason for their exclusion.

**Reading consequences, never to forget**:

1. The cited pages are those of the **PDF** (`p. 187` refers to page 187 of the file). The book's internal references ("Unit of Work (184)") use printed pagination and **do not convert by a fixed offset**: Transaction Script is on PDF 122 for a reference to 110; Unit of Work on PDF 187 for a reference to 184. Trust the title, not the reference.
2. The examples are written in **Java and C#**, in 2002. The reasoning transposes; the code does not. This digest does not copy the listings nor translate them: it names the mechanism and its price.
3. The patterns are **conceptual by construction**: they describe a distribution of responsibilities, not an API. No rule in this folder depends on a framework; the concrete equivalents belong to the project that uses them.

## The reading plan

| Theme | Chapters | PDF pages | Question it answers |
|---|---|---|---|
| Layers and choosing a style | 1-2, 9 | 30-46, 121-149 | Where does business logic go, and do we need an object model? |
| The mapping problem | 3 | 47-69 | Why an object and a table don't look alike, and what it costs |
| Data source patterns | 10 | 150-185 | Who translates between objects and rows: gateway, record, mapper? |
| Identity, unit of work, loading | 11 | 186-213 | Why two reads return the same instance, who commits, when to load |
| Relational identity and links | 12 | 214-257 | How a key, a reference and a collection cross the boundary |
| Owned objects, values, LOBs | 12 | 258-270 | When an object has no table of its own |
| Inheritance | 12 | 271-298 | A class hierarchy in a schema without inheritance |
| Offline concurrency | 5, 16 | 78-93, 399-432 | Two users, two long transactions, one aggregate |

The thematic files of the slice:

## The files

| File | Content | PDF pages |
|---|---|---|
| `01-domain-logic.md` | The three layers, choosing a style (Transaction Script, Domain Model, Table Module), Service Layer, and the tipping point | 30-46, 121-149 |
| `02-mapping-to-relational.md` | The mapping problem: SQL out of the domain, behavioral problem, structural mapping at a glance, connections | 47-69 |
| `03-data-source-patterns.md` | Table Data Gateway, Row Data Gateway, Active Record, Data Mapper, and the choice scale | 150-185 |
| `04-unit-of-work-identity-map-lazy-load.md` | The three behavioral mechanisms and their price | 186-213 |
| `05-offline-concurrency.md` | Optimistic, Pessimistic, Coarse-Grained and Implicit Lock | 78-93, 399-432 |
| `06-identity-and-links.md` | Identity Field, Foreign Key Mapping, Association Table Mapping | 214-257 |
| `07-owned-objects-and-lob.md` | Dependent Mapping, Embedded Value, Serialized LOB | 258-270 |
| `08-inheritance-mapping.md` | Single, Class and Concrete Table Inheritance, Inheritance Mappers | 271-298 |
| `09-quick-reference.md` | Synthesis written by the kit, **not a chapter**: cost of styles, mechanisms, concurrency, mapping, warning signs, checklist, refusals. Loaded on demand by the `enterprise-persistence` skill | — |

## The structure of the book

Fowler splits the book into two parts, and the slice draws on both.

| Part | Content | PDF pages |
|---|---|---|
| Narratives (ch. 1-8) | The problems: layers, business logic, mapping, web, concurrency, session, distribution | 30-120 |
| Patterns (ch. 9-18) | The catalog, classified by layer | 121-486 |

The "Narratives" part gives the **forces**; the "Patterns" part gives the **forms**. A pattern read without its narrative chapter becomes a recipe — which is why the slice keeps chapters 1, 2, 3 and 5 alongside the corresponding patterns.

## What this digest does not cover, and why

| Chapters | Topic | Reason for exclusion |
|---|---|---|
| 4, 14 | Web presentation (MVC, Page Controller, Template View…) | Outside the domain code an agent writes; the web layer is not the kit's subject |
| 6, 17 | Session state (Client, Server, Database Session State) | Assumes a web server with sessions; unrelated to model persistence |
| 7, 15 | Distribution (Remote Facade, DTO) | Already covered by `iddd/08` in Vernon's vocabulary; nothing to add here |
| 13 | Metadata Mapping, Query Object, Repository | REPOSITORY belongs to `ddd-tactical` and `ddd-implementing`; duplicating it would create the collision that `skills-map.md` arbitrates |
| 18 | Base patterns (Gateway, Registry, Money…) | Supporting vocabulary, with no decision of its own in scope |

These exclusions are **deliberate**: the kit prefers a named gap to fake coverage. A project that needs an excluded chapter says so, and the slice extends.

## What the book does not give

- **No Node.js, TypeScript, Python or Go example.** The mechanisms transpose; the API names do not.
- **No comparison of modern ORMs.** The book predates Prisma, TypeORM, MikroORM, Sequelize and declarative migrations. Looking in this folder for "which ORM to choose" is a reading error: it answers "which mechanism is at play", not "which library".
- **No persistence testing strategy.** Repository integration tests are handled by `ddd-implementing` (in-memory then real), not here.
- **No aggregate rule.** The transactional boundary and invariants belong to `ddd-tactical` and `ddd-implementing`; this slice only explains who commits and when.

## Interface with the existing skills

| Topic | Owner | What this slice adds |
|---|---|---|
| Invariants, AGGREGATE, consistency boundary | `ddd-tactical`, `ddd-implementing` | nothing: it delegates |
| REPOSITORY: collection-oriented or persistence-oriented interface | `ddd-tactical`, `ddd-implementing` | nothing: it delegates, and does not redefine the pattern |
| Dependency direction, database as a detail | `clean-architecture` | the vocabulary of mechanisms that make this detail replaceable |
| Quality of persistence code | `clean-code` | nothing |
| **Choice of business logic style** | this slice | Transaction Script, Table Module, Active Record, and the tipping point toward Domain Model |
| **Unit of work, identity, lazy loading** | this slice | what the ORM does for you, and what it does not do |
| **Offline concurrency** | this slice | optimistic and pessimistic locking between two requests |

The corresponding operational kit is the `enterprise-persistence` skill, written after the thematic files.
