# Object-oriented style and emergent design — chapters 6-8

Three chapters, one question: **where does an object's boundary run, and what justifies it?** Chapter 6 sets out the authors' aesthetic position — what they consider good object-oriented design, and why. Chapter 7 shows the mechanics: how test-first, and mocks in particular, push the code toward that aesthetic. Chapter 8 handles the case where the aesthetic meets code we do not control: the only negotiable boundary is then the integration boundary.

The shared thesis is uncomfortable for anyone seeking rules: **chapter 6's principles are not laws, they are heuristics of discernment**, and chapter 7 does not apply them mechanically — it uses them as a signal. The book is most useful where it names the symptom (a painful test to write, a name ending in `Impl`, an obese constructor) and the move that answers it.

## How to read this document

- **Source**: *Growing Object-Oriented Software, Guided by Tests*, printed pages 47-74 (chapters 6, 7, and 8). All `(p. N)` references point to the **printed page**, never the PDF. Correspondence: printed page = PDF page − 25.
- The three chapters carry epigraphs announcing their angle: Saarinen on the larger context (p. 47), Jefferson on style versus principles (p. 57), Sussman on "science with the parts you have" (p. 69).
- **All six figures are lost in extraction**: captions remain (Figures 6.1, 6.2, 7.1, 7.2, 8.1, 8.2), diagrams do not. They are flagged `[content missing]` throughout the text. The reasoning they illustrate remains readable in the prose.
- **The listings are degraded.** The "train wreck" (p. 51) is reconstructible but unreadable as is; the jMock fragment (p. 65) has an unclosed parenthesis; the chapter 3 test fragment (p. 58) is quoted by the book itself as a reminder, not as a new example. No listing is copied here.
- **Pagination**: p. 68 is blank (PDF 93), p. 72 is blank (PDF 97), p. 73 is the opening of Part III (PDF 98), p. 74 is blank (PDF 99). Chapter 8 therefore really ends on p. 71.

**Page landmarks**:

| Pages | Content |
|---|---|
| 47-48 | Opening; maintainability versus ease of writing; separation of concerns; abstraction; ports & adapters |
| 49-50 | Figure 6.1; encapsulation versus information hiding; aliasing; coding practices |
| 50-51 | Internals versus peers; the train wreck |
| 51 | Levels of language; start of "No And's, Or's, or But's" |
| 52-53 | Peer stereotypes: dependency, notification, adjustment; "New or new not" |
| 53-54 | Composite simpler than the sum of its parts |
| 54-55 | Context independence; one domain vocabulary |
| 55-56 | Hiding the right information; "An Opinionated View" |
| 57 | Opening of chapter 7; three contributions of test-first |
| 58 | Communication rather than classification; interface versus protocol |
| 59-60 | Value types; breaking out, budding off, bundling up |
| 60-61 | Where objects come from; breaking out in detail |
| 61-62 | Budding off: pulling an interface from the client |
| 62 | Bundling up: wrapping a cluster |
| 63-64 | Narrow interfaces; `Impl`; refactoring interfaces |
| 64-66 | Composing to describe behavior; the two layers |
| 67 | "And What about Classes?" |
| 69-70 | Opening of chapter 8; do not mock what you cannot change |
| 70-71 | Adapter layer; exceptions where mocking a third party helps |
| 71 | Mocking application objects in integration tests |

## Chapter 6 — Object-Oriented Style (p. 47-56)

### The initial value choice (p. 47)

The chapter's first sentence is a trade-off, not a definition: "We value code that is easy to maintain over code that is easy to write." (p. 47). Everything else follows. The practical consequence is stated plainly: implementing a feature in the most direct way can damage maintainability, either by making the code hard to understand or by introducing hidden dependencies between components. The book adds an argument from experience, not theory: "we've seen too many teams that can no longer deliver because their system is too brittle" (p. 47).

This framing explains the chapter's tone. The authors own an "opinionated" part (p. 47) and place it explicitly in chapter 6, not chapter 7: the next chapter will only tool those opinions.

### Designing for Maintainability (p. 47-48)

The system grows "one feature slice at a time." As it grows, the only way to keep understanding it is to structure: objects into packages, packages into programs, programs into systems. Two main heuristics guide this splitting — and note that they are not of the same nature.

**Separation of concerns (p. 48).** The criterion is not thematic, it is causal: "we gather together code that will change for the same reason" (p. 48). The example is chosen to be incontestable: code that decodes an Internet protocol and business code that interprets messages will not change for the same reasons, so they go into different packages. The justification is economic — change as little code as possible, avoid searching the whole system — and assumes some ignorance: "we cannot predict when we will have to change any particular part".

**Higher levels of abstraction (p. 48).** Striking formulation: "The only way for humans to deal with complexity is to avoid it, by working at higher levels of abstraction." The analogy is culinary: you order dishes from the menu, you do not detail the recipes. Program by combining useful components rather than by manipulating variables and control flow.

Applied together, these two forces push toward Cockburn's "ports and adapters" architecture: the business domain is isolated from its technical dependencies (database, user interface). You write interfaces describing relationships with the outside **in the application's terminology** (the ports), then bridges between the application core and each technical domain (the adapters). The book explicitly links this setup to Evans's "anticorruption layer" (p. 48). The bridges implement the application model's interfaces and map between application objects and technical objects — for example mapping an order-book object to SQL statements, by querying its values or via an object-relational tool such as Hibernate.

