# Mapping an inheritance hierarchy

This file covers the end of chapter 12 (PDF 271-298): `Single Table Inheritance`, `Class Table Inheritance`, `Concrete Table Inheritance` and `Inheritance Mappers`.

The problem is posed in chapter 3 (p. 60-62): a relational database has no inheritance. Three forms answer it, none wins everywhere, and **they mix within the same hierarchy** (p. 272, 280, 289).

## `Single Table Inheritance`

> Represents an inheritance hierarchy of classes as a single table that has columns for all the fields of the various classes. (p. 271)

One table, all the columns, holes depending on the subclass. A **type column** says which class to instantiate: class name or code (p. 271).

| Strengths | Weaknesses |
|---|---|
| one table, **no joins** | unused columns, wasted space (p. 272) |
| field refactoring without changing the schema | wide table, many indexes, frequent locks (p. 272) |
| | a single namespace: prefix columns with the class (p. 272) |

Fowler notes that Oracle compresses empty columns well, especially placed on the right (p. 272).

## `Class Table Inheritance`

> Represents an inheritance hierarchy of classes with one table for each class. (p. 279)

One table per class, including abstract ones. Fields correspond directly (p. 279).

### Linking rows

Two options (p. 279):

- **common primary key**: row 101 of `footballers` and row 101 of `players` designate the same object;
- **own key + foreign key** to the parent table.

### Loading cost

This is the hard point (p. 279-280):

- one call per table: too many round trips;
- a join: beyond three or four tables, optimizers become poor;
- an outer join: necessary when you do not know which tables are involved, but non-standard and slow;
- read the root table then decide: several queries.

| Strengths | Weaknesses |
|---|---|
| every column is useful, readable schema | multi-table loading (join or queries) (p. 280) |
| very direct model/database link | any field refactoring changes the database |
| | parent tables potentially a bottleneck |
| | normalization that complicates ad hoc queries |

## `Concrete Table Inheritance`

> Represents an inheritance hierarchy of classes with one table per concrete class in the hierarchy. (p. 287)

One table per concrete class; **the superclass's fields are duplicated** in each table (p. 287).

### The key trap

Keys must be unique **across the whole hierarchy**, not just per table. Otherwise, the same identifier can exist in two tables and produce two rows for one key (p. 287). You therefore cannot rely on the database's primary key constraint. Solutions: a global key allocator, or a composite key including the table identifier (p. 288).

### Referential integrity

A link table cannot reference an abstract class: there is no table for it. Choice: give up referential integrity, or multiply link tables (p. 288).

### Lookup

A `find` on the superclass must query **all** the tables: several queries or an outer join (p. 288). Knowing the concrete class avoids that cost (p. 288).

| Strengths | Weaknesses |
|---|---|
| each table is self-contained, no useless columns | difficult keys (p. 289) |
| no joins on read | no relationship to an abstract class |
| load spread across tables | field refactoring to propagate everywhere |
| | `find` on the superclass = all tables |

## `Inheritance Mappers`

> A structure to organize database mappers that handle inheritance hierarchies. (p. 296)

The structure is the same for the three forms (p. 296).

### Principle

- **one mapper per domain class**, which loads and saves its own data;
- the `load` and `save` hooks go up the chain: each class handles its fields then calls its superclass (p. 297);
- `insert` and `update` live on the superclass: create the row, then save through hooks (p. 297).

### `find` is not inherited

`find` is declared on each concrete mapper, because it returns the concrete type: a statically typed language does not allow changing the return type of an inherited method. Returning the abstract type would force a cast, to be avoided (p. 297).

### Loading at the abstract level

For a `find` on the parent class (for example `Player`), Fowler separates two classes (p. 297):

- an **abstract mapper** that knows how to load the common part;
- a **facade mapper** that chooses the concrete mapper and delegates `find`, `insert`, `update` to it.

### Alternatives

The book sees two, both bad (p. 297-298): duplicating the superclass mapping in each concrete mapper — "a heinous crime" — or merging the interface into the abstract mapper, which gives a confusing class. Conclusion: "it's hard to think of a good alternative to this pattern" (p. 298).

## Choosing — without looking for a winner

| Criterion | `Single Table` | `Class Table` | `Concrete Table` |
|---|---|---|---|
| read | no joins | join or queries | no joins |
| schema | wide, full of holes | clean, normalized | duplicated |
| keys | simple | simple | **unique across the hierarchy** |
| field refactoring | free | costly | costly and repeated |
| query on the superclass | natural | join | all tables |
| integrity to the abstract class | possible | possible | **impossible** |

The book repeats that you must **not** choose a single form for the whole hierarchy: a few related classes in a single table, and `Concrete Table` for those with a lot of their own data (p. 272, 280, 289).

## What this chapter adds to the kit

1. **Inheritance is a schema choice**, not a language property: the three forms have a cost measurable in joins, keys and refactorings.
2. **The key must be designed at the hierarchy level** as soon as you leave `Single Table`.
3. **`Inheritance Mappers` is a structure, not one more pattern**: it describes how to organize mapping code, whatever schema is chosen.
4. **None of these decisions belongs to the domain**: they belong to the mapping layer, and the model must remain unchanged when you change them (p. 297-298).
