# Chapters 5 and 6 — Entities and Value Objects (p. 171-264)

Two chapters, one question asked twice: **does this concept have individuality?** If yes, it must be given an identity, deciding who produces it, when, and how to protect it. If no, it must be made immutable, replaceable, and persisted without letting the database dictate its form.

Vernon adds to Evans four things the blue book leaves implicit: the **four identity strategies** and their cost (p. 173-183); the **timing** of generation and the bug it causes in a `Set` (p. 180, 184-185); the **surrogate identity** imposed by the ORM and how to hide it (p. 186-188); the **six characteristics** of the VALUE OBJECT, then their test, implementation, and five persistence strategies (p. 221-263).

Running thread: "developers tend to focus on data rather than on the domain" (p. 171). Chapter 5 undoes this habit; chapter 6 draws the consequences.

---

## 1. Why an ENTITY (p. 171-173)

We model as ENTITY when **individuality** matters: distinguishing the object from all others is a mandatory constraint. An ENTITY is "a unique thing, capable of changing continually over a long period" (p. 172). Changes may be so extensive that the object looks unrecognizable; it remains the same **by identity**. What separates it from the VALUE OBJECT comes down to two traits: "unique identity and mutability" (p. 172).

Three consequences:

- **Change tracking is not mandatory.** You may judge that the current form implies enough of previous states and give up tracing every detail (p. 172).
- **Misuse is frequent.** "Inappropriate usage happens far more often than one would believe" (p. 172): many concepts should be Values.
- **CRUD is an accepted branch.** If modeling as a Value is unpleasant, DDD may not be suitable and a CRUD system will save time and money (p. 172). The real cost is elsewhere: too many companies develop "glorified database table editors".

The Evans rule quoted on p. 173:

> Make identity the primary definition of the class. […] The model must define what it means to be the same thing.

**To retain**: before creating a class, ask whether one must be able to say "it is the same" across changes. Otherwise, the added identity is a costly lie.

---

## 2. The four identity strategies (p. 173-183)

Vernon lists them from seemingly simplest to most complex (p. 173-174). A VALUE OBJECT can serve as an **identity carrier**: immutable, hence stable identity, and the behavior specific to that kind of identity is centralized instead of leaking into the model and clients (p. 173).

### 2.1 The user supplies the identity (p. 174-175)

Two complications: **identity can be unique and wrong** (the title of a `Forum` misspelled then corrected: what is the cost of changing it?), and **immutability conflicts with correction**. **Workflow approval** suits high-throughput domains poorly, but is justified when the readable identity will serve "for years throughout the enterprise" (p. 175).

Escape hatch: keep the entered values as **matching properties**, without making them the identity. They then change in the normal course of the ENTITY's life (p. 175).

### 2.2 The application generates the identity (p. 175-178)

The described procedure concatenates time in milliseconds, IP address, factory identity in the JVM, and a random number: 128 bits, 32 or 36 hexadecimal characters (p. 175). In Java, `java.util.UUID` replaces it; type 4 relies on `SecureRandom`, type 3 on a name digest (p. 176).

- **Fast, without external interaction**: "UUID is a relatively fast identity to generate, without interaction with the outside" (p. 176).
- **Cache possible**: a loss at restart does not create holes, values are manufactured (p. 176).
- **Possible memory cost**: an 8-byte `long`, or even a 4-byte integer, then suffices (p. 177).
- **Do not display it**: "we normally do not want to display a UUID in our views" (p. 177).

Two refinements: one or a few UUID segments suffice for the **local** identity of an ENTITY internal to an AGGREGATE, the root requiring a global identity (p. 177); and a readable composite identity (`APM-P-08-14-2012-F36AB21C`) encodes context, type, date, and UUID segment (p. 177).

This string does not remain a `String`: an identity VALUE OBJECT (`ProductId`) hides the format and exposes `creationDate()` without the client knowing the raw format (p. 177-178). For the aggregate root, Vernon places generation in the **Repository**, via `nextIdentity()` (p. 178).

### 2.3 Persistence generates the identity (p. 179-182)

A sequence or auto-incremented column always produces a unique value, on 2, 4, or 8 bytes — 32,767, 2,147,483,647, and 9,223,372,036,854,775,807 values (p. 179).

The price: **performance** (fetching each value can be noticeably slower than generating in the application), **cache and holes** (a restart loses values; if holes are unacceptable, caching is not practicable), and **preallocation only if delayed generation suffices** (p. 179). Vernon shows emulation of a portable sequence on MySQL with `product_seq` and `LAST_INSERT_ID()`, then `nextIdentity()` in JDBC to generate **before insertion** (p. 180-182).