Figure 6.1 ("An application's core domain model is mapped onto technical infrastructure", p. 49) illustrates this mapping. `[content missing]`

This section sets the architectural target, but leaves the operational question open: **where exactly do the interfaces go?** That is the subject of the second-level heuristics that follow.

### Encapsulation and information hiding (p. 49-50)

The book insists on a distinction common usage confuses: the two terms designate "separate and largely orthogonal" qualities.

- **Encapsulation**: an object's behavior can only be affected through its API. It controls the extent of the impact of a change and guarantees that there are no unexpected dependencies between unrelated components.
- **Information hiding**: the object hides *how* it implements its functionality behind the abstraction of its API. It lets you work at a higher level while ignoring low-level details unrelated to the task.

The difference is therefore in what is protected: encapsulation protects **the effect** (who can change me), hiding protects **the detail** (what I hide). An object can have one without the other — which is precisely what the end of the chapter exploits (p. 55-56).

The diagnostic sign is given unambiguously: "We're most aware of encapsulation when we haven't got it." (p. 49). On poorly encapsulated code, you spend your time tracing the possible effects of a change: where objects are created, what data they share, where their contents are referenced.

Important and often neglected point: **visibility modifiers are not enough** (p. 50). An object can break encapsulation by sharing references to mutable objects — **aliasing**. The book concedes that aliasing is indispensable (without it, no object would communicate), but distinguishes accidental aliasing, which couples unrelated parts and makes behavior "mysterious" and rigid. The practices stated: define immutable value types, avoid global variables and singletons, copy collections and mutable values when passing between objects.

### Internals vs. Peers (p. 50-51)

Deciding what is inside and outside is an act of design, not modeling. An object communicates by sending and receiving messages; **the objects with which it communicates directly are its peers**. Figure 6.2 ("Objects communicate by sending and receiving messages", p. 50) materializes this graph. `[content missing]`

The judgment criterion is explicitly utilitarian: the decision affects the object's ease of use, hence the internal quality of the system. Exposing too many internals has a named consequence: **clients end up doing part of the object's work**. Behavior gets distributed across too many objects, they become coupled, and any modification cascades. It is the "train wreck" already seen on p. 17, whose excerpt is reproduced on p. 51: a chain of getters starting from `master` to reach a `SaveItem` and disable it, with a cast at the head. The sentence to remember: "Every getter in this example exposes a structural detail." (p. 51). Every getter is a leak of structure; changing how customizations are enabled would force modifying the whole intermediate chain.

### Different Levels of Language (p. 51)

A brief but structuring section. The authors accept writing very small methods intended to make the code readable, named so that **the calling code** reads naturally, without conforming to external conventions, since these methods exist only to serve other lines. The example cited comes from a test: `allowing(sniperListener).sniperStateChanged(with(aSniperThatIs(BIDDING)))`. `aSniperThatIs()` constructs a value passed to `with()`; its name describes its intention in this context. The book speaks of "a very small embedded language".

Then the chapter's most useful observation, because it removes an apparent contradiction: **style changes with scale**. Between objects, "message passing" style; inside an object, a rather functional style — behavior built from methods and values without side effects. Local immutability is presented as a safety choice: "a little immutability within the implementation of a class leads to much safer code" (p. 51).

This double scale will return in chapter 7 with the two layers (implementation / declarative): the book explicitly admits several regimes of style depending on the level at which you write.

### No And's, Or's, or But's (p. 51-52)

The heuristic is a formulation test: you must be able to describe what an object does **without a conjunction**. If you add clauses to the description, the object should probably be split into collaborating objects, "usually one for each clause". The principle invoked is Martin's single responsibility.

Two remarks of fidelity. First, the title announces three conjunctions but the body cites only two — "and", "or" (p. 52); the "but" of the title is not explicitly taken up. Second, the test bears on **the description**, not the code: it is a language test, which makes it practicable in review without instruments.

The principle also applies when **grouping**: if you package the behavior of several objects into a single construct, you must still be able to describe its responsibility clearly. The book refers here to composite and context independence — the two sections that follow.

### Object Peer Stereotypes (p. 52-53)

Question asked: since objects have a single responsibility and communicate by messages, **what do they say to each other?** The answer is a loose typology of three relationships.

**Dependencies.** Services required to fulfill one's responsibilities; the object cannot function without them. Two strong requirements: it must not be possible to create the object without them, and there must be no safe default value. Example: a graphics package needs a screen or canvas; it makes no sense without one.

**Notifications.** Peers to keep informed of the object's activity, notified on each state change or significant action. "Fire and forget": the object does not know and does not care who is listening. Their interest is decoupling — a button promises to notify its listeners without knowing what they will do, and listeners wait to be called without knowing anything about the UI's event dispatch.

**Adjustments.** Peers that adapt the object's behavior to the broader needs of the system: policy objects that decide in its place (the STRATEGY pattern), and constituent parts if the object is a COMPOSITE. Example: a Swing `JTable` asks a `TableCellRenderer` to draw a cell value; changing the renderer changes the presentation (RGB rather than HSB).

Three precautions, all explicitly stated, prevent reading this table as a classification:

