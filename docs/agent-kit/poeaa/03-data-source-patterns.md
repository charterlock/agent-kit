# Data source patterns

This file covers chapter 10 (PDF 150-185). A single question: **who translates between objects and the database?** Four answers, from closest to SQL to most isolated from the domain.

## 1. Table Data Gateway (PDF 151-157)

"An object that acts as a Gateway to a database table. One instance handles all the rows in the table" (p. 151).

- All the SQL of a table — `select`, `insert`, `update`, `delete` — lives in one class.
- Generally **stateless**: it pushes data both ways.
- It returns a `Record Set`, which naturally pairs it with a `Table Module` (p. 49).
- One per table, but also one per view or named query (p. 152).

**When**: simple domain, `Table Module`, or a need to concentrate SQL for DBAs. It is Fowler's default choice for a simple script: "A glance at my Ruby and Python scripts will confirm this" (p. 49).

**The trap**: making the gateway return domain objects. That creates a bidirectional dependency between the domain and the gateway, "something I'm always reluctant to do" (p. 152).

## 2. Row Data Gateway (PDF 158-164)

"An object that acts as a Gateway to a single record in a data source. There is one instance per row" (p. 158).

- One instance per row, one field per column.
- **No business logic**: only data access (p. 159).
- The difference with `Active Record` is exactly there: "if there's any domain logic present, you have an Active Record" (p. 159).
- Can serve as a **data holder** for a domain object, without copying fields (p. 163-164).

**When**: you want row objects usable in the language, without the domain knowing SQL. It is tedious to write, and a good candidate for generation from metadata (p. 159).

## 3. Active Record (PDF 165-169)

"An object that wraps a row in a database table or view, encapsulates the database access, and adds domain logic on that data" (p. 165).

- The class closely matches the table: one field per column.
- It carries **both** data access and business logic.
- It does not hide the presence of the database: "they don't hide the fact that a relational database is present" (p. 166).
- Consequence: few other mapping patterns are needed, but tests become slower and more coupled.

**When**: simple `Domain Model`, schema isomorphic to the model, database under the team's control (p. 174). As logic grows more complex, Active Record breaks: the class/table one-to-one no longer holds, relational inheritance resists, and testing without a database becomes necessary (p. 50).

## 4. Data Mapper (PDF 170-185)

"A layer of Mappers that moves data between objects and a database while keeping them independent of each other and the mapper itself" (p. 170).

- The domain **does not know** that a database exists: no SQL, no schema (p. 170).
- The whole layer can be substituted, for tests or to change databases (p. 171).
- It is the most complex architecture, and the one that isolates best.
- A simple mapper does field-to-field; a real mapper handles classes split across several tables, inheritance and reconnecting links (p. 171).

**When**: rich `Domain Model`, complex rules, need to test the domain without a database. Fowler would not choose `Data Mapper` without a `Domain Model`, but accepts a simple `Domain Model` with `Active Record` (p. 174).

**The economic advice**: "For most cases I recommend buying a database-mapping layer rather than building one yourself" (p. 174). Building a complete mapper is a project; buying or adopting it is often rational.

## 5. The choice scale

| Signal | Pattern | Why |
|---|---|---|
| SQL must be concentrated, the domain stays procedural | `Table Data Gateway` | one class per table, localized SQL |
| You want row objects without business logic | `Row Data Gateway` | one instance per row, typed access |
| Simple domain, schema close to the model | `Active Record` | one class = one table, logic included |
| Rich domain, independent schema | `Data Mapper` | complete isolation, maximum cost |
| The domain is a `Table Module` | `Table Data Gateway` | both work on a `Record Set` |

**The reading rule**: the richer the domain, the more indirection is necessary — and the more it costs. Choosing a `Data Mapper` for CRUD is paying for a mapping layer for a problem that does not need one. Choosing an `Active Record` for a domain with strategies couples the model to the schema at the very moment it most needs to free itself from it.

## 6. What these patterns do not do

- **They do not track changes.** An `Active Record` knows how to save itself, but nobody coordinates the set of modified objects: that is `Unit of Work` (`04-…`).
- **They do not guarantee identity.** Two `find`s can return two objects for the same row: that is `Identity Map`.
- **They do not decide when to load.** That is `Lazy Load`.
- **They do not define the transactional boundary.** It belongs to the application service (`ddd-implementing`).
- **They do not replace a Repository.** Repository is an aggregate-oriented collection abstraction; a gateway or mapper is an access mechanism. Confusing the two is the collision that `skills-map.md` arbitrates.