### 2.4 Another BOUNDED CONTEXT assigns the identity (p. 183)

**Exact matching** is preferable (account, username, email, unique symbol). **Fuzzy matching** returns zero, one, or several results, and the user chooses; the retained identity becomes local, some properties being copyable (p. 183).

Maintenance of the ENTITY then depends on external systems. Synchronization goes through **Domain Events**: the local context subscribes and translates. The autonomy gained restricts searches to local objects — it is not a cache, it is a **translation** (p. 183). Verdict: "the most complex of the identity creation strategies", to be used "as cautiously as possible".

---

## 3. Timing of generation (p. 180, 184-185)

Two definitions: **early**, before persistence; **late**, at persistence time (p. 180).

The late case is simplest: the client instantiates, adds to the Repository, identity exists only after insertion (p. 184). Two problems:

**The Domain Event leaves without identity.** Published at the end of instantiation, before adding to the Repository, it "would not contain the valid identity of the new Product" (p. 184). You must generate early: the client asks for `nextIdentity()` and passes it to the constructor.

**The `Set` swallows new ENTITIES.** Two new ENTITIES have the same provisional identity (`null`, `0`, `-1`). If `equals()` compares identity, they appear identical: only the first is kept. It is "a dubious bug whose root cause is at first hard to understand and fix" (p. 185).

Two outcomes: generate **early**, or refactor `equals()` onto other attributes, "as for a VALUE OBJECT", with a consistent `hashCode()`. In multi-tenant, `tenantId` is part of identity (p. 185). Explicit preference: early assignment, so that `equals()` and `hashCode()` remain based on unique identity.

---

## 4. Surrogate identity (p. 186-188)

Hibernate wants the database's native type, often a numeric sequence. The solution is to have **two identities**: the domain one, and the **surrogate**, created for the ORM alone (p. 186).

Implementation: an attribute (`long` or `int`), a column with a primary key constraint, an `<id>` element. "This has nothing to do with domain-specific identity" (p. 186).

**The surrogate must be hidden**: its visibility "constitutes a persistence leak" (p. 186-187). The mechanism is a **Layer Supertype**, `IdentifiedDomainObject`, with `id()` and `setId()` in `protected`, hence invisible outside the MODULE; you can go down to `private`, Hibernate uses reflection at any visibility level (p. 187).

Key point: **domain identity does not have to be the primary key**. On `tbl_user`, the primary key is the surrogate, while `tenant_id_id` and `username` form a domain unique key (p. 188). The surrogate serves as foreign key, preserves referential integrity, and facilitates join queries for aggregates.

---

## 5. Identity stability (p. 188-190)

"In most cases, unique identity must be protected from modification and remain stable throughout the ENTITY's life" (p. 188).

Measures: hide setters from clients, put **guards** against the ENTITY itself. `setUsername()` is a **modify-once** invariant: if the value is already non-null, `IllegalStateException`; if the argument is null, `IllegalArgumentException` (p. 189). The setter is `protected`, self-encapsulated, called once by the constructor.

ORM detail: the no-argument constructor leaves the attribute `null`, allowing Hibernate to rehydrate cleanly; **field** access completely bypasses accessors (p. 190). The test `testUsernameImmutable()` checks that the guard holds: an untested guard is an intention, not a constraint.

---

## 6. Discovering entities and their behavior (p. 191-200)

The CollabOvation team first did entity-relationship modeling **in Java**: too many columns, too many tables, an "Anemic Domain Model" of getters and setters (p. 191). The fix is not technical: refocus on the UBIQUITOUS LANGUAGE.

### 6.1 Two language signals

The word **"change"** recurs in several forms: we probably have an ENTITY — but "change" can also mean "replace the Value" (p. 192). The word **"authenticated"** decides: it implies a search resolution. "If a thing must be found among many, you need a unique identity" (p. 192).

Refining requirements does the rest. "Users exist under the control of a location" becomes: locations allow registration **by invitation**; they can be active or deactivated; a user authenticates only if their location is active (p. 193).

### 6.2 Identity and attributes

- `Tenant` receives a **full UUID** generated by the application, justified by uniqueness and security: hard to reproduce by chance (p. 194).
- Location identity becomes a VALUE OBJECT `TenantId`, used to "stripe" each subscriber's ENTITIES; strong typing avoids the wrong value (p. 194).
- `Tenant.name` remains a `String`: no behavior of its own, serves query resolution (p. 194-195).
- `User.username` is unique **within the location**, not across locations (p. 195).
- The password is never stored in clear; an encryption service is anticipated (p. 195).
- **The password is not an identity**: it can change, and some services must find a `User` without a password to check a role. The idea of a `SecurityPrincipal` is noted, not retained (p. 195-196).