1. They are "only heuristics to help us think about the design, not hard rules" — do not get obsessed with the right category (p. 53).
2. **Context decides.** An audit log can be a dependency where auditing is a legal obligation (no object should exist without a trace), and a notification where auditing is a user choice (objects work perfectly well without it) (p. 53). The same collaborator type changes stereotype depending on the application.
3. The operational difference is **directionality**: "notifications are one-way" (p. 53). A notification listener can neither return a value, nor call back the caller, nor throw an exception, since other listeners follow in the chain. A dependency or an adjustment, a direct relationship, can do all three.

This is the section's most exploitable point: the stereotype is not a decorative label, it constrains a signature. If a listener must return a value, it is not a notification.

### "New or new not. There is no try." (p. 53)

Formula attributed to Yoda in a note. Rule: **always create a valid object**. For dependencies, this means passing them to the constructor — they are required, it is pointless to create an instance before they are available, and the constructor inscribes the constraint in the object's definition.

The justification is a precise maintenance scenario: partially creating an object then completing it with setters is fragile, because the programmer must remember to initialize everything. When the object gains a dependency, **existing client code still compiles** even though it no longer constructs a valid instance — at best `NullPointerException`, at worst a misleading failure (p. 53). It is the chapter's most concrete argument against property injection.

For the other two stereotypes, the constraint relaxes: notifications and adjustments can be passed to the constructor for convenience, or initialized to safe defaults then replaced — an adjustment to a current value, a notification to a null object or an empty collection. The book emphasizes the asymmetry: **there is no safe default for a dependency** (p. 53). Methods are then added to change these defaults and to add or remove listeners.

### Composite Simpler Than the Sum of Its Parts (p. 53-54)

Every object, except language primitives, is composed of other objects. The rule: the new type must exhibit behavior **simpler** than the set of its parts taken together. Its API must hide the existence of components and their interactions, and expose a simpler abstraction to its peers. The mechanical analogy is precise: a clock has two or three hands on the outside, one knob on the inside, and packages dozens of moving parts.

The software case is an amount editor with two subcomponents, amount and currency. Three versions of the API are compared:

1. Two getters then two setters on internal fields: the client explicitly drives the structure, and the API is as complicated as that of the components combined.
2. Field setters (`setAmountField`, `setCurrencyField`): the "Tell, Don't Ask" convention is followed to the letter, **and yet the internal structure remains exposed** — the client must still handle two values.
3. `moneyEditor.setValue(money)`: everything concerning amount display and editing is hidden, and the client code reduces to one line.

The book draws a boxed rule of thumb: "The API of a composite object should not be more complicated than that of any of its components." (p. 54). Step 2 is the most instructive: it shows that obeying Tell, Don't Ask is not enough — the book says so explicitly, the convention "is not a strong enough rule by itself" (p. 54). What matters is the **number of concepts** the client must manipulate, not the grammatical form of the call.

Composites can themselves serve as components in larger composites: the rule then helps raise the level of abstraction as the code grows.

### Context Independence (p. 54-55)

Complementary and symmetrical rule: where "composite simpler" says whether the object hides enough, context independence says whether it hides **too much, or the wrong thing** (p. 54). A context-independent object has no hard-coded knowledge of the system in which it runs; it can therefore be carried into new situations.

Mechanical consequence: everything the object must know about its environment must be **passed in**, either "permanently" (at construction) or "transiently" (to the method that needs it). The book calls this approach "paternalistic": each object receives just enough information to do its work, wrapped in an abstraction matching its vocabulary. The chain of objects eventually meets a **process boundary**, the only place where the system finds external details: host names, ports, UI events.

Effect on structure: relationships become explicit and are defined **separately from the objects**. Double benefit — objects are simplified (they do not manage their relationships), and relationship management is simplified (objects of the same scale are often created and composed in the same places, typically in mapping-layer factories).

**One Domain Vocabulary (p. 55).** Corollary: a class using terms from several domains probably violates context independence, unless it is part of a bridge layer. It is the chapter's simplest detection criterion, and it is verifiable by simply reading the names.

The section's conclusion is a maintenance program: context independence leads to coherent objects reusable in other contexts, and to systems modified "by reconfiguring the way their objects are composed" (p. 55).

### Hiding the Right Information (p. 55-56)

A synthesis section, and the finest. Encapsulation is almost always good, but information can be hidden in the wrong place, making code hard to understand, integrate, or compose. The proposed defense is **linguistic**: distinguish the two concepts in design discussion. Two apparently reasonable statements are reformulated:

- "Encapsulate the data structure for the cache in the `CachingAuctionLoader` class" becomes "Hide the data structure used for the cache in the `CachingAuctionLoader` class" — the reframing holds.
- "Encapsulate the name of the application's log file in the `PricingPolicy` class" becomes "Hide the name of the application's log file in the `PricingPolicy` class" — and the reframing reveals the absurdity.

The reasoning: context independence says we have "no business" hiding log-file details in `PricingPolicy` — they are concepts of different levels in the "Russian doll" structure of nested domains (p. 56). If the file name is needed, it must be packaged and passed from a level that understands external configuration.

The methodological lesson is worth isolating: **renaming the verb reveals the error**. "Encapsulate" always sounds virtuous; "hide" forces asking *hide what, from whom, at what level*. It is a vocabulary test, not a code test.

