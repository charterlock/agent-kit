# Chapters 20 to 25 — The Clean Architecture (p. 185-218)

The whole model holds in one sentence, and that sentence is a prohibition: the code of the inner circles must know nothing of the outer circles. The rest — Entities, use cases, adapters, presenters, partial boundaries — is only the obstinate application of this rule, and the inventory of what it costs.

> "Source code dependencies must point only inward, toward higher-level policies." (p. 197)

This digest follows the order of the book: define the business rules (ch. 20), require that they scream their use (ch. 21), lay down the circles and the rule (ch. 22), make the boundaries testable (ch. 23), implement them halfway when rational (ch. 24), and acknowledge that they are everywhere (ch. 25).

---

## 1. Business rules: Entities and use cases (p. 185-190)

### The strict definition

> "Strictly speaking, business rules are rules or procedures that make or save the business money." (p. 185)

The precision that follows is even more demanding: these rules would make or save money **even without a computer**, even executed by hand. An interest rate of N% is a business rule, whether the calculation is done by a program or by an employee with an abacus.

One then distinguishes:

| Term | Definition | Example |
|---|---|---|
| **Critical Business Rules** | rules critical to the business, existing without a system | loan interest, inventory |
| **Critical Business Data** | data needed by these rules, existing without a system | balance, rate, schedule |
| **Entity** | object that gathers both in a single, separate module | `Loan` |

### ENTITIES

An Entity "embodies a small set of critical business rules operating on Critical Business Data" (p. 186). It contains the data or accesses them very easily; its interface is made of the functions implementing the rules. The book's example: a `Loan` class with three critical data and three rules at its interface.

The property that matters is not elegance, it is isolation: "This class stands alone as a representative of the business." It has no database, no user interface, no third-party framework; it could serve the business in any system, whatever the mode of presentation or storage.

> "The Entity is pure business and nothing else." (p. 187)

Two precisions defuse two frequent misunderstandings. First, the word "class" should not worry: no obligation to use an object language. It is enough to bind critical data and rules in a single, separate software module. Second, "pure" does not mean "without behavior": the Entity is precisely where the most general business behavior resides.

### USE CASES

Not all rules are that pure. Some make money only by defining and constraining the operation of an **automated** system; they would make no sense in a manual environment (p. 187).

The example is a bank loan journey: the bank requires that contact information be entered and validated, and that the credit score be ≥ 500, before reaching the monthly payment estimate screen. This is a use case: the description of a way of using the automated system — inputs provided, outputs returned, processing steps.

| | Entity | Use case |
|---|---|---|
| Scope | enterprise, several applications | a single application |
| Nature of rules | Critical Business Rules | rules **specific to the application** |
| Distance from IO | the greatest | closer to input-output |
| Dependency | does not know the use cases | depends on the Entities |
| Page | 186-189 | 187-189 |

A use case does **not** describe the interface: it informally indicates the data that enter and leave, nothing more. Impossible, on reading it, to tell whether the application is web, thick client, console or pure service. "How the data gets in and out of the system is irrelevant to the use cases" (p. 188).

It is an object: functions that implement the application rules, and data elements — inputs, outputs, references to the Entities concerned. And it **controls** the Entities without them knowing:

> "Use cases control the dance of the Entities." (p. 188)

The justification of the level is that of chapter 19, applied: use cases are specific to an application, hence close to IO; Entities are generalizations usable in several applications, hence far away. Hence the arrow:

> "Use cases depend on Entities; Entities do not depend on use cases." (p. 189)

This is DIP in action. An Entity that imported a use case type would be the signal of a failed inversion.

### Request and response models

A use case receives data and produces some. It must have **no idea** of the means of communication: above all no HTML or SQL in the use case class (p. 189).

The solution is a pair of simple structures: request on input, response on output.

> "These data structures are not dependent on anything." (p. 189)

Concretely: no inheritance from `HttpRequest` or `HttpResponse`, no knowledge of the web, no interface attribute. This absence of dependency is **critical**: if the models depend on something, all the use cases that use them inherit it indirectly.

