# Part II — Building blocks of a model-driven design (p. 49-114)

Goal of the part: "the main point […] is what kinds of decisions keep the model and the implementation aligned" (p. 49). Mistakes here are mechanical and costly: a poorly split aggregate produces silent inconsistencies, a mutated value object produces bugs impossible to reproduce.

---

## 1. LAYERED ARCHITECTURE (p. 52)

**Problem**: "the interface, the database, and other support code are often written directly into business objects" (p. 52). Domain code becomes invisible, a screen change alters a rule, tests become impractical.

**Rule**: an element of a layer depends only on its own layer or the layers **below** it; communication upward goes through an indirect mechanism (callbacks, observers).

| Layer | Responsibility |
|---|---|
| Interface | Show information, interpret commands |
| Application | Direct tasks; **thin**: no business rules, no business state |
| Domain | Concepts, rules, invariants; core of the software |
| Infrastructure | Generic technical concerns: persistence, messaging, email (no domain knowledge) |

**Therefore (p. 53-54)**: isolate the model code in a single layer depending only on lower layers, and concentrate all domain-related code there.

**Violation signals**: an entity that knows HTTP, a repository that builds JSON, an `if` rule in a component, tests that need a database to check a rule.

**SMART UI ANTI-PATTERN (p. 57)** — accepted as a **mutually exclusive** branch: business logic in the interface, shared relational database, 4GL tools. Acceptable if the project is simple, dominated by input/display, with few rules and a team untrained in objects. "If this route is taken, most of this book does not apply" (p. 57). Trajectory: "complexity buries you quickly" (p. 58).

---

## 2. Associations (p. 61)

"A bidirectional association is difficult to implement and implies that both objects can only be understood together" (p. 61).

**Three levers, in order**:
1. impose a **traversal direction**;
2. add a **qualifier** (reduces multiplicity, inscribes a rule in the model);
3. **eliminate** non-essential associations.

A constrained association becomes more communicative: it says something about the domain. Example country → presidents: you never go from a president back to the country; the unidirectional association keeps `Person` independent of the incidental "President" concept.

**Rule on VALUE OBJECTS**: "bidirectional associations between two VALUE OBJECTS simply make no sense" (p. 74). If you feel the need for one, it often means the object has an unrecognized identity.

---

## 3. ENTITY (p. 65)

**Definition**: an object defined by a **thread of identity** running through time, not by its attributes. Two objects with identical attributes remain distinct; a wrong identity corrupts data.

**Therefore (p. 67)**:
> Make identity the primary definition of the class. Keep the definition simple, centered on life cycle and identity. Define a way to distinguish each object independently of its form or history. Define an operation guaranteeing a unique result per object — external identifier or arbitrary symbol — matching the distinctions of the model. **The model must define what it means to "be the same thing."**

**Distinctions not to miss**:
- Identity is **not intrinsic**: it is a meaning overlaid because it is useful. A stadium seat is an ENTITY in numbered seating, not in "general admission" (p. 67).
- Two deposits of the same amount on the same day into the same account are two ENTITIES; the amounts are VALUE OBJECTS (p. 66).
- Identity survives a change of class (bank reconciliation: matching transactions whose dates differ).
- Technical identity (memory reference) is "so fragile" that it is lost on reload and serialization (p. 68).

**Design rules**:
- Reduce the ENTITY to its intrinsic characteristics; move the others into associated objects (p. 67).
- Natural key if it is truly guaranteed unique; otherwise an **assigned symbol**, declared **immutable**, preserved when flattened to the database (p. 68-69).
- An identifier that matches no meaningful distinction in the domain only muddles things: that is why assigning identity often involves a human decision (p. 69).

**Nested ENTITIES**: an internal entity has only a **local identity**, unique within its AGGREGATE (see § 7).

---

## 4. VALUE OBJECT (p. 70)

**Definition**: an object that describes an aspect of the domain **without conceptual identity**. We care about what it is, not who it is.

**Therefore (p. 71)**: model as a VALUE OBJECT what matters only by its attributes; give it the functionality associated with those attributes; treat it as **immutable**; give it no identity.

**Points often missed**:
- A VALUE OBJECT can be **complex** (color mix, address, date range) and **reference ENTITIES**: a San Francisco → Los Angeles itinerary is a value, although cities and highway are entities (p. 71).
- Its attributes must form **a conceptual whole**: street, city, and postal code together, not three fields of `Person` (p. 71).
- Classification depends **on usage**, not on reality: "Is Address a VALUE OBJECT? Who's asking?" — VALUE for a mail-order site, ENTITY for a postal service or an electric utility (p. 72).
- **Immutability = safety**: sharing without copying is possible, no side effects, maximum testability. If a VALUE must be mutable, it **must not be shared** (p. 73).
- Sharing is useful only under three cumulative conditions: critical space savings, low-cost communication, strictly immutable object (p. 72).
- Modeling benefit: when all objects are ENTITIES, "we add misleading artificial identities" and pay for unnecessary tracking (p. 70).

