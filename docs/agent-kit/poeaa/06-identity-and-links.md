# Identity and links

This file covers the beginning of chapter 12 (PDF 214-257): `Identity Field`, `Foreign Key Mapping`, `Association Table Mapping`. It complements chapter 3 (`02-mapping-to-relational.md`), which posed the problem without a catalog.

## `Identity Field`

> Saves a database ID field in an object to maintain identity between an in-memory object and a database row. (p. 215)

An in-memory object does not need a key: the language guarantees identity. A table row does. To rewrite the data, you must connect the two. The pattern is trivial in principle and full of decisions in the details (p. 215).

### Choosing the key

| Decision | Book's recommendation | Reason |
|---|---|---|
| meaningful or meaningless key | **meaningless** | a key must be unique and **immutable**; human error breaks both (p. 215) |
| simple or composite | **simple** by default | same handling code everywhere; a composite requires special treatment (p. 215) |
| type | **long integer** | equality is the main operation, incrementing must be simple (p. 216) |
| dates or times | **avoid** | meaningful, portability, fractional precision → identity collisions (p. 216) |
| uniqueness table or database | table by default; **database** simplifies a single `Identity Map` | (p. 216) |
| inheritance hierarchy | **uniqueness across the hierarchy** | indispensable for `Concrete` and `Class Table Inheritance` (p. 216) |

### Representing the key

A composite key deserves a **key class** whose central behavior is equality (p. 216). Common behavior can live in a `Layer Supertype` (p. 216).

### Obtaining a new key

| Mechanism | Cost |
|---|---|
| auto-generation by the database | often unusable: the key is not known before commit, so linked objects cannot be inserted in the same transaction (p. 217) |
| sequence / counter (Oracle) | perfect for the need, but non-standard (p. 217) |
| GUID | unique everywhere, but long: hard to type, costly in indexes (p. 217) |
| `max + 1` | locks the whole table; acceptable only if inserts are rare (p. 217) |
| key table, block reservation | standard and fast, provided the transaction is separate (p. 217-218) |

The key table is read and incremented in a **separate transaction**: the lock then lasts for the reservation, not the whole business transaction. Trade-off: a cancellation loses the reserved numbers — unimportant, "numbers are cheap" (p. 217).

Isolating key generation in its own class also facilitates substitution in tests (p. 218).

### When to use it

- with a `Domain Model` or a `Row Data Gateway` (p. 218);
- **not** with `Transaction Script`, `Table Module` or `Table Data Gateway` (p. 218);
- for a small value object without a table, prefer `Embedded Value`;
- for a graph not queried in SQL, prefer `Serialized LOB` (p. 218).

## `Foreign Key Mapping`

> Maps an association between objects to a foreign key reference between tables. (p. 233)

An object reference becomes a foreign key. This is the base case of any association (p. 233).

### Collection: reverse the direction

You do not store a collection in a column. The foreign key therefore goes **on the child side**: the track carries the album's key, not the other way around (p. 234).

Three ways to handle updates to a collection (p. 234-235):

| Strategy | Condition | Cost |
|---|---|---|
| delete then reinsert | only if the children are `Dependent Mapping` | simple, brutal |
| add a back pointer | modifies the object model | the association becomes bidirectional |
| diff the collection | keep the state read, or reread the database | finer, more code |

The `Unit of Work` facilitates diffing: a new object is inserted before being referenced (p. 235).

### Handling removals

Three cases (p. 235-236):

- the child has **changed parent** → it will be updated with the new parent;
- the child has **no parent anymore** → set the foreign key to null;
- the child is **deleted** → delete it.

An **immutable** link simplifies everything: add = insert, remove = delete (p. 236).

### Cycles

A load can loop: order → customer → payments → orders → … (p. 236). Two outcomes:

1. `Lazy Load` in the right places to break the cycle;
2. create the empty object and register it immediately in the `Identity Map`, so the cycle return finds it (p. 236).

### When to use it

Almost all associations, **except** many-to-many (p. 236). If the target is a value object, use `Embedded Value` (p. 236).

### Optimization: the multitable query

One query per table is conceptually clean but costly in remote calls. Fowler shows a join that loads the album and the artist in a single call, at the price of a mapper that knows the result structure (p. 240-241).

## `Association Table Mapping`

> Saves an association as a table with foreign keys to the tables that are linked by the association. (p. 245)

A many-to-many association has no single-valued side to carry the key: you create a **link table** (p. 245).

### How it works

- the link table has **no in-memory object**, hence **no identity**;
- its primary key is the composition of the two foreign keys (p. 245);
- loading happens in two queries: the link, then the linked object — or a join to bring everything at once (p. 245).

The link table is treated like a `Dependent Mapping`: no other table references it, so links can be created and destroyed freely (p. 245). The book's example deletes all links then reinserts them, which avoids computing additions and removals (p. 249).

### The query cost

Loading 100 employees with their skills takes **101 queries** in the naive version (p. 252). The optimized version joins the three tables and rebuilds the objects in one pass, with a dedicated loader object (p. 252-257). Fowler says it explicitly: reserve it for slow places, not by default (p. 252).

### When to use it

- canonical case: many-to-many, with no real alternative (p. 246);
- also when you **cannot modify** existing tables, or when the schema already imposes an association table (p. 246);
- an association table that carries data (a person's employment in a company) is no longer a simple link: it is a **domain object** (p. 246).

## What these three patterns impose on the model

1. **Identity is a design decision**, not an ORM detail: type, uniqueness, generation weigh on transactions and performance (p. 215-218).
2. **A persisted collection reverses the direction of the reference** (p. 234).
3. **Query cost is a mapper choice**, not a fatality: the optimized join exists, but it is paid for in complexity (p. 252-257).
4. **None of these patterns dispenses with a `Unit of Work`** as soon as several linked objects must be written together (p. 235).