The temptation to refuse explicitly: making the models carry references to Entities, on the pretext that they share a lot of data. Their purposes differ, their reasons to change differ; binding them violates CCP and SRP. The announced result is precise: "lots of tramp data, and lots of conditionals in your code" (p. 189).

Conclusion of the chapter: business rules are the reason the system exists, "the family jewels" (p. 189). They must stay pure, be the core around which other concerns plug in, and constitute the most independent and reusable code of the system.

---

## 2. Screaming Architecture (p. 191-194)

### What the plan screams

The plans of a single-family house show an entrance, a hall, a living room, a dining room, a nearby kitchen, a breakfast nook, a family room. No doubt: the architecture screams "HOME". The plans of a library show a large hall, a lending desk, reading rooms, meeting rooms, stacks: it screams "LIBRARY" (p. 191-192).

The transposed question is the fastest test in the whole book: what does the architecture of your application scream? When one looks at the top-level directory and the highest package, does one read "Health Care System", "Accounting System", "Inventory Management System" — or "Rails", "Spring/Hibernate", "ASP" (p. 192)?

### The theme

Jacobson, in *Object Oriented Software Engineering*, has the subtitle *A Use Case Driven Approach*. His thesis: software architectures are structures that **support the use cases** of the system. A house screams its uses; an application must scream its own (p. 192).

Hence the consequence, formulated as a prohibition:

> "Frameworks are tools to be used, not architectures to be conformed to." (p. 192)

And the logical argument that makes it hard to get around: if your architecture is based on a framework, it cannot be based on your use cases. The two cannot occupy the same place.

### The goal

A good architecture is centered on use cases, which makes it possible to describe the structures that support them **without committing** to frameworks, tools or environments (p. 192). The house analogy is precise: the architect's first concern is that the house be habitable, not that it be made of brick. They arrange for the owner to choose the facade material — brick, stone, cedar — later, once the uses are satisfied.

> "Frameworks are options to be left open." (p. 192)

Therefore: do not decide on Rails, Spring, Hibernate, Tomcat or MySQL for a long time; and make it easy to change one's mind. A good architecture puts use cases forward and decouples them from peripheral concerns.

### "And the web?"

Is the web an architecture? Does being delivered on the web dictate the structure? No: "The web is a delivery mechanism—an IO device" (p. 193). It is a detail, which must not dominate the structure. The decision to deliver on the web is itself **deferrable**; the architecture must be as ignorant as possible of the delivery mode, and allow console, web, thick client or web service without fundamental change.

### Frameworks are tools, not lifestyles

The passage is a sociological as much as a technical warning. Framework authors deeply believe in their framework; their examples are written from the point of view of a believer, and the other authors who speak of them are disciples. They show "the way" and often adopt a total position: "all-encompassing, all-pervading, let-the-framework-do-everything" (p. 193).

"This is not the position you want to take." One must look at each framework with a blasé, skeptical eye: yes, it may help, but at what cost? How to use it, and how to **protect** oneself from it? How to preserve the emphasis on use cases? A strategy is needed that prevents the framework from taking over the architecture (p. 193).

### Testable architectures

The verification criterion is immediate: if the architecture is truly centered on use cases and if frameworks are kept at a distance, then **all** use cases must be unit-testable without any framework in place. No web server to start, no database to connect. Entities are ordinary objects without dependency; use case objects coordinate the Entities; the whole is testable *in situ* (p. 193-194).

This is where chapter 21 and chapter 23 meet: testability is not a bonus, it is the proof that the boundary exists.

### Conclusion

> The architecture must talk about the system, not about the frameworks used.

If the system is a health care system, a new programmer must open the repository and think: "Oh, this is a health care system." They must be able to learn all the use cases without knowing how the system is delivered. The final dialogue of the chapter is worth keeping as a review criterion:

- "We see some things that look like models—but where are the views and controllers?"
- "Oh, those are details that needn't concern us at the moment. We'll decide about them later." (p. 194)

---

## 3. THE CLEAN ARCHITECTURE (p. 195-201)

### One family, one objective