### 6.3 Behavior rather than state

A boolean `active` teaches nothing, and `setActive(boolean)` does not speak the domain language. Public setters are acceptable only if the language allows them and "usually only when several setters are not needed to satisfy a single request" (p. 197): multiple setters make intent ambiguous and complicate publishing a single Domain Event.

The answer is an intention-revealing interface: `activate()`, `deactivate()`, then `isActive()` — discovered by writing the test before the implementation (p. 197-198). The test paid twice: it validated the interface and revealed an `AuthenticationService`, a coordinator that first checks the location is active (p. 198).

### 6.4 Separating responsibilities

`Person` is a distinct class so as not to overload `User`; `Name` and `ContactInformation` are Values (p. 199). Should `Person` be exposed to clients? A `User` could be an external system. The answer retained is to carry personal behavior on `User`, more general, to avoid a client refactoring later — after exploratory tests (p. 199-200).

The encrypted password is **never** exposed outside the aggregate boundary; only `AuthenticationService` accesses it (p. 200). Every successful modification publishes a Domain Event, for change tracking and synchronization of external subscribers (p. 200).

---

## 7. Roles and responsibilities (p. 200-205)

"Interfaces determine the roles of a class that implements them" (p. 200); without an explicit interface, the class has the implicit role of its public methods.

Assigning several roles to an object is possible (`HumanUser implements User, Person`), but gets complicated if `User` can also be a `System`. Generalizing into `Principal` then delegating by forwarding produces **object schizophrenia**: delegates do not know the identity of the original object. "Delegation is a good design choice only when it simplifies more than it complicates" (p. 203).

Two outcomes: **fine-grained role interfaces**, one operation each, Udi Dahan style (`IAddOrdersToCustomer`, `IMakeCustomerPreferred`), or interfaces that **hide the implementation** by exposing only what the client must use (p. 203-205).

Fine grain has a technical benefit: the loading strategy can depend on the role (`session.Get<IMakeCustomerPreferred>(id)`), and specific validation can be hooked to the role (p. 204). It avoids schizophrenia, the class itself implementing the behavior. But Vernon does not sell the solution: "it is fair to ask whether there is a distinct modeling advantage" (p. 204). Final rule: "the UBIQUITOUS LANGUAGE must prevail over any technical preference" (p. 205).

---

## 8. Construction (p. 205-207)

The constructor must capture **enough state to identify the object and allow retrieving it**. Identity generated early → parameter. ENTITY queried by name → those values too (p. 205).

If the ENTITY carries an invariant — a state that must remain transactionally consistent — the state that satisfies it comes from the constructor (p. 205). In `User`, `tenantId`, `username`, `password`, and `person` can never be null: the constructor delegates to internal setters that throw an exception (p. 206). This is **self-encapsulation**, and these assertions are **guards** (p. 207).

For complex instantiations, a FACTORY is required: `User`'s constructor is `protected`, so only the MODULE sees it, and `Tenant.registerUser()` guarantees that the `User`'s and `Person`'s `tenantId` are consistent (p. 207).

---

## 9. Validation (p. 208-216)

Three levels, because three distinct failures: all valid attributes do not make a valid object; a valid object does not make a valid composition (p. 208).

### 9.1 Attributes: guards and design by contract

Self-encapsulation allows simple control. Vernon specifies that he is talking about **assertions** following design by contract — preconditions, postconditions, invariants — not a separate validation class (p. 208).

`EmailAddress` illustrates four preconditions: non-null, non-empty, 100 characters maximum, conforming format (p. 209). The "defensive programming" debate is settled pragmatically: leaving size to the database can produce `ORA-01401: inserted value too large for column`, an unusable message where you do not even know which column overflowed (p. 211); and the domain can itself constrain a length, because of an integrated legacy.

When a Whole Value is assigned to an ENTITY property, "there is no way to guard against an insane state if the small attributes of the Value are not guarded" (p. 210).

### 9.2 Whole object: deferred validation and Specification

Validating a whole object requires all its state, plus a **Specification** (Evans & Fowler) or a **Strategy** (Gamma) (p. 211). The useful pattern is Ward Cunningham's **Deferred Validation**: "a validation class that must be deferred until the very last possible moment" (p. 211).

Two warnings: **do not bury validation inside the ENTITY** (it changes often faster than the object, which already has responsibility for its behavior); **do not stop at the first error** (the process must collect a complete set of results) (p. 211).

