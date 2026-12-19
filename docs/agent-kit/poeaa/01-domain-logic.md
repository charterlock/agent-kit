# Where business logic lives — layers and styles

This file covers Fowler's chapters 1, 2 and 9: the three layers, the choice between business logic styles, and the four patterns that carry them. It answers a single question: **do we need an object model, and from when on?**

## 1. The three layers (ch. 1, PDF 30-38)

Three layers of **responsibility**, not of execution:

| Layer | Responsibility | Quote |
|---|---|---|
| **Presentation** | Display, interpret user commands | "display information… interpret commands" (p. 34) |
| **Domain** | "the real point of the system" (p. 34): calculations, validation, decisions | this is the logic that justifies the application |
| **Data Source** | Communicate with the database, queues, other systems | "communication with databases, messaging systems…" (p. 34) |

**What layering buys** (p. 30): understand one layer without knowing the others, substitute an implementation, minimize dependencies, standardize interfaces, reuse a lower layer for several uses.

**What it costs** (p. 30): layers do not encapsulate everything — adding a field that goes from the UI to the database crosses every layer; each crossing transforms a representation and costs performance.

**The dependency rule**: "The domain and data source should never be dependent on the presentation" (p. 35). No call from the domain or data source to the presentation. That is what makes it possible to change the presentation without touching the rest.

A useful nuance: Fowler **does not require** the presentation to go through the domain. It can read the database directly, then let the domain manipulate the data before display (p. 34). It is less pure and often more practical — provided you do not put business logic there.

**Separate, yes; distribute, no.** Separation can be simple subroutines, then classes, then packages, depending on complexity (p. 35). By contrast, Fowler places distribution, explicit multithreading, the object-relational gap, cross-platform support and extreme performance requirements among the *complexity boosters* (p. 38): each has a development and maintenance cost. Do not separate layers into distinct processes without absolute necessity.

**Consequence for this kit**: a layer is a **conceptual place**. Three folders, three responsibilities, one machine — that is already layering. `clean-architecture` owns dependency direction; this file only names the three places.

## 2. Choosing a business logic style (ch. 2, PDF 39-46)

Three styles, one criterion: **the complexity of the business logic**. Fowler refuses to measure it: "you should use a Domain Model whenever the complexity of your domain logic is greater than 7.42" (p. 43) — the joke says exactly what it means. In practice, experienced people are asked to judge from the requirements (p. 43).

### The three styles in one table

| Style | Form | An instance represents | Strength | Breaking point |
|---|---|---|---|---|
| **Transaction Script** | one procedure per transaction | nothing: the procedure | simplicity, obvious transactional boundary | duplication between transactions as soon as rules look alike |
| **Domain Model** | one object per domain entity | an entity | structures complex logic, polymorphism, strategies | learning cost and object-relational mapping |
| **Table Module** | one class per table, **a single instance** | the whole table | encapsulation over a `Record Set`, GUI integration | no object identity, no instance-to-instance relationship, weak polymorphism |

### Transaction Script (ch. 9, PDF 122-127)

"Organizes business logic by procedures where each procedure handles a single request from the presentation" (p. 122). One transaction, one procedure: read the input, validate, compute, write, answer.

**When** (p. 123): little logic, a team that is starting out, a need to move fast. The natural organization is one procedure per action — not a catch-all class.

**The exit signal**: duplication between transactions. "Since the whole point is to handle one transaction, any common code tends to be duplicated" (p. 123). Factoring delays the problem; it does not remove it when rules diverge.

**The direction of change**: you can refactor a Transaction Script toward a Domain Model, the reverse is rarely profitable (p. 44). Fowler therefore advises aiming right early, while recalling: "don't rule out Transaction Script" (p. 123).

**Example** (p. 123-127): *revenue recognition*. Three product types, three accounting rules. The script chooses the rule via a cascade of `if`s on the product type, and delegates SQL to a `Table Data Gateway`. The listing is Java; the structure — a conditional switch at the center — is the real content.

### Domain Model (ch. 9, PDF 128-135)

"An object model of the domain that incorporates both behavior and data" (p. 128). The model mixes data and behavior, uses multivalued attributes, associations and inheritance.

**Two degrees, not one** (p. 128-129):

| | Simple Domain Model | Rich Domain Model |
|---|---|---|
| Relation to the database | one object per table | independent of the schema |
| Techniques | little or no inheritance | inheritance, strategies, GoF patterns |
| Mapping | `Active Record` is enough | `Data Mapper` required |

**The cost**: learning ("several months… before their paradigms are shifted", p. 41) and mapping. "The richer your Domain Model, the more complex your mapping" (p. 41). The mapping layer is a fixed cost: expensive to build, profitable afterward.

**POJOs rather than entity beans** (p. 130): Fowler recommends ordinary objects, testable outside the container, rather than entity beans that impose the container, a connected database and difficult debugging. The transposed lesson: **the model must not depend on the persistence runtime**.

**The example** (p. 131-135): the same revenue recognition rules, but distributed. `Contract` knows its `RevenueRecognition`s; `Product` carries a `RecognitionStrategy`; each strategy knows how to calculate. The `if`s on product type have disappeared — the decision is made at construction, not at each calculation (p. 134-135). That is the structural gain of the rich model: **the conditional becomes a relationship between objects**.