**Frequent mistake to fix in review**: a VALUE OBJECT with a setter, or an `update()` method that modifies the shared instance.

---

## 5. SERVICE (p. 75)

**Definition**: "an operation offered as an interface that stands alone in the model, without encapsulating state" (p. 75). A verb, not a noun.

**Three cumulative criteria for creating a SERVICE** (p. 76):
1. the operation relates to a domain concept that naturally belongs to neither an ENTITY nor a VALUE OBJECT;
2. the interface is defined in terms of model elements;
3. the operation is **stateless** (no private state affects its behavior; global side effects remain possible).

**Therefore (p. 76)**: add the operation as a standalone interface, name it in the domain language, make it stateless.

**Named drifts**:
- The "doers": objects with no meaning other than performing an operation, often named `-Manager` (p. 75). Tolerable as a home, never as a model.
- Procedural drift: abandoning the idea of putting behavior in an object.
- The service that strips ENTITIES of their behavior (p. 76).

**Granularity benefit**: **medium-grained** services prevent fine-grained coordination from rising into the application layer, "allowing domain knowledge to seep into the application code" (p. 77).

**Layer distinction**: infrastructure service (email) / application service (spreadsheet export) / domain service (transfer: two accounts, global rules). "A `transfer` on `Account` is awkward, since it involves two accounts and global rules" (p. 77).

---

## 6. MODULES (p. 79)

**Problem**: modularity is everywhere, but rarely treated as part of the model. "It is not just code that is divided into modules, but concepts" (p. 79).

**Therefore (p. 80)**: choose MODULES for **conceptual cohesion** and the story the system tells; seek low coupling in the sense of "concepts reasonably independent of each other"; name modules with terms that enter the UBIQUITOUS LANGUAGE.

**Explicit trade-off**: "when trade-offs must be made, it is better to choose conceptual clarity, even if that means more references between MODULES" (p. 80).

**Cost**: refactoring modules is more disruptive than refactoring classes — hence the importance of not freezing "technical" modules too early.

Useful metaphor: "If your model tells a story, the MODULES are its chapters" (p. 79).

---

## 7. AGGREGATE (p. 89) — the most operational part of the book

### Problem

Deleting a person takes their address with them: what if others share it? And above all, "the network of associations does not give any clear limit to the effect of a change" (p. 89). With concurrent access, locking too broadly makes the system unusable; locking too narrowly breaks invariants without anyone knowing.

### Definition (p. 90)

> A cluster of associated objects treated as a **unit** for data changes. Each AGGREGATE has a **root** and a **boundary**. The root is a single ENTITY; it is the only member the outside can reference. Internal objects can reference one another.

Internal entities have a **local identity**: unique only within the aggregate.

### Car example (p. 90)

The car has a global identity (VIN). Tires are entities (wear, position, mileage) but no one identifies them outside the car: they are internal. Engine blocks, however, have independently tracked serial numbers: they can be their own aggregate. **The boundary depends on access and meaning in the application, not on physical composition.**

### The seven rules (p. 92)

1. The root carries the global identity and **answers for invariants**.
2. Internal entities have local identity; do not generate a global identifier for them.
3. Nothing outside can hold a reference to the inside, except the root. The root may lend an internal reference **transiently**, or hand back a **copy** of a value.
4. Corollary: **only roots are accessible by query**; the rest is reached by traversal.
5. Internal objects **may** reference other roots (the boundary blocks exit, not entry).
6. A deletion removes everything inside the boundary.
7. **Every validated internal change must leave all aggregate invariants satisfied.**

### Therefore (p. 93)

> Group ENTITIES and VALUE OBJECTS into AGGREGATES, define a boundary, choose a root ENTITY, control all access to the inside through the root. External objects hold only references to the root; transient references to internal members are permitted for the duration of an operation.

### Consistency: the deciding rule

> "Invariants applied within an AGGREGATE will be applied at the completion of each transaction" (p. 91). Rules that cross aggregates are **not** meant to be always up to date: event processing, batches, specified delay.

In other words: **eventual consistency between aggregates = legitimate; within an aggregate = never.**

### Splitting criteria

- Tighten what carries a real, uncontested invariant; loosen what is strongly contested or changes independently (p. 90).
- Include only what does not need global access and whose identity derives from the root.
- An object that has meaning of its own outside the root, or whose creation is a contention point, is a candidate to be its own root.