Structure: an abstract `Validator`, a `ValidationNotificationHandler`, concrete subclasses (`WarbleValidator`). The handler can have one method per condition (`handleWarpedWarble()`), which decouples messages; even better, place the handling **in the verification method** (p. 212-214).

Trigger: a `validate()` on an `Entity` Layer Supertype, with an empty default implementation, so that any subclass can be validated safely (p. 214-215). The ENTITY does not validate itself: it **decides who validates it**, which relieves clients and allows validation to change at its own pace.

### 9.3 Composition: Domain Service and the right moment

For a cluster of ENTITIES or several AGGREGATES, deferred validation goes through a **Domain Service**, which uses Repositories to read the necessary aggregates (p. 215). An aggregate may be in an intermediate state: the model then carries a status preventing validation, then publishes a Domain Event (`WarbleTransitioned`) to signal that it is now appropriate (p. 215-216).

---

## 10. Change tracking (p. 216-217)

By definition, an ENTITY **does not require** tracking of its changes: it suffices to support its changing state (p. 216). But business experts may care about certain events.

The most practicable method is **Domain Events + Event Store**: one event type per important state-altering command, published at the end of the command, recorded by a subscriber (p. 216). Experts do not care about everything; the technical team can trace everything for technical reasons: that is **Event Sourcing** (p. 217).

---

## 11. VALUE OBJECT: definition and characteristics (p. 219-221)

Examples: numbers, strings, dates, times, composite full name, currency, color, phone number, postal address (p. 219).

Counterintuitive thesis, stated plainly: "we should strive to model with VALUE OBJECTS rather than with ENTITIES wherever possible" (p. 220). Better: even when a concept must be an ENTITY, its design should lean toward a **container of Values** rather than a container of child ENTITIES.

Reason: "types that measure, quantify, or describe things are easier to create, test, use, optimize, and maintain" (p. 220). The cost of entity-think is documented: the SaaSOvation teams followed "the popular mindset that each element of the model should correspond to its own table"; each object had a primary key, the model became a large costly graph (p. 220).

Evans's definition is quoted (p. 220):

> When only attributes matter, classify the element as a VALUE OBJECT. […] Treat it as immutable. Give it no identity.

Vernon adds: "even experienced designers stumble over this choice from time to time" (p. 220).

### The six characteristics (p. 221)

A concept is a candidate if it has **most** of these traits: it **measures, quantifies, or describes**; it can be **immutable**; it forms a **conceptual whole**; it is **completely replaceable**; it is compared by **value equality**; it provides **side-effect-free behavior**.

---

## 12. Measures, quantifies, describes (p. 221)

A true VALUE OBJECT "is not a thing of the domain": it is a concept that measures, quantifies, or describes a thing. A person has an age; age is not a thing, it quantifies years lived. A person has a name; the name says how they are called (p. 221). This trait is linked to the conceptual whole: the description makes sense only as a unit.

---

## 13. Immutability (p. 221-223)

"An object that is a Value is unchanged after its creation" (p. 221). All objects on which its state depends are passed to the constructor — directly attributes, or objects used to derive them (p. 222).

Capital nuance: **instantiation alone does not guarantee immutability**. After construction, no method, public or hidden, must modify state. In `BusinessPriority`, only `setRatings()` and `initialize()` can mutate, because they serve only within construction scope; the setter is private (p. 222).

References to ENTITIES are sometimes carried, cautiously: if the ENTITY changes, the Value changes, which violates immutability. They must serve **composition, expressiveness, and convenience**, never the project of mutating the ENTITY through the Value (p. 222). Decision test: "if you think the object needs to be mutated by its behavior, ask yourself why that is necessary" (p. 223). If immutability makes no sense, it is an ENTITY.

---

## 14. Conceptual whole (p. 223-226)

A Value can have one, a few, or several attributes. Each contributes to a whole; separated, it says nothing more. It is not a grouping: "grouping by itself does not accomplish much if the whole does not adequately describe another thing of the model" (p. 223).

Ward Cunningham's example: `{50 000 000 dollars}` has two attributes that, separated, describe something else or nothing. The incorrect model exposes `amount` and `currency` independently; the client must know to use them together. The correct model exposes a `worth` property of type `MonetaryValue` (p. 223-224). Two refinements: `currency` as `String` should become `Currency`, and `name` as `String` should become `ThingName`, otherwise capitalization logic leaks to the client, which does `substring` and `toUpperCase` (p. 224-225).