The model integrates several traditions: Alistair Cockburn's hexagonal architecture (Ports and Adapters), adopted by Steve Freeman and Nat Pryce; DCI by James Coplien and Trygve Reenskaug; BCE by Ivar Jacobson (p. 195). They differ in detail, not in objective: the **separation of concerns**, obtained by breaking the software into layers, with at least one layer for business rules and one for interfaces.

Five properties follow (p. 196):

| Property | Book's formulation |
|---|---|
| Independent of frameworks | the architecture does not depend on the existence of a library; frameworks remain tools |
| Testable | business rules are tested without UI, database, web server or any external element |
| Independent of the UI | a web UI replaceable by a console, without touching the rules |
| Independent of the database | Oracle or SQL Server replaceable by Mongo, BigTable, CouchDB |
| Independent of any external agency | the rules know nothing of the interfaces to the outside world |

### The circles

The concentric circles represent zones of software: the further inward, the higher the level. "The outer circles are mechanisms. The inner circles are policies" (p. 197).

| Circle | Content | What is allowed to enter it | Page |
|---|---|---|---|
| **Entities** | enterprise Critical Business Rules; the most general objects, least likely to change | nothing external: no navigation, no security, no framework type | 197 |
| **Use Cases** | application-specific business rules; orchestration of the flow toward Entities | Entities, request/response models, output ports defined by the use case | 197-198 |
| **Interface Adapters** | presenters, views, controllers, data conversion, SQL | use case interfaces, view models, data structures; SQL remains confined there | 198 |
| **Frameworks & Drivers** | database, web framework, tools; glue code | nothing is imposed inward: this layer is meant to be replaced | 198 |

Details of the circles:

- **Entities.** They encapsulate the critical rules **at the enterprise scale**. Object with methods, or set of structures and functions: it does not matter, as long as they serve several applications. In a single application, they are the most general business objects. They change the least when the outside changes: a modification of navigation or security must not reach them (p. 197).
- **Use cases.** They contain the **application** rules, orchestrate the flow of data to and from the Entities, and direct the Entities to achieve the goal of the use case. This circle is not expected to be affected by the database, the UI or frameworks; it is expected, however, to change when the **operation** of the application changes (p. 197-198).
- **Interface adapters.** They convert from a format convenient for use cases and Entities to a format convenient for the external agency. The MVC of a GUI is **entirely** here: presenters, views, controllers. The models are data structures passed from the controller to the use case, then from the use case to the presenter and the view. No inner code knows the database; if it is SQL, **all** the SQL is confined to this layer (p. 198).
- **Frameworks and drivers.** Hardly anything is written there except glue toward the next circle. "The web is a detail. The database is a detail. We keep these things on the outside where they can do little harm" (p. 198).

### The rule

The rule that makes the architecture work is stated in one sentence, and it is the constraint of the whole model:

> "Source code dependencies must point only inward, toward higher-level policies." (p. 197)

> "Nothing in an inner circle can know anything at all about something in an outer circle." (p. 197)

The formulation is severe to a degree one must appreciate: the **name** of something declared outside must not be **mentioned** inside — functions, classes, variables, any named software entity. And data formats declared outside must not be used inside, especially if they are generated by an external framework. Nothing external must impact the inside.

### Only four circles?

No. The circles are **schematic**: more may be needed, and no rule requires exactly four. But the dependency rule always applies: "the Dependency Rule always applies. Source code dependencies always point inward" (p. 199). The further inward one goes, the higher the level of abstraction and policy; the outer circle is made of low-level concrete details, the inner circle is the most general and the highest.

### Crossing a boundary

The scenario of figure 22.1 is that of a controller and a presenter communicating with the use cases of the next circle. The **flow of control** starts in the controller, crosses the use case, and ends in the presenter. The **code dependencies** all point inward, toward the use cases.

The contradiction is only apparent; it is resolved by DIP: interfaces and inheritance are arranged so that code dependencies oppose the flow of control at the right places (p. 199). Concrete case: the use case must call the presenter, but the direct call would violate the rule. The use case therefore calls an interface it owns — the *use case output port*, in the inner circle — and the presenter, outside, implements it.

> Dynamic polymorphism is used to create code dependencies that go against the flow of control, regardless of the direction of that flow.

