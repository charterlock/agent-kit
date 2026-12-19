# The object-relational mapping problem

This file covers chapter 3 (PDF 47-69). It does not catalog the structural patterns — they are in `06-identity-and-links.md`, `07-owned-objects-and-lob.md` and `08-inheritance-mapping.md` — it establishes **why** objects and tables do not look alike, and what that difference imposes on the architecture.

## 1. Separating SQL from logic (p. 48)

The choice of database access pattern is "far-reaching for your design and thus difficult to refactor" (p. 48). Three reasons to get SQL out of the domain:

- many developers write mediocre SQL or are uncomfortable with it (p. 48);
- embedding it in the application language is clumsy (p. 48);
- DBAs need to find the SQL that touches a table in order to index and tune it (p. 48).

The minimal answer: **one class per table**, containing all the SQL for that table. It is a `Gateway`.

## 2. The four access architectures (p. 48-50)

| Pattern | An instance represents | SQL | Business logic | Domain isolation |
|---|---|---|---|---|
| **Table Data Gateway** | the table | all of the table | none | the domain does not see SQL, but sees the tabular structure |
| **Row Data Gateway** | a row | the row | none | the domain sees row objects |
| **Active Record** | a row | the row | yes, in the object | none: the object knows the database |
| **Data Mapper** | — | the layer | none | complete: neither SQL nor schema |

**The progression is a scale of indirection.** Fowler does not recommend a pattern in the abstract: he recommends the degree of indirection that matches the domain style.

- **Table Module** → `Table Data Gateway` (p. 49): both work on a `Record Set`.
- **Simple Domain Model** → `Active Record` (p. 49): one object per table, the class knows how to load and save itself.
- **Rich Domain Model** → `Data Mapper` (p. 50): domain and schema vary independently.

**The warning**: "I don't recommend using a Gateway as the primary persistence mechanism for a Domain Model" (p. 50). A gateway with a rich domain leaves the domain coupled to the schema and adds a transformation in the objects. It is indirection that does not solve the problem it claims to solve.

## 3. The behavioral problem (p. 53-54)

Structural mapping — which column goes into which field — is the visible part. The difficult part is **behavioral**: how objects load, track and write themselves.

Three questions, three mechanisms:

| Question | Mechanism | What it solves |
|---|---|---|
| Which objects have I modified, and in what order should I write them? | **Unit of Work** | track changes, order writes, commit together |
| Must two reads of the same row return the same object? | **Identity Map** | a single instance per record, consistency of modifications |
| Should everything be loaded with the object? | **Lazy Load** | load only what is used, at the cost of extra calls |

Fowler calls `Unit of Work` "essential" for solving both change tracking and consistency (p. 53). These three mechanisms are detailed in `04-unit-of-work-identity-map-lazy-load.md`.

## 4. Reading data (p. 55)

- **Finders** wrap a `select` behind a method: `find(id)`, `findForCustomer(customer)`.
- Be careful: **a query works on the state of the database, not on the state of objects in memory** (p. 55). An object added to a collection in memory will not appear in a later `find`. Fowler advises doing queries **at the beginning**.
- Never make repeated queries on the same table to load several rows: load in batches (p. 55).
- Finders on row-by-row classes should not be static if you want to be able to substitute the source (test) — otherwise, separate the finders (p. 55).

## 5. Structural mapping, at a glance (p. 57-62)

Two representation problems:

1. **Links**: an object stores a reference; a table stores a key. You keep relational identity in the object (`Identity Field`) and translate between references and keys.
2. **Collections**: an object can have a collection in a field; normalization imposes single-valued links. Hence the inversion: the child row carries the foreign key, not the parent (p. 57).

| Situation | Pattern | Remark |
|---|---|---|
| Simple reference | `Foreign Key Mapping` | base case |
| Collection | `Foreign Key Mapping` + query, or `Lazy Load` | detecting additions and removals is the costly part (p. 58) |
| Owned, unshared object | `Dependent Mapping` | simplifies mapping a collection (p. 58) |
| Many-to-many | `Association Table Mapping` | dedicated association table (p. 59) |
| Isolated structure, never queried by its parts | `Serialized LOB` | careful: the database becomes a transactional file system (p. 60) |

**Order of collections**: do not rely on the order of a persisted collection. An unordered set, or explicit sorting on read, is safer (p. 59).

### Inheritance: three options, no winner (p. 60-62)

| Option | Form | Cost |
|---|---|---|
| **Single Table Inheritance** | one table for the whole hierarchy | unused columns, wide table; simple and resilient to refactoring |
| **Concrete Table Inheritance** | one table per concrete class | no join, but any change to the superclass propagates everywhere |
| **Class Table Inheritance** | one table per class | simplest relationship, but multiple joins on load |

Fowler mixes patterns within the same hierarchy when useful, and recalls that the choice is discussed with DBAs (p. 62). The detail of these patterns is in `08-inheritance-mapping.md`.

## 6. Building the mapping (p. 63-65)

Three situations, three strategies:

| Situation | Strategy |
|---|---|
| You own the schema, simple domain | design tables conventionally, `Row` or `Table Data Gateway` |
| You own the schema, rich domain | build the model **without looking at the database**, then map it (`Data Mapper`) |
| Existing, unmodifiable schema | start from the schema, accept the indirection |
| Existing, negotiable schema | treat the database as a detail to evolve with the model |

**The trap**: "Spending six months building a database-free Domain Model and then deciding to persist it differently" (p. 63). The model-first advice only holds in short, iterative cycles.

**Metadata** (p. 65): when the mapping is repetitive, the code is too — and repetitive code is a design symptom. `Metadata Mapping` makes it possible to generate or interpret the mapping from a description. That is why commercial O/R tools work that way. Chapter 13 is outside the slice; the principle — **do not hand-write what is regular** — remains.

## 7. Connections and transactions (p. 66-67)

- A connection is expensive: **pool** rather than create/close.
- A connection is tied to a transaction: open it at the start, close it at commit or rollback.
- **A Unit of Work is the natural place to manage the transaction and the connection together** (p. 67).
- Do not rely on the garbage collector to close connections (p. 67).

## 8. Points of vigilance (p. 68)

- `select *` breaks if columns are reordered and the code reads by position. Read by **column name**; if you read by position, keep the access very close to the query.
- For each mapping structure, have **simple CRUD tests**: they detect drift between SQL and code.
- Static SQL is easier to prepare and tune than dynamically constructed SQL.

## 9. What this file does not give

- **No structural catalog here.** The mapping patterns (Identity Field, Foreign Key Mapping, Inheritance Mappers…) are named to situate the problem; their detail is in `06-identity-and-links.md`, `07-owned-objects-and-lob.md` and `08-inheritance-mapping.md`.
- **No Repository.** The access layer is not the Repository pattern; that belongs to `ddd-tactical`.
- **No tool choice.** "For most cases I recommend buying a database-mapping layer rather than building one yourself" (p. 174): the file says what the layer must do, not which library implements it.