**Constructors are part of the pattern.** "You must not allow the attributes of a Value to be populated after construction, as to build the whole piece by piece" (p. 225): the final state is guaranteed atomically.

Last argument against primitive types: patching `Double` with `convertToCurrency()` is a triple failure — behavior is lost in the floating-point's generic responsibilities, `Double` has no understanding of currencies, and the class says nothing about the domain (p. 226).

---

## 15. Replaceability (p. 226-227)

An immutable Value is held by an ENTITY **as long as its constant state describes the whole correctly**. Otherwise, the entire Value is replaced (p. 226).

The analogy with integers is deliberate: you do not transform `3` into `4`, you assign `4` to `total`. That is exactly what replacement does for a complex Value: `FullName("Vaughn", "Vernon")` becomes `FullName("Vaughn", "L", "Vernon")` by assigning a new instance (p. 226-227). Review corollary: if an ENTITY is created **because** its attributes must change, the assumption should be challenged.

---

## 16. Value equality (p. 227-228)

Two Values are equal if their **types** and **attributes** are equal (p. 227). Powerful consequence: among several equal instances, any one can be assigned to a property without changing its value.

`equals()` therefore compares the exact class, then each attribute via its accessors — which allows derived attributes and assumes a consistent `hashCode()` (p. 227-228).

Useful case: an AGGREGATE root's identity is a Value. It needs value equality and immutability, benefits from being a conceptual whole, and does not need to be replaceable — a root identity never changes — which does not disqualify it (p. 228).

---

## 17. Side-effect-free behavior (p. 228-231)

A method can be a **Side-Effect-Free Function**: it produces a result without modifying its own state (p. 228). All methods of an immutable Value must be. It is the category of **query methods** in Command-Query Separation: "asking a question of an object should not change the answer" (p. 229).

The expressive example is `withMiddleInitial("L")`, which returns a new `FullName` composed of the existing parts and the supplied initial (p. 229): same result as manual replacement, but business logic stays in the model instead of leaking to the client (p. 230).

### When a Value references an ENTITY (p. 230-231)

Should a Value method be allowed to modify an ENTITY passed as parameter? If it does, is it still side-effect-free? "I say no, or less easily" (p. 230).

`businessPriority.priorityOf(product)` is condemned for three reasons: the Value depends on the shape of an ENTITY whereas it should depend only on its type and those of its attributes; the reader does not know which parts of `Product` are used, so the model loses clarity; nobody can easily prove the ENTITY was not modified, so the test becomes difficult (p. 230).

Fix: pass only Values, for example `priority(product.businessPriorityTotals())` (p. 231). And if a primitive type (`float`) is still used to express a concept of the language, a dedicated Value is missing.

---

## 18. Minimalist integration (p. 232-233)

"Where possible, use VALUE OBJECTS to model the concepts of the downstream context when objects from the upstream context circulate there" (p. 232). The criterion is the **number of properties for which responsibility is assumed**: the fewer managed, the better.

`Moderator` is the clear case. Upstream, `User` and `Role` are two rich AGGREGATES; downstream, `Moderator` is a Value containing **no attribute** of `Role`: the class name captures the role played (p. 233). It is created statically, with no synchronization goal with the distant context. This quality contract "relieves the consuming context of a potentially heavy burden" (p. 233).

Explicit exception: if the downstream object must be **eventually consistent** with the partial state of a distant aggregate, an AGGREGATE is needed downstream. "But we should strive to avoid that modeling choice wherever possible" (p. 233).

---

## 19. Standard types (p. 234-239)

**Standard Types** are descriptive objects indicating the type of things: phone type (`Home`, `Mobile`, `Work`, `Other`), currency of a `MonetaryValue` (`AUD`, `CAD`, `EUR`, `USD`…), route of administration of a drug (`IV`, `Oral`, `Topical`) (p. 234).

Immediate benefit: a **nonexistent** currency cannot be assigned. With a `String`, the model can slip into an invalid state — the example is the typo `doolars` (p. 234).

Context rule: a Standard Type can be an ENTITY in its native context (standards body, corporate database). "If possible, we should strive to treat them as Values in our consuming context" (p. 235). They measure and describe, and an instance of `{IV}` is worth any other instance of `{IV}`: interchangeable, replaceable, comparable by value.

### Enum rather than hierarchy

A Java enum is "a very simple way to support a Standard Type": finite number of values, lightweight, side-effect-free by convention (p. 236). `GroupMemberType` (`GROUP`, `USER`) is the example.

Textual description in the model? Often not: descriptions "are usually valid only in the Interface layer" and can come from a view property (p. 236) — a property often localized, hence outside the model.