### Which data cross

Simple structures: structs, DTOs, function arguments, hashmap, any object — what matters is that they be **isolated and simple** (p. 199). What one does not do: pass Entity objects or database rows. A database framework readily returns a "row structure"; letting it in violates the rule, since it forces an inner circle to know an outer circle.

> "when we pass data across a boundary, it is always in the form that is most convenient for the inner circle" (p. 200)

### The typical scenario

The flow of a Java web system with a database (p. 200-201):

1. the web server collects the data and hands them to the `Controller`;
2. the `Controller` packs them into a POJO and passes it through `InputBoundary` to the `UseCaseInteractor`;
3. the interactor interprets the data, controls the dance of the `Entities`, and uses `DataAccessInterface` to load into memory what they need;
4. it gathers the data from the Entities and builds `OutputData`, another POJO;
5. `OutputData` passes through `OutputBoundary` to the `Presenter`;
6. the presenter repacks it into a `ViewModel`: already formatted strings, booleans for grayed-out buttons, menu and field names;
7. the `View` has almost nothing left to do: copy the ViewModel into the HTML page.

All dependencies cross boundaries inward. And the conclusion is modest: conforming to these rules is not difficult, and it makes the system intrinsically testable; when the database or the web framework becomes obsolete, it is replaced "with a minimum of fuss" (p. 201).

### Table of the Dependency Rule

| What is allowed | What is forbidden | Concrete example | Page |
|---|---|---|---|
| Naming an interface **defined** in the inner circle, and implementing it outside | Directly naming an external class, function or variable | the use case calls `OutputBoundary`; the `Presenter` implements it | 197, 199 |
| Passing simple data structures across | Passing Entity objects or database rows across | the "row structure" returned by a database framework | 199-200 |
| Inverting the dependency to oppose the flow of control | Calling the presenter directly from the use case | `Presenter` named in the interactor's code | 199 |
| Using self-contained request/response models | Deriving these models from framework types | a model inheriting from `HttpRequest` / `HttpResponse` | 189, 197 |
| Confining SQL to interface adapters | Writing SQL in use cases | a query in the interactor | 198 |
| Using formats declared inside | Using a format generated by an external framework | an ORM DTO used in the use case circle | 197 |

---

## 4. Presenters and Humble Objects (p. 202-205)

### The pattern

Presenters are a form of the **Humble Object**, a pattern born to help unit testers separate behaviors that are hard to test from those that are easy (p. 202). The idea fits in one sentence: split the behavior into two modules. One is **humble**; it contains the hard-to-test behaviors, reduced to their simplest expression. The other contains everything removed from the humble one and which, for its part, is testable.

The founding example is the GUI: hard to unit-test, because one would have to see the screen and check that the right elements are on it. Yet most of a GUI's behavior is easy to test. Hence the separation into `Presenter` and `View` (p. 203).

### Presenter and view

> "The View is the humble object that is hard to test." (p. 203)

The `View` moves data to the GUI, it does not process them. The `Presenter`, for its part, receives the data from the application and formats them so that the view has nothing left to do but display them. The catalog of transformations is deliberately prosaic, and that is what makes it convincing:

| Application data | What the presenter does | What the view receives |
|---|---|---|
| `Date` | formatting into a suitable string | a `String` |
| `Currency` | decimals and currency symbols | a `String` |
| negative value | position of a boolean | a "red" flag |
| button, menu, radio, checkbox, field | name + state | `String` and `Boolean` in the ViewModel |
| array of numbers | formatting of each cell | array of formatted strings |

Everything that appears on screen and is controlled by the application is represented in the ViewModel by a string, a boolean or an enum. All that remains for the view is loading. "Thus the View is humble" (p. 203).

### Testability and architecture

Testability has long been recognized as an attribute of good architectures. The Humble Object is a privileged example, because the separation between testable and non-testable **often defines an architectural boundary**: the Presenter/View boundary is one, there are many others (p. 204).

### Database gateways

Between the use case interactors and the database are the **gateways**. They are polymorphic interfaces exposing one method per possible CRUD operation (p. 204). The example given is deliberately business-oriented: `getLastNamesOfUsersWhoLoggedInAfter(Date)` returns a list of names. The method states the need, not the query.