### An Opinionated View (p. 56)

Brief closing: the book has described what it holds to be good object-oriented design because it underpins its development approach and makes it possible to write code that grows and adapts. Chapter 7 will show how TDD serves these principles.

## Chapter 7 — Achieving Object-Oriented Design (p. 57-67)

### How Writing a Test First Helps the Design (p. 57)

Recall the framework: chapter 6's principles serve to find the right boundaries so that an object "plays well with its neighbors" — the caller wants to know what the object does and what it depends on, not how it works. A system built on such components remains reconfigurable.

Three aspects of TDD produce this effect, and they must be distinguished because they do not act at the same moment:

1. **Describe before considering the how.** Writing the test forces you to formulate intent before implementation, which maintains the right level of abstraction. Sanity test: "If the intention of the unit test is unclear then we're probably mixing up concepts and not ready to start coding" (p. 57). The forced test also helps hiding, since you must decide what must be visible from outside.
2. **Test size as a measure of component size.** To remain understandable, a unit test must stay short. Tests of dozens of lines that bury their object under setup signal a component that is too large: "Such tests tell us that the component they're testing is too large" (p. 57). Splitting reveals the implicit structure and allows simpler tests for the extracted objects.
3. **Setup forces declaration of dependencies.** Constructing the object for the test forces you to know its dependencies, which pushes toward context independence: "a unit test is just another context" (p. 57). An object with implicit or too many dependencies is painful to prepare — and this painfulness is treated as a defect to fix, not a cost to absorb.

This third point is the chapter's conceptual bridge: **testing difficulty is a measure of coupling**, not a fatality of tooling.

### Communication over Classification (p. 58)

The running system is a network of communicating objects; design effort therefore bears on collaboration, not hierarchy. The book does not despise class structure — it judges it less important: "we think the communication patterns between objects are more important" (p. 58).

Java interfaces describe available messages, but **not protocols**: neither relationships between interfaces, nor constraints between methods of the same interface. The language therefore leaves a significant part of the design implicit. This is the gap the mock fills.

**Interface and protocol (p. 58).** Steve Freeman reports a distinction heard at a conference: "an interface describes whether two components will fit together, while a protocol describes whether they will work together." The image is mechanical and right: connector shape says nothing about the usage sequence.

TDD with mocks makes these protocols visible, both as a discovery tool during development and as a description in review. The example cited is a chapter 3 test: given a close message, the translator must call `listener.auctionClosed()` exactly once — and nothing else. The interface has other methods; the test says the protocol requires that call alone. **The test is more precise than the type**, and that is precisely what the type cannot express.

The section closes the loop with hiding: peers are mocked — dependencies, notifications, adjustments — but not internals. An awkward or obscure test is a clue: too much implementation exposed, responsibilities poorly distributed between the object and its neighbors (p. 58). The distribution criterion remains chapter 6's.

### Value Types (p. 59-60)

Recall the distinction from p. 13: values are immutable, simpler, without meaningful identity; objects have state, hence identity and relationships.

Thesis: the more code you write, the more convinced you are that you must **define types to represent the domain's value concepts, even if they do almost nothing**. Three benefits:

1. A coherent, self-explanatory domain model.
2. Search: a type `Item` rather than a `String` lets you find all code concerned by a change without walking back up the calls. A navigation argument, not elegance.
3. Safety of meaning: the example is the Mars Climate Orbiter, destroyed in 1999 because, among other things, navigation confused metric and imperial units — feet and meters are both numbers, but they are not the same thing (p. 59).

Fourth benefit, the most design-oriented: as soon as a type exists for a concept, it becomes a **natural place to hang behavior**, avoiding scattering related behavior across the code.

Three introduction techniques, named with deliberate alliteration:

- **Breaking out (p. 59).** When an object's code becomes complex, it is often a sign it implements several concerns: extract coherent units of behavior into auxiliary types. Announced example: splitting a message translator into a string parser and an interpreter of the result (p. 135).
- **Budding off (p. 59).** To mark a new domain concept, introduce a *placeholder* type wrapping a single field, or none. The type fills in as the code grows; each added type raises the level of abstraction.
- **Bundling up (p. 59-60).** When a group of values is always used together, it is a suggestion that a construct is missing. First step: a type with fixed public fields — **giving the group a name is enough to reveal the missing concept**. Then behavior migrates in, which can end up hiding the fields behind a clean interface and satisfying the composite rule.

An asymmetry is explicitly noted and worth retaining: "the discovery of value types is usually motivated by trying to follow our design principles, rather than by responding to code stresses when writing tests" (p. 60). Value types come from design; objects, from test pressure. The two engines are not interchangeable.

### Where Do Objects Come From? (p. 60)

The categories of object discovery are the same — the book says it has "shoehorned" them into the same names — but the guidance comes this time from the unit test, and it weighs more. The next three sections therefore take up breaking out, budding off, and bundling up again, this time for objects.

#### Breaking Out: from a big object to a group of collaborators (p. 60-61)

Starting situation: you begin a new area of code by **temporarily suspending design judgment**, to gain experience and test your understanding of the external APIs against which you are developing. Then the code becomes too complex, and you extract coherent units into independently testable collaborating objects. Useful side effect: extracting an object forces you to look at its dependencies.