The enum is also an elegant **State** object: default methods answer `false`, each state overrides them to answer `true`; state changes by replacing the value (p. 236-237). `BacklogItemStatusType` (`PLANNED`, `SCHEDULED`, `COMMITTED`, `DONE`, `REMOVED`) follows the same procedure (p. 237).

### Alternative: shared immutable Value

A shared immutable Value can come from a cached stock, via a **Standard Type Service** or a **Factory** — one provider per family. The client does not know values are stored; immutability makes the cache safe (p. 238). Limit: statically created instances do not update when the reference database changes; synchronizing them would require a custom mechanism, "which could negate the potential usefulness of this approach" (p. 239). Decision to make from the start: these Values will **never** be updated in the consuming context.

Final preference: lean toward the enum, with code generation if the category has many instances (p. 238-239).

---

## 20. Testing VALUE OBJECTS (p. 239-243)

Tests are presented **before** the implementation, to drive the design and show client-side usage (p. 239). The intention is not to prove the model is bulletproof, but to demonstrate "how the objects will be used by clients and what those clients can expect" (p. 239).

Formula to remember: "if we were writing a user manual for the model, we would provide these tests as the most appropriate code examples" (p. 239).

`BusinessPriority` calculates four outputs: cost percentage, total value, value percentage, priority (p. 240). The immutability test protocol is reusable: create the instance, make a **copy via copy constructor**, check equality, execute behavior, check that the instance and its copy are **still equal** (p. 241-242). The last assertion proves absence of side effects; it holds for `costPercentage()`, `priority()`, `totalValue()`, `valuePercentage()`.

Finally: "your model tests should make sense to your domain experts" (p. 243). Non-technical experts, slightly helped, must understand usage, results, and respect for the language.

---

## 21. Implementing (p. 243-249)

Implementation pattern for `BusinessPriority`:

- **`final`** class, `Serializable` — serialization serves remote exchanges and some persistence strategies (p. 244);
- **at least two constructors**: the primary, with the full parameter list, and the **copy constructor** (p. 244);
- the primary initializes state through **private setters**; only it uses self-delegation (p. 244);
- the copy is **shallow**: it delegates to the primary. A deep copy is rarely necessary, and sharing attributes between immutable Values is never a problem (p. 244);
- a **`protected` no-argument constructor**, for Hibernate (p. 247-248);
- `equals()`, `hashCode()`, `toString()` (p. 247);
- **guards** in the setters, even if used only once (p. 248).

The Value can carry a **Strategy/Policy**: `costPercentage()`, `priority()`, `riskPercentage()`, `totalValue()`, `valuePercentage()` take a `BusinessPriorityTotals` and never modify the instance (p. 245-246). No Separated Interface yet, for lack of a second implementation, but evolution is planned.

### Fluent naming

Methods return Values because they are query methods, but **avoid the `get` prefix**: `valuePercentage()` says a human expression, `getValuePercentage()` a technical instruction (p. 246). The JavaBean spec had "a negative impact on object design".

If a tool requires getters (EL, OGNL), use a DTO or a Presentation Model as adapter. "If all else fails, you can design your domain objects with getters" — but **never** with public setters initializing state: that would violate immutability (p. 246).

---

## 22. Persisting VALUE OBJECTS (p. 249-263)

Framework: a Value is not persisted in isolation, but **with the AGGREGATE that contains it**, through its Repository (p. 249). All strategies assume a parent ENTITY holds the reference.

### 22.1 Rejecting the data-model leak (p. 249-251)

The most frequent case is the best: the Value is **denormalized in its parent ENTITY's row**. Storage and retrieval are clean, optimized, without persistence leak (p. 249).

Sometimes a Value must be stored **as an ENTITY** from the relational point of view: its row, its primary key, for example for a collection. Is that a reason to make it an ENTITY in the model? No (p. 249-250).

The four deciding questions (p. 250): is the concept a **thing**, or does it measure / quantify / describe? Does it, correctly modeled, have most of the Value characteristics? Is an ENTITY considered **only** because the database stores rows? Is there a need for a unique identity, to care about instances, and for change continuity?

Typical answer: "Describes, Yes, Yes, No" → VALUE OBJECT. Storage is adapted, not the concept.

General rule: "design your data model for your domain model, not your domain model for your data model" (p. 250). And: "DDD is not about structuring data in a normalized way" (p. 251). Referential integrity, indexes, and reporting have their place — not in driving the model.

### 22.2 ORM and single value (p. 251-253)