The setup is as follows:

- no SQL in the use case layer;
- gateway interfaces with the right methods;
- implementations in the database layer — **these are the humble object**: they are content to use SQL or the database interface;
- the interactors, for their part, are not humble — they encapsulate the application rules — but they are **testable**, because the gateways can be replaced by stubs and test doubles.

### Data mappers

The question asked is that of the home layer for ORMs such as Hibernate. The answer starts with an argued provocation:

> "There is no such thing as an object relational mapper (ORM)." (p. 204)

Reason: objects are not data structures, at least not from the point of view of their users. Data are private; the user sees only the public methods. "From the user's point of view, an object is simply a set of operations." A data structure, conversely, is a set of public variables without implicit behavior. ORMs should therefore be called **data mappers**: they load data from relational tables into data structures (p. 204-205).

Where to place them? In the database layer. They form another Humble Object-type boundary, between the gateway interfaces and the database itself.

### Service listeners

The pattern also applies to services. On output, the application loads simple structures, passes them to the boundary, and modules format and send them. On input, **service listeners** receive the data from the service interface, format them into a simple structure usable by the application, and the structure crosses the boundary (p. 205).

### Table of the Humble Object

| Component | Humble part | Testable part | Page |
|---|---|---|---|
| Screen | `View`: moves the ViewModel to the screen, without processing | `Presenter`: formatting, strings, booleans, names | 203 |
| Data access | gateway implementation: SQL | interactor + gateway interface replaceable by a double | 204 |
| Object persistence | ORM / data mapper: loading rows | gateway interface, application rules | 204-205 |
| Service input | service listener: reception and formatting from the service | application data structures | 205 |
| Service output | sending module: formatting and sending | simple structures on the application side | 205 |

Conclusion: at every architectural boundary, the Humble Object lurks. Communication almost always involves a simple data structure, and the boundary frequently separates the hard-to-test from the easy-to-test. Its use at boundaries "vastly increases the testability of the entire system" (p. 205).

---

## 5. Partial boundaries (p. 206-209)

### The cost, and the bet

A complete boundary is expensive: reciprocal `Boundary` interfaces, input and output data structures, all the dependency management to make both sides independently compilable and deployable. And it is expensive to **maintain** (p. 206).

A good architect may judge the cost too high while wanting to **keep the place** for the future boundary. Martin names the conflict: the agile community disapproves of this anticipated design in the name of YAGNI — "You Aren't Going to Need It". The reply is honest and weak: "Yeah, but I might" (p. 206-207). Hence three ways to implement a **partial** boundary.

### Skipping the last step

One does all the work of a complete boundary — reciprocal interfaces, input/output structures, preparatory design — then compiles and deploys everything as **a single component** (p. 207).

| What the partial boundary keeps | What it avoids |
|---|---|
| interfaces, structures, design | administration of several components |
| the possibility of separating later | version tracking, release management |

This is not a detail: "That difference should not be taken lightly." It was the initial strategy of FitNesse: the web server component was designed separable from the wiki and the tests, to allow other web applications, without imposing two downloads — the "download and go" rule, a single jar (p. 207).

The story also gives **the danger**: as it became clear that a separate web component would never serve, the separation weakened; dependencies crossed the line in the wrong direction; today, separating again would be a chore (p. 207). An unmaintained partial boundary degrades.

### One-dimensional boundaries

The complete boundary maintains isolation **in both directions**, which is expensive to set up and maintain. A simpler structure reserves the place: the classic **Strategy**. A `ServiceBoundary` interface is used by clients and implemented by `ServiceImpl` (p. 207-208).

The merit: the necessary dependency inversion is in place, the `Client` is isolated from the implementation. The weakness: without reciprocal interfaces, **nothing** prevents a dependency from coming back — the "nasty dotted arrow" of the diagram. Only the diligence and discipline of developers and architects hold the line (p. 208).

### Facades

Even simpler: the facade sacrifices even dependency inversion. A `Facade` class lists services as methods and delegates to classes the client is not supposed to reach (p. 208).