Two reservations about deferring cleanup, both stated as risks:

1. **How long to wait.** Under pressure, it is tempting to leave the code unstructured ("after all, it works and it's just one class…"). The book has seen too much code whose intent was unclear, and whose cleanup cost arrived at the worst moment.
2. **Code as a spike.** Sometimes it is better to treat this code as an exploration: once you know what to do, throw it away and reimplement it cleanly. "Code isn't sacred just because it exists, and the second time won't take as long" (p. 60).

Sidebar "The Tests Say…": split an object if it becomes too large to test easily, or if its test failures become hard to interpret; then test the new parts separately (p. 60). Note the criterion: **interpreting failures**, not just size.

Announced example (p. 61): extracting `AuctionMessageTranslator` avoids including the interaction with `MainWindow`, which would give it too many responsibilities. Examining the new type's behavior reveals a missing dependency, `AuctionEventListener`, defined while writing the tests; `Main` then provides an implementation. The result satisfies chapter 6's two heuristics: separation of concerns (message translation separate from display) and abstraction of a domain concept.

#### Budding Off: define a service and the object that provides it (p. 61-62)

When the code is more stable, types are discovered by "pulling" them into existence. Adding behavior to an object, you notice — principles in hand — that the functionality has no place in it.

Response: create an interface that defines the service **from the client object's point of view**. You write the tests for the new behavior as if the service already existed, with mocks to describe the relationship between the target object and its new collaborator. This is how `AuctionEventListener` was introduced.

The cycle is described step by step: implement an object → discover it needs a service provided by another → name the service and mock it in the client's tests to clarify the relationship → write an object that provides that service and discover, in doing so, what *it* needs → follow this chain (or directed graph) of collaborations until reaching existing objects, your own or those of a third-party API. It is the implementation of "Develop from the Inputs to the Outputs" (p. 43).

The name given to the approach is the most important part: **"on-demand" design** — interfaces and their implementations are pulled from the client's needs, rather than pushing the features you imagine a class should offer (p. 61).

Sidebar "The Tests Say…": when writing a test, ask "If this worked, who would know?" If the right answer is not in the target object, it is probably time to introduce a collaborator (p. 61). A remarkably operational question: it moves the decision from *who owns the behavior* to *who would observe its effect*.

Announced example (p. 62): `Auction` is introduced in chapter 13, because "making a bid" would be an additional responsibility for `AuctionSniper`. You create a bidding service — an interface with no implementation — then a test showing the relationship between `AuctionSniper` and `Auction`, then a concrete implementation, first an anonymous class in `Main`, then `XMPPAuction`. The order of steps is significant: **type first, disposable implementation next, real implementation last**.

#### Bundling Up: hide related objects in a container (p. 62)

Direct application of the composite rule (p. 53). When a group of related objects works together, it is packaged into a containing object that hides the complexity behind an abstraction allowing programming at a higher level.

Three beneficial side effects are named: you must **give it a name**, which helps understand the domain; you **delimit dependencies**, since you see the concept's boundaries; you gain **test precision**, because you can test the composite directly and use a mock implementation to simplify tests of the code it was extracted from — the role interface having of course been added.

Sidebar "The Tests Say…": when an object's test setup becomes too complicated — too many moving parts to reach the relevant state — consider packaging some collaborators (p. 62).

Announced example (p. 62): `XMPPAuctionHouse` packages everything touching messaging infrastructure, `SniperLauncher` builds and attaches a Sniper. Once the extraction is done, references to Swing behavior in `SniperLauncher` **stand out as inappropriate**, leading to `SniperCollector` to decouple the domains. It is a case where splitting reveals a domain vocabulary error — exactly the criterion on p. 55.

### Identify Relationships with Interfaces (p. 63)

Deliberate position: the authors use Java interfaces "more liberally than some other developers," reflecting the emphasis on relationships defined by communication protocols. Interfaces serve to **name the roles** objects can play and describe the messages they accept.

Clear preference for interfaces **as narrow as possible, even at the price of having more of them**. Three reasons:

1. The role is more obvious to the calling object: fewer methods, less ambiguity about what is relevant to a given call and what was there only for convenience.
2. Adapters and decorators are easier to write: less to implement.
3. Composing objects is made easier.

The link with budding off is explicit: pulling an interface from its client avoids disclosing information about its implementers, which minimizes implicit coupling and keeps the code malleable (p. 63). In other words, **the interface is designed on the caller's side, not the implementer's** — the same reversal as "on-demand design".

**Impl Classes Are Meaningless (p. 63).** A class named by adding `Impl` to the single interface it implements is judged barely better than the prefix `I` on the interface. "A name like `BookingImpl` is duplication": it says exactly the same thing as `implements Booking`, which is a code smell. The book treats this duplication as it would any other: to be refactored.

The proposed remedy is to name **what is specific** in the implementation: bounded collection, HTTP communication, database persistence. A bridge class is even easier to name, since it belongs to one domain and implements interfaces from another.

The failure case is the most instructive: if there really is no good implementation name, perhaps **the interface is poorly named or poorly designed** — too many responsibilities, or named after its implementation rather than its role at the client, or else it is a value and not an object. The book refers to the symptom "Don't Mock Values" (p. 237). The implementation name thus becomes a test of the interface's quality.

