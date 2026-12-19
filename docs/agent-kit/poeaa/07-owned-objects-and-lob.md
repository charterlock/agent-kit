# Owned objects and values

This file covers the rest of chapter 12 (PDF 258-270): `Dependent Mapping`, `Embedded Value`, `Serialized LOB`. Three ways not to create a table for every class.

## `Dependent Mapping`

> Has one class perform the database mapping for a child class. (p. 258)

An object that exists only in the context of another — a track on an album — does not need its own mapper. The parent's mapper does everything (p. 258).

### Properties

- **a single owner**, mandatory (p. 258);
- **no `Identity Field`**, hence **no `Identity Map`** and **no `find`**: you always load through the parent (p. 258);
- the primary key is often **composite**, including the owner's key (p. 259);
- no other table must point to the dependent (p. 259).

### Updates

Since there is no external reference, you can **delete then reinsert** all of the owner's dependents: no need to compute differences (p. 259).

A consequence not to miss: any modification of a dependent must **mark the owner as modified**. Making the dependent immutable — hence replacing instead of modifying — simplifies mapping, at the price of a less convenient in-memory model (p. 259).

### Strict preconditions

The book lists them unambiguously (p. 259):

1. exactly one owner;
2. no reference from any object other than the owner.

It advises against extended graphs of dependents: they can only be reached through the root, which leads to complicated lookup schemes (p. 259).

### Do not use it with a `Unit of Work`

"I don't recommend Dependent Mapping if you're using Unit of Work" (p. 259). The delete/reinsert strategy brings nothing when a `Unit of Work` already tracks changes, and dependents escape its control. Reported example: orphan rows left by tests that thought they cleaned everything (p. 260).

## `Embedded Value`

> Maps an object into several fields of another object's table. (p. 263)

A small value object — money, date range — has no table of its own. Its fields go into the owner's table (p. 263). It is a special case of `Dependent Mapping`, with a single dependent (p. 263).

### When to use it

- **all value objects** should be persisted this way: nobody wants a table of amounts (p. 263);
- gray area: reference objects such as a shipping address. Two questions decide — do we load the data only with the owner? does it need to be queried in SQL? (p. 263-264);
- existing schema: a table can be split into several in-memory objects, provided any modification marks the owner (p. 264).

### Limits

- suitable for a single dependent, or a few separate dependents (p. 264);
- for several dependents, you get numbered fields: confusing schema and painful queries; `Serialized LOB` is then preferable (p. 264).

### `Embedded Value` or `Serialized LOB`?

The decisive criterion: **might you need to query the values in SQL?** If yes, `Embedded Value`. If the graph is never queried outside the application, `Serialized LOB` (p. 264).

## `Serialized LOB`

> Saves a graph of objects by serializing them into a single large object (LOB), which it stores in a database field. (p. 266)

A graph of objects whose information is in the **links** — an organization hierarchy, for example — maps poorly to SQL: many joins, slow and painful. You serialize it into a column (p. 266).

### BLOB or CLOB

| Format | Advantages | Disadvantages |
|---|---|---|
| binary **BLOB** | simple if the platform serializes, minimal space | unreadable, and above all a **versioning problem**: a class change can make old data unreadable (p. 267) |
| text **CLOB** | readable in the row | more space, parser to write or choose (p. 267) |
| **XML** | standard parser, tools | very verbose; zipped XML if space matters (p. 267) |

The versioning problem is the most serious: data lives a long time, classes change (p. 267).

### Identity and duplication

Do not put the customer LOB in the orders table: it would be copied on every order and updates would become inconsistent. Unless you precisely want a **snapshot** of the customer at the time of the order — which avoids a temporal relationship (p. 267).

In general, watch for duplicated data, including partial overlaps between two LOBs (p. 267).

### When to use it

- when you can **isolate part of the model** that will not be queried in SQL (p. 267);
- bad when external objects reference objects inside the LOB: you need a reference scheme, feasible but painful (p. 267);
- a denormalized reporting database often accepts the same structure (p. 267).

### Operational risk

A text LOB can be **edited by hand** in the database and become unreadable to the loading code. Validation by DTD or XML schema limits the risk (p. 270).

## The choice criterion

| Situation | Pattern |
|---|---|
| value object, values potentially queried in SQL | `Embedded Value` |
| owned object, many-to-one, identity unnecessary | `Dependent Mapping` |
| isolated graph, never queried in SQL | `Serialized LOB` |
| owned object but referenced elsewhere | `Foreign Key Mapping` |

The common thread: **identity is the criterion**. As soon as an object needs to be found on its own, it needs a key and a mapper. Otherwise, it goes into its owner.