Two costs are explicitly pointed out: the client has a **transitive** dependency on all the service classes; in a static language, a code change in a `Service` forces recompilation of the `Client`. And dependency returns are easy to create with this structure (p. 209).

### Conclusion

Three examples, not a catalog: many others exist. Each has its costs and benefits, each is appropriate in certain contexts as a **placeholder** for a complete boundary, each can degrade if the boundary never materializes (p. 209). And the decision is explicitly the architect's: where a boundary could one day exist, and whether to implement it fully or partially.

---

## 6. Layers and boundaries (p. 210-218)

### The three-component model is not enough

UI, business rules, database: that is enough for simple systems, insufficient for most (p. 210). The chapter demonstrates it on a trivial game, *Hunt the Wumpus* (1972): commands `GO EAST`, `SHOOT WEST`; the player hunts a Wumpus in caves, avoids traps and pits; the text renders what they see, smell, hear.

Hypothesis 1: keep the text UI but decouple it from the rules, to localize the game. The rules expose a language-independent API; the UI translates. Handled well, any number of UIs reuse the same rules, which are unaware of language (p. 211).

Hypothesis 2: the game state persists — flash, cloud, RAM. The rules must not know the details; a storage API, dependencies directed according to the Dependency Rule (p. 211-212).

### "Clean architecture?"

One could apply the Clean Architecture as is: use cases, boundaries, entities, data structures. The relevant question is elsewhere: **have all the significant boundaries been found** (p. 212)?

No. Language is only one axis of change of the UI; the **mechanism** of communication is another — shell window, SMS, messaging application. There is therefore a potential boundary between language and delivery mechanism: an API that isolates one from the other.

Figure 25.3 becomes complex, but without surprise (p. 212-213). Dotted outlines mark abstract components that define an API implemented above or below:

- `Language API` is implemented by `English` and `Spanish`;
- `GameRules` talks to `Language` through an API that **`GameRules` defines** and `Language` implements;
- `Language` talks to `TextDelivery` through an API that **`Language` defines** and `TextDelivery` implements;
- inside each component are polymorphic `Boundary` interfaces in both directions.

> "The API is defined and owned by the user, rather than by the implementer." (p. 213)

This is the clearest formulation of the inversion principle in the whole book. The simplified figure keeps only the API components, with all arrows pointing upward: `GameRules` at the top, because it contains the highest-level policies (p. 214).

### The flows

Information enters through `TextDelivery`, at bottom left, rises through `Language`, which translates it into commands for `GameRules`; the latter processes it and sends data to `DataStorage`, at bottom right; then it returns the output to `Language`, which retranslates it, and `TextDelivery` delivers it (p. 214).

The structure thus divides the flow into **two streams**: on the left, communication with the user; on the right, persistence. Both meet at the top, in `GameRules`, the ultimate processor. Page-Jones would have called this component the **Central Transform** (p. 214, note 3).

### Crossing flows

Are there always two streams? No. A networked multiplayer version adds a `Network` component, and the flow divides into **three** streams, all controlled by `GameRules` (p. 214-215). The more the system becomes complex, the more the structure divides.

### Dividing flows

Streams do not necessarily meet in a single component. Inside `GameRules`:

| Level | Policy | Examples |
|---|---|---|
| Lower | map mechanics | cave connections, objects present, movement, events |
| Higher | player state | health, cost or benefit of an event, victory or defeat |

The mechanics declare events (`FoundFood`, `FellInPit`) to the higher policy, which manages the player state and ultimately decides whether they win or lose (p. 215).

Should there be a boundary between `MoveManagement` and `PlayerManagement`? The test is operational: imagine a massively multiplayer version, with `MoveManagement` local on the player's machine and `PlayerManagement` on a server offering a microservice API to all connected `MoveManagement` instances. In that case, "a full-fledged architectural boundary exists" (p. 216). The boundary is not in the concept; it is in the deployment.

### Conclusion: seeing the future, then watching