A single Value: its attributes go into **separate columns in the parent's row**. Hibernate uses `<component>`, which denormalizes everything while keeping the Value queryable in SQL (p. 251). A Value can contain another: `<component>` elements nest, like `BusinessPriority` carrying only a `ratings` of type `BusinessPriorityRatings` (p. 252).

Naming convention: the **navigation path** becomes the column name — `businessPriority.ratings.benefit` → `business_priority_ratings_benefit`. Result: no JOIN to read a deeply nested Value, and HQL translates the object expression into a column (p. 252-253).

### 22.3 Multiple values serialized in one column (p. 254-255)

The whole collection is serialized as text in a column. Three costs, stated as rejection criteria:

- **Column width.** Number of elements or serialized size may be indeterminate; the row can overflow (MySQL InnoDB: 65,535 bytes per row; Oracle: 4,000 for `VARCHAR2`) (p. 254).
- **No querying.** Attributes are no longer usable in SQL. If one must be queryable, the option falls.
- **Custom Hibernate user type.** Serialization and deserialization must be written — the least troublesome cost, one well-designed type being able to serve all collections (p. 254-255).

### 22.4 Multiple values saved as a database entity (p. 255-259)

The Value type becomes an entity **in the data model**, with table and primary key. Repetition of the warning: this must not make it an ENTITY in the domain (p. 255).

The surrogate is hidden by two Layer Supertypes: `IdentifiedDomainObject` then `IdentifiedValueObject`, a marker subclass whose name documents the compromise (p. 255-256).

`GroupMember` is a Value collected by the `Group` root. It receives a surrogate, is mapped as `<one-to-many>`, and "in every other respect we are dealing with an entity, but **only from the data-model point of view**" (p. 259).

Residual leak, accepted: when fully replacing a collection, call `clear()` before reassigning, otherwise Hibernate leaves orphans (p. 258). On the other hand, `remove()` on a single element is covered automatically: no leak in that case.

### 22.5 Join table (p. 260)

Hibernate can persist a collection in a dedicated table, with the parent's identity as foreign key, without giving entity characteristics to the Value: `<composite-element>` (p. 260). Three weaknesses: a **join** is still needed; if the collection is a `Set`, **no attribute can be null**, because they serve as a composite key to find and delete the element; the mapped Value **cannot itself contain a collection**.

Verdict: "I find this mapping approach limiting enough that it should generally be avoided" (p. 260). Better a well-hidden surrogate.

### 22.6 Enum-as-state (p. 261-263)

Java enums require a dedicated technique: "to date, the Hibernate community does not support enums as a ready-to-use property type" (p. 261). A **custom user type** is needed. The simple answer — storing the textual representation — leads to this `EnumUserType` class to write (p. 262). The mapping references the type by its full path, and the column is a `VARCHAR(5)`, wide enough for `GROUP` or `USER` (p. 262-263).

---

## 23. ENTITY / VALUE OBJECT decision table

| Situation | Answer | Page |
|---|---|---|
| Distinguishing the object from all others is a mandatory constraint | ENTITY | 171 |
| The object must change continually, over a long time, while staying "the same" | ENTITY | 172 |
| The word "change" recurs, and one does not want to replace the whole object | ENTITY | 192, 199 |
| An instance must be found among many (authentication) | ENTITY | 192 |
| A downstream aggregate must remain eventually consistent with a distant aggregate | ENTITY (AGGREGATE) | 233 |
| The concept measures, quantifies, or describes a thing | VALUE OBJECT | 221 |
| The concept is replaceable as a whole when the description changes | VALUE OBJECT | 226 |
| The concept is an aggregate identifier | VALUE OBJECT | 228 |
| The concept represents a role of an upstream aggregate, without synchronization | VALUE OBJECT | 232-233 |
| The concept is a descriptive type (currency, phone type) | VALUE OBJECT, often enum | 234-237 |
| The only argument for an ENTITY is that the database stores rows | VALUE OBJECT | 250 |
| A boolean or simple number, self-sufficient, without behavior | simple attribute acceptable | 232 |
| Two attributes together describe a measure (`amount` + `currency`) | VALUE OBJECT (conceptual whole) | 223-224 |
| A `String` carries domain logic | dedicated VALUE OBJECT | 225 |
| A `Double` carries currency logic | dedicated VALUE OBJECT | 226 |
| The concept must mutate through its behavior, with no possible replacement | ENTITY | 223 |

---

## 24. Table of the four identity strategies