**Refactor Interfaces Too (p. 63-64).** Once interfaces are in place, they must be treated as code: spot similarities and differences. Three situations:

- **Similar interfaces that are a single concept**: merge them. The benefit is "plug-compatibility" — more interchangeable components, hence work at a higher level of abstraction — with a secondary benefit for the developer: fewer concepts to understand.
- **Similar interfaces that are different concepts**: make them explicitly distinct, so that **the compiler** guarantees you do not combine just anything. The moment is also opportune to reconsider names: at least one of the two probably deserves a better name.
- **When implementing**: if the implementation class's structure is confused, if it has too many responsibilities, perhaps the interface is also poorly focused and should be split.

The second situation deserves emphasis: the book makes the **type system a composition guardrail**, not merely a document. Making two interfaces distinct is an act of defensive design.

### Compose Objects to Describe System Behavior (p. 64-65)

Unit TDD decomposes the system into value types and loosely coupled computation objects; tests give an understanding of each object and its possible combinations. Low-level objects are then used as building blocks for more capable objects — the network of objects from chapter 2.

The example is jMock, chosen because it is also the tool: a `Mockery` (test context) holds expectations; at execution, it passes calls made to mocked objects to its `Expectations`, each trying to match the call. If an expectation matches, that part of the test succeeds; if none matches, each expectation reports its disagreement and the test fails. Figure 7.1 ("jMock Expectations are assembled from many objects", p. 64) shows the assembly. `[content missing]`

The claimed advantage: an application structure **flexible and built with little code**, particularly suited when "the code has to support many related scenarios" (p. 64). For each scenario, a different assembly of components is provided, in practice a subsystem to plug into the rest. These designs extend easily: write a compatible component and add it — the book announces several new Hamcrest matchers in Part III.

The code fragment shows the direct assembly of an `InvocationExpectation` with its parameter matcher, its cardinality, its method matcher, and its object matcher. The listing is degraded (unclosed parenthesis after `IsInstanceOf(String.class))`) and is not copied here.

**Building Up to Higher-Level Programming (p. 65-66).** The book anticipates the critique: this fragment does not explain well what the expectation tests. Object assemblies and setters drown the information that matters — objects and their relationships — in "a morass of keywords, setters, punctuation". Connecting objects does not express intent. The book dismisses along the way the alternative of an XML configuration file, which solves nothing (note 2, p. 65).

The answer is a **two-layer** architecture:

- **Implementation layer**: the object graph; its behavior is the combined result of its objects' responses to events. It is the *how*.
- **Declarative layer**: builds the implementation-layer objects using small "sugar" methods and a syntax describing the purpose of each fragment. It is the *what*. In practice, a small domain-specific language embedded in Java — a finding from the jMock experience (note 3, p. 65).

Crucial point, consistent with "Different Levels of Language" (p. 51): **the two layers have different styles, deliberately**. The implementation layer follows chapter 6's object rules; the declarative layer is freer — "train wreck" chaining or static methods are accepted if they carry the meaning (p. 65). The train wreck is therefore not condemned in itself: it is condemned as an implementation style, not as a description style.

The rewritten jMock example (`oneOf(example).doSomething(with(any(String.class)))`) is presented as an `Expectations` acting as a BUILDER: it defines sugar methods that build the assembly of expectations and matchers and load it into the `Mockery`. Figure 7.2 ("A syntax-layer constructs the interpreter", p. 66) sketches this syntactic layer constructing the interpreter. `[content missing]`

**How this layer appears (p. 66).** Most often it **emerges** from continuous, "ruthless" refactoring: you first write code that directly composes objects, extract duplication, add helper methods to push syntactic noise out of the main body and add explanation. You watch obscure areas and move structure around until it is clear. Sometimes you start from the desired declarative layer and work down to fill in the implementation — as for the first end-to-end test in chapter 10.

The purpose is stated as an economy goal: "Our purpose, in the end, is to achieve more with less code" — moving from programming in terms of control flow and data manipulation to composing programs from smaller programs, the object being the smallest unit of behavior. The book explicitly links this to Unix pipes and Lisp language layers, and regrets not seeing it more often in the field (p. 66).

### And What about Classes? (p. 67)

The book acknowledges the anomaly: in a book about objects, it has said little about classes and inheritance. The explanation is consistent with everything before: the application domain has been pushed "into the interstices between objects," that is, into communication protocols.

Three claims to retain:

1. Interfaces are foregrounded because **they are what other objects see**.
2. "an object's type is defined by the roles it plays" (p. 67) — the type is not the class.
3. Classes are an "implementation detail," a way of implementing types, not the types themselves.

On inheritance: class hierarchies are discovered by factoring common behavior, but the book prefers to **refactor toward delegation** when possible, for flexibility and readability. Important nuance: **value types** are less likely to use delegation, since they have no peers (p. 67). The rule is therefore not "always delegate"; it is indexed on the existence of peers.

A note concedes that design forces differ in languages that handle multiple inheritance well, such as Eiffel (note 5, p. 67).

## Chapter 8 — Building on Third-Party Code (p. 69-71)

### The problem (p. 69)

The process of chapter 7 — discovering what objects need, writing interfaces and objects to answer them — works for new functionality. It eventually meets a need better served by third-party code: standard API, free library, vendor product.