Why this absurd example, a program that would fit in 200 lines of Kornshell? To show that "architectural boundaries exist everywhere" (p. 217), that the architect must recognize those that are necessary, and that fully implemented boundaries are expensive — but that ignored boundaries are very expensive to add later, **even** with complete tests and refactoring discipline.

The YAGNI conflict is acknowledged without being resolved by a formula. On one hand, do not anticipate abstraction: "over-engineering is often much worse than under-engineering". On the other, the cost of late addition can be very high.

> "O Software Architect, you must see the future. You must guess—intelligently." (p. 217)

And above all, this is not a single decision at the start of a project. One **watches**: one notes where boundaries might be required, watches for the first sign of friction due to their absence, weighs the cost of implementation against the cost of ignorance, and revises frequently. The goal is to place the boundary at the **inflection point** where implementing it becomes cheaper than ignoring it.

> "It takes a watchful eye." (p. 218)

---

## Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| An Entity imports a framework, database or UI type | It is no longer "pure business"; the dependency is inverted the wrong way | 187, 197 |
| A use case contains SQL or HTML | The request/response models are not independent | 189 |
| The request/response models reference Entities | Violation of CCP and SRP; *tramp data* and cascading conditionals | 189 |
| The top directory is called `controllers`, `models`, `views` | The architecture screams the framework, not the domain | 192 |
| The framework imposes the package structure | The architecture can no longer be based on use cases | 192 |
| Tests require a web server or a database | The boundary does not exist; the architecture is not testable | 193-194 |
| An external class name appears in the inner circle | Literal violation of the Dependency Rule | 197 |
| A database row or ORM DTO crosses inward | The external format constrains the inner circle | 197, 199-200 |
| The use case calls the presenter directly | The inversion is not done; an output port is missing | 199 |
| The view formats dates, amounts, labels | It is no longer humble; the presenter has been bypassed | 203 |
| An interactor contains SQL instead of calling a gateway | The database layer leaks into use cases | 204 |
| An "ORM" is presented as an object mapper | "There is no such thing as an object relational mapper"; they are data mappers | 204 |
| A partial boundary is no longer monitored | Dependencies cross in the wrong direction; separating again becomes a chore | 207-208 |
| The client recompiles on every change to a service | Facade: transitive dependency, no inversion | 209 |
| A boundary is added after the fact, in an emergency | Very expensive, even with tests and refactoring | 217 |
| Every boundary is implemented "just in case" | Over-engineering; often worse than under-engineering | 217 |

## What the book forbids

- **Mixing critical rules and application rules**: the Entity is "pure business and nothing else" (p. 187).
- **Making Entities know the use cases**: the dependency goes from use cases to Entities, never the reverse (p. 189).
- **Letting a use case know HTML, SQL or the web** (p. 189).
- **Making request/response models depend on a framework type**: "not dependent on anything" (p. 189).
- **Basing the architecture on a framework**: it is a tool, not a lifestyle (p. 192).
- **Treating the web as an architecture**: it is a delivery mechanism, an IO device (p. 193).
- **Naming, in an inner circle, anything from an outer circle** — functions, classes, variables, data formats (p. 197).
- **Passing Entity objects or database rows** inward (p. 199-200).
- **Leaving SQL outside interface adapters** (p. 198).
- **Letting the view process data**: it moves, it does not format (p. 203).
- **Believing that an ORM maps objects**: it maps data to structures (p. 204).
- **Adding a boundary at the last moment without preparing it**, or implementing it everywhere in anticipation: both are expensive (p. 217).

## Note on figures

The figures in these chapters (20.1 to 25.7) are **images** in the source file; they are not described beyond what the text says about them: 20.1 the `Loan` Entity in UML, 20.2 a use case, 22.1 the circles, 22.2 the typical scenario, 24.1 Strategy, 24.2 Facade, 25.1 to 25.7 the progression of Hunt the Wumpus.

Two vocabulary precisions, often a source of error:

- "use case" in chapter 20 designates the **object** that carries the application rules, not the textual description of the need. The book uses the same word for both; context decides.
- "boundary" in chapter 24 designates the `Boundary` **interface** (the contract), not the conceptual line of chapter 17. A complete boundary has reciprocal `Boundary` interfaces; a facade has none.