Fowler accepts a limitation of method: he does not show the mapping in the example (p. 135). "The whole point of a Domain Model is to hide the database" — hiding it in the example reflects actual use.

### Table Module (ch. 9, PDF 136-142)

"A single instance that handles the business logic for all rows in a database table or view" (p. 136). A Domain Model `Employee` = one employee; a Table Module = the employee table, and every operation on an employee passes its ID (p. 137).

**Without object identity**: that is the decisive difference. No instance-to-instance relationship, no fine-grained polymorphism (p. 138). The pattern lives on a `Record Set` — a tabular in-memory representation (p. 137).

**When** (p. 138-139): the environment provides a first-class `Record Set` and tools that work on it (COM, .NET/ADO). Fowler is clear: in such an environment, he sees no reason to use a Transaction Script; without that tooling, he sees no reason to use Table Module (p. 44).

**The transposable lesson**: Table Module is not a "bad Domain Model". It is a choice to embrace the tabular structure when the ecosystem puts it at the center. If the ecosystem does not, the pattern brings nothing.

### The tipping point, in signals

| Observed signal | What it indicates | Style |
|---|---|---|
| Stable, few rules, one procedure per action | no structure to carry | Transaction Script |
| Duplication between transactions, cascade of `if` on a type | logic repeats and branches | Domain Model |
| Environment centered on `Record Set`s, tabular tools | the data structure is already the table | Table Module |
| Volatile rules, several algorithms for the same calculation | polymorphism pays | rich Domain Model |
| Team that knows object models | entry cost amortized | Domain Model earlier |
| Team that does not know them | entry cost not amortized | start simple, refactor |

The styles **are not exclusive**: "it's quite common to use Transaction Script for some of the domain logic and Table Module or Domain Model for the rest" (p. 44).

## 3. Service Layer (ch. 2 PDF 45, ch. 9 PDF 143-149)

"Defines an application's boundary with a layer of services that establishes a set of available operations and coordinates the application's response in each operation" (p. 143, Randy Stafford).

**Two logics, not one** (p. 144):

| | Domain logic | Application logic |
|---|---|---|
| Object | the business problem: calculate revenue recognition | the application responsibility: notify, publish, orchestrate |
| Owner | the Domain Model | the Service Layer |
| If mixed | the model becomes less reusable and more coupled to the application | application logic is hard to replace (workflow, messaging) |

This is the chapter's most useful distinction, and the one most often missing in real code: **an application service contains no business rule** — it coordinates. `ddd-implementing` says the same thing in Vernon's vocabulary; this file gives the sharing criterion.

**Three dosages** (p. 45):

1. **Pure Facade**: all logic is in the domain, the Service Layer relays and carries boundaries (transaction, security).
2. **Operation script**: application logic (and sometimes business logic) is in the service methods; the domain is simple, often `Active Record`.
3. **Controller-entity**: logic specific to a use case is in the service, shared logic in the entities. Fowler admits he does not like this dosage: use-case controllers, like any Transaction Script, encourage duplication (p. 45).

**When to omit it** (p. 146): a single client type and no response involving several transactional resources. Adding the layer "just in case" is a cost without benefit.

**Do not confuse it with Session Facade** (p. 146): Session Facade was born from the need to hide the cost of remote calls on entity beans; Service Layer is an application boundary, independent of technology. The confusion is frequent and leads to distributing what does not need to be distributed.

## 4. Accepted mistakes and dead ends

- **The complexity curve is not quantified.** Fowler says so and makes fun of it (p. 43). Do not turn "7.42" into a threshold: it is a joke about the absence of a metric.
- **The myth of the definitive choice.** Changing from Transaction Script → Domain Model is feasible; the reverse is costly (p. 44). That is not a reason not to choose early, but it is not a condemnation.
- **EJBs and entity beans** (p. 130): Fowler judges them suitable for modest logic, not a rich model. The digest retains the principle — independence of the model from the runtime — not the technological conclusion of 2002.
- **Table Module tied to `Record Set`**: the pattern loses its reason to exist outside an ecosystem that provides that structure (p. 44, 138-139). Transposing it into an environment without `Record Set` produces a layer of objects without identity, without benefit.
- **Service Layer is not a catch-all**: putting business logic there empties the domain and creates an anemic model. That is Fowler's warning (p. 144) and that of `ddd-implementing` (thin application service).

## 5. What this file does not give

- **No transposed code.** The book's Java and C# listings are not copied: they illustrate a distribution of responsibilities, not an API.
- **No ORM or framework recommendation.** The choice of style precedes the tool; `Data Mapper` and `Active Record` are defined in the next file.
- **No aggregate rule.** The consistency boundary belongs to `ddd-tactical` and `ddd-implementing`; this file talks about layers and styles, not invariants.
- **No testing strategy.** The test that proves a transactional boundary is handled by `ddd-implementing` § 9.

## 6. Vocabulary

| Term | Meaning in this file |
|---|---|
| **Layer** | logical responsibility (presentation, domain, data source), not a process |
| **Transaction Script** | one procedure per transaction |
| **Domain Model** | objects that carry data and behavior |
| **Table Module** | one instance for an entire table |
| **Service Layer** | application boundary; coordinates, does not decide business rules |
| **Record Set** | tabular in-memory representation, at the center of Table Module |
| **Complexity booster** | distribution, multithreading, object-relational gap, cross-platform, extreme performance |