The critical point is stated in one line: **we do not control that code, so we cannot guide its design through our process**. The work shifts: it is no longer the third party's design, it is the **integration** between our design and the external code. We have an abstraction to implement, discovered while developing the rest of the feature; the third-party API "pushes back"; we must find the best balance between elegance and practical use of others' ideas, check that we use the API correctly, and adjust the abstraction if assumptions turn out false (p. 69).

This paragraph is a rare methodological concession in the book: design stops being autonomous and becomes a negotiation.

### Only Mock Types That You Own (p. 69-70)

Section title doubled by a sharper subtitle: **Don't Mock Types You Can't Change**. The argument is a stack of practical reasons:

- We do not have a deep understanding of the third party. Even with sources, we rarely have time to read them enough to explore all their quirks.
- Documentation is often incomplete or wrong.
- The software may have bugs we will have to work around.

Logical consequence: we know how we *want* our abstraction to behave, but we do not know whether it really does before testing it **in combination** with the third-party code (p. 69).

Second, more structural argument: we prefer not to modify third-party code, even with sources, because applying private patches to each version is too costly. And **if we cannot change an API, we cannot respond to the design feedback of unit tests** that touch it. Alarm bells about the weight of an external API must be borne as they are (p. 69-70).

Three concrete risks of mocking a third-party type:

1. **Test complexity.** Mocking an external library often requires putting the code in a precise state, which produces convoluted tests. The mess says the design is not good, but we cannot fix it: we carry the complexity into the code **and** into the test (p. 70).
2. **Fidelity of the double.** We must be sure the simulated behavior matches what the library will really do. That depends on the library's quality — is it specified and implemented well enough for unit tests to be valid?
3. **Durability.** Even if right once, the tests must stay valid across version upgrades (p. 70).

### Write an Adapter Layer (p. 70-71)

The solution follows from the process already described: service interfaces were designed by TDD **in the domain vocabulary**, not in the library's. We therefore write a layer of **ADAPTER** objects implementing those interfaces by means of the third-party API. Figure 8.1 ("Mockable adapters to third-party objects", p. 70) shows the mockable adapters in front of third-party objects. `[content missing]`

Two economy rules:

- **Keep the layer as thin as possible**, to minimize the amount of potentially fragile and hard-to-test code.
- **Test adapters with targeted integration tests**, to confirm understanding of how the API works. These tests are few relative to unit tests, so they must not hinder the build even if they are slower than in-memory tests (p. 70).

The cumulative benefit is twofold: a set of interfaces defining the relationship between the application and the rest of the world **in the application's terms**, and pressure against low-level technical concepts leaking into the domain model. The book refers to chapter 25 for the persistence case.

**Accepted exceptions (p. 71).** Mocking a third party can help in two precise cases:

- simulate behavior difficult to trigger with the real library, for example an exception being thrown;
- verify a **sequence** of calls, for example that a transaction is rolled back on failure.

The book adds a quantitative limit: "There should not be many tests like this in a test suite." A bounded exception, not an open door.

**Third-party value types (p. 71).** The pattern does not apply to values, since we do not need to mock them. A design decision remains: how far to use the third party's value types? They may be so fundamental that we use them directly; often we want to apply the same isolation principles as for services and **translate** between application-domain values and external-domain values. The decision is therefore not settled by the book — only the criterion ("if fundamental") is given.

### Mock Application Objects in Integration Tests (p. 71)

A special case, and the chapter's subtlest. Adapters are normally passive, reacting to our code's calls. But some must **call back** application objects: event-based libraries generally expect a callback object to notify.

The setup is precise: application code provides the adapter with its own event callback, defined in application-domain terms; the adapter passes the external library an **adapter callback** that receives external events and translates them for the application callback (p. 71).

In this case — and only in this case — mocks are used in integration tests, and **only for callback interfaces defined in the application**, to check that the adapter translates events correctly between domains. Figure 8.2 ("Using mock objects in integration tests", p. 71) shows this setup. `[content missing]`

The rule "only mock types you own" is therefore not "never mock in integration tests": it is **"the mock bears on our side of the boundary, never the third-party side"**. That is the formulation that makes the two sections compatible.

A final remark, opening chapter 26: multithreading complicates these tests, because libraries may start background threads to deliver events. Synchronization is then an aspect **of the adapter layer's design**, not a testing detail (p. 71).

## What the book asserts without proving