### Case study: the purchase order (p. 93-97)

Initial model: `Purchase Order` with an approval limit, line items, and shared `Part`s.

- **Per-line locking**: George edits line 1 (500), Amanda line 2 (600), each validates against their view of the total; on save the P.O. is 1,100 against a limit of 1,000. **The invariant is broken and no one knows.**
- **Locking the whole P.O.** fixes the case but blocks parallel work.
- **Also locking `Part`s** propagates contention in a cascade.
- **Solution**: the line **carries its own price**. A change to a `Part`'s price no longer modifies lines; the system presents a queue of lines with stale prices, to update or exempt. Loosen line → part and tighten P.O. → lines.

Lesson: the boundary is a boundary of **invariant and contention**, not of composition.

### What should alert a reviewer

| Smell | What is probably broken |
|---|---|
| A repository returns an internal entity | Rule 4 violated |
| Two aggregates modified in the same transaction with a shared invariant | Boundary too narrow, or invariant poorly identified |
| A `save()` per line in a loop | Boundary too broad or transaction poorly placed |
| An internal entity with a public `id` exposed in the API | Rule 2 violated |
| An invariant checked "later, by a batch" inside an aggregate | Rule 7 violated |

---

## 8. FACTORY (p. 98)

**Definition**: a program element whose responsibility is creating other objects. "FACTORIES do not express any part of the model, but they are part of the domain design" (p. 105).

**Therefore (p. 99)**: move creation of complex objects and aggregates into a separate object, provide an interface that encapsulates assembly and **does not require the client to reference concrete classes**, create whole aggregates in one go while enforcing their invariants.

**Two requirements** (p. 100): each creation method is **atomic** and enforces all invariants; the factory is abstracted toward the desired **type**, not toward concrete classes.

**Where to put it**: on the root to add an element to an existing aggregate; on an object closely involved in the creation; standalone when there is no natural host. "A FACTORY should be attached only to an object that has a close natural relationship with the product" (p. 101).

**When a constructor is enough** (p. 102): no hierarchy, the client cares about the implementation, all attributes are available, simple construction. A public constructor follows the **same rules** as a factory.

**Reconstitution ≠ creation** (p. 103-104): no new identifier, and a repair strategy if stored data violates an invariant — reconstitution can be harder than creation.

---

## 9. REPOSITORY (p. 106)

**Problem**: to act on an object you need a reference — create, traverse, or **query**. Doing everything by traversal produces "the endless web." Raw querying, for its part, makes the model disappear: "domain logic migrates into queries and client code, and ENTITIES and VALUE OBJECTS become mere data containers" (p. 107).

**Therefore (p. 108-109)**: for each type needing global access, create an object that gives the illusion of an in-memory collection, with a known global interface; provide add/remove encapsulating storage; provide criterion-based selections returning fully instantiated objects. **Provide repositories only for aggregate roots that genuinely need direct access.**

**What a repository must not be**:
- free SQL access or a gateway for arbitrary queries (p. 108);
- access to the internal objects of an aggregate (p. 121);
- a transaction manager: "the client is likely to have the context to properly initiate and validate units of work" (p. 111);
- a disguised factory: no `find or create` (p. 113);
- a repository **per entity**: only per root needing direct access.

**Values**: generally no global access to VALUE OBJECTS; they are reached by traversal from the root. If you want to query an existing value, "it is worth considering that it is really an ENTITY whose identity you have not recognized" (p. 108).

**Performance**: the client is unaware of the implementation; the developer is not. Documented counterexample: an "all objects" query instantiated the entire factory in memory; crash in production, invisible in tests (p. 110).

---

## 10. Relational mapping (p. 113)

Position, without SQL:

- When the database is **an object store**, "do not let the data model and the object model diverge strongly"; sacrifice a little relational richness for a simple, transparent mapping (p. 114).
- When the database has other roles, **assume two models** and an explicit boundary (this is a BOUNDED CONTEXT problem, p. 238). What is rejected is divergence **undergone**.
- Corresponding elements must carry **the same names** as in the model.
- Complexity goes into the mapping tool, the repository, and the factory — never into the model or the client.

---

## Quick decision table

| Question | Answer |
|---|---|
| Identity tracked through time, even if attributes change? | ENTITY |
| Only attributes matter, interchangeable? | VALUE OBJECT |
| Stateless operation belonging to neither? | SERVICE |
| Object whose creation is complex or hides a hierarchy? | FACTORY |
| Need to find an object without traversing the whole graph? | REPOSITORY (root only) |
| A change must be atomic with other objects? | Put them in the same AGGREGATE |
| A change can be consistent "later"? | Separate aggregates + eventual consistency |
| A concept that only serves to group code? | MODULE, not a domain object |