| Strategy | Who generates it | When | Cost | Page |
|---|---|---|---|---|
| Supplied by the user | The human, on input or by selection | Before creation | Unique but possibly wrong identity; costly correction; workflow; poorly suited to high throughput | 174-175 |
| Generated by the application | An algorithm (UUID/GUID, possibly readable composite) | Early, before persistence | Long, unreadable identifier; possible memory overhead; hide from UI | 175-178 |
| Generated by persistence | Sequence or auto-increment | Late, on insertion (or early via dedicated query) | Database round-trip; holes if cache lost; identity absent before `save` | 179-182 |
| Assigned by another BOUNDED CONTEXT | The upstream system, with human selection | Before local creation | Fuzzy matching, state copying, event synchronization; "the most complex" | 183 |

Two rules complete the table: **early by default** if a Domain Event must carry the identity or if new ENTITIES enter a `Set` (p. 184-185); **separate surrogate** if the ORM imposes its native type, hidden and never used as domain identity (p. 186-188).

---

## 25. Table of VALUE OBJECT persistence strategies

| Strategy | When | What it costs the model | Page |
|---|---|---|---|
| Denormalized in the parent row (`<component>`) | A single Value, bounded attributes | Nothing: optimal mapping, queryable, no join | 251-253 |
| Serialized in a single column | Collection, non-queried attributes, predictable width | User type to write; non-interrogable attributes; overflow risk | 254-255 |
| Saved as a database entity (surrogate + table) | Collection to query, `Set` possibly containing nulls | Hidden technical identity; mandatory `clear()` before replacement | 255-259 |
| Join table (`<composite-element>`) | Null-free collection, Value without nested collection | Systematic join; strong constraints; "generally to avoid" | 260 |
| Enum-as-state (custom user type) | Standard Type or State as enum | Hibernate user type to write; text in database | 261-263 |

---

## Warning signals

| Observed signal | What the book says about it | Page |
|---|---|---|
| Every concept has its table and primary key | Entity-think; the model becomes a large costly graph | 220 |
| The "domain model" is mostly getters and setters | Anemic Domain Model; ER was done in Java | 171, 191 |
| A concept is an ENTITY only because the database stores several rows | Impedance mismatch, not a DDD principle | 250, 255 |
| `equals()` compares identity, but it is `null`/`0`/`-1` at creation | New ENTITIES disappear from a `Set` | 185 |
| A full UUID is displayed in a view | "We normally do not want to" show it | 177 |
| An identity setter is public or modifiable afterward | Identity must remain stable for the object's whole life | 188-189 |
| The ENTITY `validate()` method contains the rules | Validation changes faster than the object | 211 |
| The validator throws at the first error | The complete set of results must be collected | 211 |
| A VALUE OBJECT has a public setter or an `update()` | Direct violation of immutability | 246 |
| A client does `substring` / `toUpperCase` on a `String` attribute | Domain logic has leaked out of the model | 225 |
| A Value method takes an ENTITY as parameter | Absence of side effect cannot be proven | 230 |
| A collection of Values is replaced without `clear()` | Orphan elements in the database | 258 |
| A downstream Value is kept synchronized with its origin context | A downstream AGGREGATE was needed, not a Value | 233 |
| An enum is mapped as a standard Hibernate property | No ready-to-use support; custom user type required | 261 |
| A `String` carries a currency or phone type | A nonexistent value (`doolars`) becomes representable | 234 |

---

## What the book forbids

- **Letting the data model dictate the domain model.** "Design your data model for your domain model, not the reverse" (p. 250). Creating an ENTITY because the table has a primary key is a forbidden reversal (p. 250, 255).
- **Using a user-entered value as unique identity without measuring the cost.** It can be unique and wrong; correction then conflicts with immutability (p. 174-175). If it must remain modifiable, it is a matching property.
- **Generating identity late when a Domain Event must carry it.** The event would leave without a valid identity (p. 184).
- **Letting `equals()` compare an identity not yet assigned.** New ENTITIES become equal and the `Set` loses some (p. 185).
- **Exposing the ORM surrogate to the model or clients.** Its visibility "constitutes a persistence leak" (p. 186-187).
- **Burying validation in the ENTITY, or stopping at the first error.** It changes faster than the object, gives it too many responsibilities, and the process must collect a complete set of results (p. 211).
- **Giving public setters to a VALUE OBJECT.** "That would violate their essential characteristic of immutability" (p. 246).
- **Mutating a Value through its behavior.** If mutation is genuinely necessary, it is an ENTITY (p. 223).
- **Having a Value method take an ENTITY as parameter** when Values can be passed: absence of side effect becomes unprovable (p. 230-231).
- **Using `<composite-element>` by default.** Vernon judges it limiting enough to merit "generally being avoided" (p. 260).