- **The initial value choice is not argued.** "We value code that is easy to maintain over code that is easy to write" (p. 47) is posited as an axiom. No measurement, no quantified case, no discussion of the cost of deferred maintainability (accepted debt, prototyping, disposable code).
- **The heuristics are unverifiable as such.** "No And's" asks you to judge a *description*, not code. Two people can describe the same object with or without a conjunction depending on their writing skill: the heuristic measures the writer as much as the design.
- **Peer stereotypes are explicitly heuristics** — the book concedes it (p. 53) — and the audit example shows that the same collaborator changes category depending on the application. What remains solid is the directionality constraint, not the nomenclature.
- **"Composite simpler" has no simplicity metric.** The API must not be "more complicated" than that of the components: the book does not say whether that counts in methods, concepts, or parameters. The `moneyEditor` example suggests the number of concepts, without formalizing it.
- **Testability as a measure of coupling** is an inference, not a result. "A painful test = component too large or poorly split" (p. 57) ignores alternative causes: faulty tooling, lack of fixtures, an intrinsically combinatorial domain.
- **The spike and rewrite** rely on "the second time won't take as long" (p. 60), an unsupported assertion from experience, with no discussion of the risk of losing tacit knowledge.
- **The code economy of the declarative layer** is asserted ("achieve more with less code", p. 66) without counting: the layer adds classes, sugar methods, and a language to maintain. The book does not weigh that cost.
- **"Only types you own"** is a principle of prudence, not a theorem. No data on the drift rate of third-party mocks; the three risks (p. 70) are plausible and well described, but remain reasoning.
- **The value types / objects asymmetry** ("motivated by principles" versus "motivated by tests", p. 60) is an observation by the authors, with no explanatory mechanism.
- **The costs of context independence are not addressed.** More interfaces, more factories, more parameters to pass along: the book discusses neither verbosity, nor navigation cost, nor the risk of over-abstraction.
- **Nothing on performance, memory, or profiling.** The only passage on threads is a reference (p. 71). Nothing on teams, existing code size, migration of a legacy system — except allusions.
- **Domain vocabulary is assumed available.** "One Domain Vocabulary" (p. 55) requires knowing which word belongs to which domain; the book does not say how to acquire that discernment except through experience.

## What an agent can conclude, and what it cannot

### What an agent can check mechanically

| Signal in code or test | Diagnosis the book allows | Move | Page |
|---|---|---|---|
| Chain of getters to reach a distant object | Internal structure exposed; behavior distributed | Ask the root object for the action | 50-51 |
| Two setters for values that belong together | Composite API as complex as its parts | One setter for a complete value | 54 |
| Setter called after the constructor for a required dependency | Partially constructed object; no safe default possible | Pass the dependency to the constructor | 53 |
| Listener that returns a value or throws an exception | It is not a notification | Reclassify as dependency or adjustment | 53 |
| Class named `XxxImpl` | Duplication of `implements Xxx` | Name the implementation's specificity | 63 |
| Interface with many methods | Vague role; costly adapters and decorators | Split; pull the interface from the client | 63 |
| Two nearly identical interfaces | One concept or two, never "a bit" | Merge, or distinguish so the compiler enforces it | 63-64 |
| Class mixing two domain lexicons | Probable violation of context independence | Move into a bridge, or parameterize | 55 |
| Log file name, host, port hard-coded in a business class | Information hidden at the wrong level | Pass from the process boundary | 55-56 |
| Test of dozens of lines, unreadable setup | Component too large, or mixed responsibilities | Extract and test separately | 57, 60 |
| Mock of a third-party library type in a unit test | Missing boundary | Write an ADAPTER and test the adapter in integration | 69-70 |
| Mock in an integration test of a third-party type | The mock is on the wrong side of the boundary | Mock the application callback | 71 |

### What an agent can conclude with caution

- **That an extraction is probably justified** when a test becomes hard to interpret or set up (p. 57, 60, 62). It is a converging clue, not a proof.
- **That an object should be split** when its description requires a conjunction (p. 52). The agent can produce the description, not alone settle the business boundary.
- **That a collaborator is missing** by asking "if this worked, who would know?" (p. 61) — provided it knows the domain.
- **That a value type is underrepresented** when `String` or `double` carry distinct concepts (p. 59). The book allows the observation; it does not allow deciding which ones.
- **That an adapter layer is missing** when technical vocabulary appears in domain signatures (p. 70).

### What an agent cannot conclude

- **"This code violates SRP."** The heuristic bears on the description, not a measurable standard (p. 52). The agent can flag a loaded description, not pronounce a violation.
- **"You must always go through the constructor."** False for notifications and adjustments, which admit safe defaults — null object, empty collection, current value (p. 53).
- **"Tell, Don't Ask is enough."** The book explicitly refutes it: setters respect the convention and still expose structure (p. 54).
- **"You must never mock a third party."** Two exceptions are named: behavior hard to trigger, verification of a call sequence — in small numbers (p. 71).
- **"You must never mock in integration tests."** False: the application callback is mocked to verify event translation (p. 71).
- **"The train wreck is always a fault."** Chaining is allowed in the declarative layer, where it serves readability (p. 65). The condemnation targets the implementation layer.
- **"A narrow interface is better."** The book prefers narrow interfaces (p. 63) but does not quantify; a one-method interface can be an excessive shattering of the same concept.
- **"Inheritance is bad."** The book prefers delegation "when possible" (p. 67), and recalls that value types have no peers, hence no reason to delegate.
- **"Design must be decided before writing."** The book instead accepts suspending judgment when starting a new area, then cleaning up — with two explicit reservations about delay (p. 60).
- **"A test that mocks a lot is a good test."** The book judges an awkward test as a design signal, not a guarantee (p. 58).

### Three questions to ask in a review

1. **Who knows what?** For each datum hard-coded in the object (host name, path, policy), ask from which level it should be passed (p. 56).
2. **Who talks to whom, and in which direction?** If a "listener" returns a value, the stereotype is wrong and the signature betrays it (p. 53).
3. **What is not ours in this test?** If there is a mock of a third-party type, the boundary is in the wrong place — except an application callback (p. 69-71).
