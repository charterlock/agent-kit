# Feedback and TDD — chapters 1-3

Reading digest of Steve Freeman & Nat Pryce, *Growing Object-Oriented Software, Guided by Tests* (GOOS), chapters 1 to 3 and the opening of Part I.

**Pagination**: all `(p. n)` references point to the **printed** page of the book, obtained by `PDF page − 25`. The source file covers printed pages 1 to 30.

**Text state**: extraction is readable but truncated. The **figures are absent** (only captions remain: Figures 1.1 to 1.3, 2.1 to 2.6); their graphical content is therefore not verifiable and is not commented on here. The **code listings are degraded** (missing parentheses, ellipses `[…]`), and they are not copied: only the names that carry the reasoning are cited. References to Appendix A (jMock) and Appendix B (Hamcrest matchers) fall outside the scope of this file.

---

## Opening of Part I (p. 1)

The thesis is stated at the outset as a paradox: TDD is "a deceptively simple idea: Write the tests for your code before writing the code itself" (p. 1). The important word is *deceptively*: the apparent simplicity hides a shift in function.

> "Testing is no longer just about keeping defects from the users; instead, it's about helping the team to understand the features that the users need and to deliver those features reliably and predictably." (p. 1)

Testing ceases to be a filter at the end of the chain and becomes an instrument of understanding at the front of design. The book claims two effects: a radical change in the way of developing, and an improvement in "reliability" and "flexibility in response to new requirements" (p. 1). These two effects are **asserted**, not measured, in these pages (see the final section).

TDD is situated historically: a core practice of Extreme Programming, recommended by Crystal Clear, common in Scrum (p. 1). The authors also used it outside agile, including in research, "where the motivation is to explore ideas rather than deliver features" (p. 1): TDD is not tied to a project-management framework, but to an epistemic situation — one where you do not yet know what you are doing.

---

## Chapter 1 — What Is the Point of TDD?

The chapter opens with Sophocles: "One must learn by doing the thing; for though you think you know it, you have no certainty, until you try." (p. 3). The epigraph announces the thread: software is a learning device, and testing is the means of that learning.

### Software development as a learning process

> "Almost all software projects are attempting something that nobody has done before (or at least that nobody in the organization has done before)." (p. 3)

Uncertainty is not a preparation defect: it is structural. It concerns people, the domain, the technology, or most often a combination. The authors draw a counterintuitive consequence: "Interesting projects—those likely to provide the most benefit—usually have a lot of surprises" (p. 3). Surprise is correlated with value, not with incompetence.

Three sources of ignorance are named:

1. **Technologies** — developers must learn how components work during the project (p. 3).
2. **Combinatorial complexity** — a system aggregating many components "will be too complex for any individual to understand all of its possibilities" (p. 3).
3. **The client-side domain** — building a system forces users to look more closely at their organization than they ever have, and to codify processes previously based on convention and experience (p. 3).

Hence the methodological conclusion: "Everyone involved in a software project has to learn as it progresses" (p. 3), and there must be "a process that will help them cope with uncertainty as their experience grows—to anticipate unanticipated changes" (p. 3). The formula is deliberately oxymoronic: anticipate what has not been anticipated. You cannot predict change, only organize the capacity to welcome it.

### Feedback as the fundamental tool

The answer is organized empiricism:

> "We think that the best approach a team can take is to use empirical feedback to learn about the system and its use, and then apply that learning back to the system." (p. 4)

The mechanism is a repeated cycle: add features, get feedback on the **quantity** and **quality** of work already done, in "time boxes" where you analyze, design, implement, and deploy (p. 4).

The sharpest point of the chapter is the status of **deployment**:

> "Deploying completed work to some kind of environment at each cycle is critical." (p. 4)
> "Without deployment, the feedback is not complete." (p. 4)

In other words: a passing test is not yet complete feedback; the loop is only closed when the work meets the reality of an environment. The authors list what deployment makes possible: checking assumptions against reality, measuring real progress, detecting and correcting errors, adapting the plan (p. 4).

### Nested loops

> "In our work, we apply feedback cycles at every level of development, organizing projects as a system of nested loops ranging from seconds to months." (p. 4)

The loops cited: pair programming, unit tests, acceptance tests, daily meetings, iterations, releases (p. 4). Two properties are asserted:

- **Redundancy**: "if a discrepancy slips through an inner loop, there is a good chance an outer loop will catch it" (p. 4). The loops reinforce one another.
- **Specialization**: inner loops concern technical detail ("what a unit of code does, whether it integrates with the rest of the system"); outer loops concern the organization and the team ("whether the application serves its users' needs, whether the team is as effective as it could be") (p. 4).

Finally, a priority rule without nuance: "The sooner we can get feedback about any aspect of the project, the better" (p. 4). The chapter does not discuss the cost of this requirement — it is a maxim, not a trade-off.

### Incremental and iterative development

Two distinct notions, often confused:

- **Incremental**: build feature by feature, each feature being "an end-to-end 'slice' through all the relevant parts of the system"; the system remains "always integrated and ready for deployment" (p. 4).
- **Iterative**: "progressively refines the implementation of features in response to feedback until they are good enough" (p. 4).

Incremental attacks the feature axis, iterative the quality axis. TDD is presented as the way to hold both: the vertical slice guarantees integration, the test loop guarantees refinement.

### The two technical foundations

> "We've found that we need two technical foundations if we want to grow a system reliably and to cope with the unanticipated changes that always happen." (p. 5)

1. **Constant, automated testing**, to catch regressions and allow adding without breaking. For any system of interesting size, "frequent manual testing is just impractical," hence automation intended to reduce the costs of building, deploying, and modifying (p. 5).
2. **Code simplicity**, because "Developers spend far more time reading code than writing it, so that's what we should optimize for" (p. 5). In a note, the authors cite Begel and Simon: new graduates at Microsoft spend most of their first year reading code (p. 5, note 1).

Simplicity is not an initial state but upkeep: "Simplicity takes effort, so we constantly refactor our code as we work with it" — to improve the design, remove duplication, and make the code clearly express what it does (p. 5). And this is where the two foundations meet: "The test suites in the feedback loops protect us against our own mistakes as we improve (and therefore change) the code" (p. 5).

The chapter acknowledges a human obstacle without glossing over it: "few developers enjoy testing their code," and in many groups automated testing is seen as "not 'real' work compared to adding features, and boring as well" (p. 5). The answer is not moral but structural: change the timing and function of testing.

> "Instead of just using testing to verify our work after it's done, TDD turns testing into a design activity." (p. 5)

The authors report a formula from Kent Beck: "I was finally able to separate logical from physical design. I'd always been told to do that but no one ever explained how" (p. 5). And they add their own observation: "making code accessible for testing often drives it towards being cleaner and more modular" (p. 5). This is the heart of the test-as-design argument — but it is an "often," not a demonstrated necessity.

The section closes on a title borrowed from the *Communist Manifesto* — "… you have nothing to lose but your bugs" (p. 5) — and on a testimony: working on covered code lets you concentrate on the task, "confident that we're doing the right work and that it's actually quite hard to break the system—as long as we follow the practices" (p. 5). The conditional clause is essential: the guarantee is tied to discipline, not to tooling alone.

### TDD in a Nutshell

> "The cycle at the heart of TDD is: write a test; write some code to get it working; refactor the code to be as simple an implementation of the tested features as possible. Repeat." (p. 6)

Figure 1.1 ("The fundamental TDD cycle") is absent from the file: we do not know what it adds to the text. The cycle is justified by a dual gain, explicitly divided between design and implementation.

**Writing a test** (p. 6):
- clarifies the acceptance criteria for the next piece of work — "we have to ask ourselves how we can tell when we're done" (design);
- encourages loosely coupled components, testable in isolation then combinable (design);
- adds an executable description of what the code does (design);
- feeds a complete regression suite (implementation).

**Running a test** (p. 6):
- detects errors while the context is still fresh (implementation);
- indicates when enough has been done, discouraging "gold plating" and unnecessary features (design).

Feedback therefore addresses two distinct questions: "Does it work?" and "Is it well structured?" (p. 6). One device, two measures.

The rule that sums it all up:

> **The Golden Rule of Test-Driven Development**: "Never write new functionality without a failing test." (p. 6)

Note the wording: it is not "write a test before" but "never write new functionality without a failing test." The rule concerns the state of the test, not the order of gestures.

### Refactoring: think local, act local

> "Refactoring means changing the internal structure of an existing body of code without changing its behavior." (p. 7)

The goal is representational: make the code "a better representation of the features it implements, making it more maintainable" (p. 7). The method is a series of small, safe transformations — the example given is extracting a block into a helper method — with verification after each step, which tests make possible (p. 7).

Two distinctions are drawn:
- Refactoring is a "microtechnique" driven by the search for local improvements; "applied rigorously and consistently, its many small steps can lead to significant structural improvements" (p. 7).
- It is **not** redesign: redesign is a conscious decision to change a large-scale structure. But once the decision is made, refactoring makes it possible to get there "incrementally and safely" (p. 7).

### The big picture: outer loop, inner loop

The chapter warns against a reductive reading of TDD:

> "It is tempting to start the TDD process by writing unit tests for classes in the application." (p. 7)

It is better than nothing, and it catches classic programming errors — "fencepost errors, incorrect boolean expressions, and the like" (p. 7). But a project with only unit tests "is missing out on critical benefits of the TDD process" (p. 7). The empirical proof offered is a concrete case: projects with well unit-tested code "that turned out not to be called from anywhere, or that could not be integrated with the rest of the system and had to be rewritten" (p. 7).

Hence the discipline of the two loops:

1. **Outer loop**: start with an acceptance test that exercises the feature. As long as it fails, it demonstrates that the system does not implement the feature; when it passes, it is done. During the work, it acts as an arbitrator: "we only write code that's directly relevant" (p. 7).
2. **Inner loop**: under the acceptance test, run the unit test/implement/refactor cycle (p. 7).

Figure 1.2 ("Inner and outer feedback loops in TDD") is absent. Its commentary, however, is present:

> "The outer test loop is a measure of demonstrable progress, and the growing suite of tests protects us against regression failures when we change the system." (p. 8)

An operational asymmetry is specified: acceptance tests take time, "certainly more than one check-in episode," hence the separation between those in progress (excluded from the build) and those for finished features (included in the build and always passing) (p. 8). For the inner loop: "Failing unit tests should never be committed to the source repository" (p. 8). The rule is clear and states no exception.

### End-to-end testing

> "Wherever possible, an acceptance test should exercise the system end-to-end without directly calling its internal code." (p. 8)

The end-to-end test interacts only from the outside: user interface, messages simulating third-party systems, web services, report parsing (p. 8). The justification is ontological: "the whole behavior of the system includes its interaction with its external environment" (p. 8), and this is "often the riskiest and most difficult aspect." Acceptance tests that exercise only internal objects are to be avoided, unless there is a real need for speed and coverage is already ensured by a stable set of end-to-end tests (p. 8).

**The horror anecdote (p. 8-9).** A team practiced TDD from the start, wrote acceptance tests to capture requirements and show progress to the client, wrote unit tests, kept internals clean and easy to change. The client representatives approved all features on the basis of passing acceptance tests. But those tests were not end-to-end: they instantiated internal objects and called their methods directly. "The application actually did nothing at all. Its entry point contained only a single comment: `// TODO implement this`" (p. 9).

The authors' diagnosis is not technical but systemic: "Additional feedback loops, such as regular show-and-tell sessions, should have been in place and would have caught this problem" (p. 9). It is proof by failure of the nested-loops thesis: a green inner loop can coexist with a nonexistent product if no outer loop looks at the real system.

The definition then sharpens: the above is rather "edge-to-edge" testing. True end-to-end must exercise "both the system and the process by which it's built and deployed" (p. 9). The automated build described: check out the latest version, compile and unit-test, integrate and package, deploy realistically, then exercise the system through its external access points (p. 9). The authors accept the cost ("This sounds like a lot of effort (it is)") and justify it: these steps are repeated anyway, and they are "fiddly and error-prone" (p. 9).

> "A system is deployable when the acceptance tests all pass." (p. 9)

But deployable is not deployed: putting into production remains a step, often long in large regulated organizations (additional testing, handover to operations, cross-team coordination, non-technical costs: training, marketing, service commitments) (p. 9). Conclusion: "we have to understand our whole technical and organizational environment" (p. 9).

### Test levels

Three levels, phrased as three questions (p. 9):

| Level | Question |
|---|---|
| **Acceptance** | "Does the whole system work?" |
| **Integration** | "Does our code work against code we can't change?" |
| **Unit** | "Do our objects do the right thing, are they convenient to work with?" |

The vocabulary is explicitly contested: "functional tests," "customer tests," "system tests" circulate, and TDD practitioners' definitions do not coincide with those of professional testers (p. 10). The authors accept their choice: the term "acceptance tests" serves to agree with business experts on what is being built next, and to check that nothing has been broken (p. 10). Their preferred implementation is the end-to-end test, hence the interchangeable use of terms — with a caveat: "in some cases, acceptance tests might not be end-to-end" (p. 10).

**Integration tests** are defined restrictively: they check the team's code against external code it cannot modify — a public framework such as a persistence mapper, or another team's library. The distinctive criterion: "integration tests make sure that any abstractions we build over third-party code work as we expect" (p. 10). Their dual role: reveal problems configuring external packages, and give faster feedback than acceptance tests, which are "inevitably slower" (p. 10).

A scope remark: acceptance and integration techniques depend on technologies and organizational culture, so the book will not say more about them; unit-testing techniques, however, are specific to a programming style — here objects — and therefore common to systems that adopt it (p. 10).

### External quality and internal quality

Two symmetrical definitions: "External quality is how well the system meets the needs of its customers and users (is it functional, reliable, available, responsive, etc.), and internal quality is how well it meets the needs of its developers and administrators (is it easy to understand, easy to change, etc.)." (p. 10). External quality defends itself — it is part of the contract. Internal quality is harder to sell, and that is precisely the chapter's argument:

> "Internal quality is what lets us cope with continual and unanticipated change." (p. 10)
> "The point of maintaining internal quality is to allow us to modify the system's behavior safely and predictably, because it minimizes the risk that a change will force major rework." (p. 10)

Internal quality is therefore not aesthetics: it is insurance against rework. The link to test levels is then mapped (Figure 1.3, absent, p. 11):

- End-to-end tests inform **external quality** and the team's understanding of the domain — but "don't tell us how well we've written the code" (p. 11).
- Unit tests inform **code quality** and class non-regression — but "don't give us enough confidence that the system as a whole works" (p. 11).
- Integration tests are "somewhere in the middle" (p. 11).

The mechanism linking testability and design is made explicit:

> "for a class to be easy to unit-test, the class must have explicit dependencies that can easily be substituted and clear responsibilities that can easily be invoked and verified." (p. 11)

Which translates into software engineering terms: "loosely coupled and highly cohesive—in other words, well-designed" (p. 11). The reasoning is a free quality test: when a class is strongly coupled to distant parts, has implicit dependencies or too many responsibilities, the test becomes hard to write or understand — and that difficulty is information.

> "We use such difficulties as an opportunity to investigate why the test is hard to write and refactor the code to improve its structure. We call this 'listening to the tests'." (p. 11)

### Coupling and cohesion

Operational definitions, attributed to Larry Constantine via [Yourdon79] (p. 12): "Elements are coupled if a change in one forces a change in the other" (p. 12).

The example is a combined audio system: switching from analog to digital forces rebuilding the whole device. Assembled from separate elements, it would suffice to replace the receiver (p. 12).

> "An element's cohesion is a measure of whether its responsibilities form a meaningful unit." (p. 12)

Two symmetrical errors: the class that parses both dates and URLs is not cohesive (unrelated concepts); nor is the class that parses only URL punctuation, because it "doesn't represent a whole concept" — you would have to look elsewhere for parsers of protocol, host, resource (p. 12).

---

## Chapter 2 — TDD with Objects

Epigraph from Debussy: "Music is the space between the notes." (p. 13). The chapter applies it literally: what matters in an object system is the in-between, that is, communication.

### A web of objects

> "Object-oriented design focuses more on the communication between objects than on the objects themselves." (p. 13)

The reference is Alan Kay: "The big idea is 'messaging' […] The key in making great and growable systems is much more to design how its modules communicate rather than what their internal properties and behaviors should be" (p. 13). An object receives messages, reacts by sending others, and possibly returns a value or an exception; it has one method per type of message understood and generally encapsulates internal state (p. 13).

> "An object-oriented system is a web of collaborating objects." (p. 13)

The consequence is strong: "The behavior of the system is an emergent property of the composition of the objects" — it is the choice of objects and their wiring that determine behavior (p. 13). You therefore change behavior by changing the composition, not by writing procedural code; composition code is "a declarative definition of the how the web of objects will behave," which allows concentrating on the *what* (p. 13). Figure 2.1 is absent.

### Values and objects

The chapter's most operational distinction: "it's important to distinguish between values that model unchanging quantities or measurements, and objects that have an identity, might change state over time, and model computational processes" (p. 13-14).

The trap is syntactic: in common object languages, both concepts are implemented by the same language construct, the class (p. 14).

**Values** are immutable, without individual identity: two value instances are "effectively the same if they have the same state" (p. 14). Comparing their identity therefore makes no sense and produces subtle bugs — the example is `new Integer(999)`, hence the Java rule `equals` rather than `==` (p. 14).

**Objects** use mutable state to model their behavior over time. Two objects of the same type have separate identities even if their state is identical now, "because their states can diverge if they receive different messages in the future" (p. 14).

Hence the partition of the system into "two 'worlds': values, which are treated functionally, and objects, which implement the stateful behavior of the system" (p. 14). And an explicit terminological decision: in the book, "object" designates only instances with identity, state, and processing — not values; the authors note that no other accepted term exists, "entity" and "process" being overloaded (p. 14).

### Follow the Messages

> "We can benefit from this high-level, declarative approach only if our objects are designed to be easily pluggable." (p. 14)

This assumes "common communication patterns" and explicit dependencies. Definition:

> "A communication pattern is a set of rules that govern how a group of objects talk to each other: the roles they play, what messages they can send and when, and so on." (p. 14)

In Java, roles are identified by abstract interfaces rather than concrete classes — "although interfaces don't define everything we need to say" (p. 14). The limit is honestly admitted: the language cannot express the whole pattern.

The chapter's most speculative thesis: "In our view, the domain model is in these communication patterns, because they are what gives meaning to the universe of possible relationships between the objects" (p. 15).

It is a shift of the model: not the static classification of objects, but the dynamic structure of communication. The authors acknowledge that this is "a significant mental shift" relative to the static classification taught, and that the domain model "isn't even obviously visible because the communication patterns are not explicitly represented in the programming languages we get to work with" (p. 15). Hence the epistemic role of tests and mocks: "tests and mock objects help us see the communication between our objects more clearly" (p. 15).

**The video game example (p. 15-16).** The objects in the game: actors (player, enemies), scrolling scenery, obstacles, effects (explosions, smoke), scripts that spawn objects. This classification is good **from the player's point of view**: it supports their decisions. It is useless **from the implementer's point of view**: the engine must display what is visible, signal the passage of time to what is animated, detect collisions between physical objects, and delegate resolution decisions to "collision resolvers" (p. 15).

Roles therefore differ from classes: an `Obstacle` is `Visible` and `Physical`; a `Script` is `Collision Resolver` and `Animated` but not `Visible` (p. 15). "The objects in the game play different roles depending on what the engine needs from them at the time" (p. 16). Conclusion: "we're unlikely to come up with a tidy class hierarchy for the game objects that will also suit the needs of the engine" (p. 16).

And a general warning against inheritance as a Swiss army knife:

> "At best, a class hierarchy represents one dimension of an application, providing a mechanism for sharing implementation details between objects […]. At worst, we've seen too many codebases (including our own) that suffer complexity and duplication from using one mechanism to represent multiple concepts." (p. 16)

### Roles, responsibilities, collaborators

Framework borrowed from Wirfs-Brock and McKean (p. 16):
- an object is the implementation of one or more **roles**;
- a role is a set of related **responsibilities**;
- a responsibility is "an obligation to perform a task or know information";
- a **collaboration** is an interaction of objects or roles (or both).

The associated technique is **CRC cards** (Candidates, Responsibilities, Collaborators): index cards for exploring the potential structure of an application. The claimed benefit is cognitive: they make it possible "to experiment with structure without getting stuck in detail or becoming too attached to an early solution" (p. 16). Figure 2.3 (CRC card for the video game) is absent.

### Tell, Don't Ask

> "the calling object should describe what it wants in terms of the role that its neighbor plays, and let the called object decide how to make that happen." (p. 17)

This is the "Tell, Don't Ask" style, or more formally the **Law of Demeter**: "Objects make their decisions based only on the information they hold internally or that which came with the triggering message; they avoid navigating to other objects to make things happen" (p. 17).

Benefit: "Followed consistently, this style produces more flexible code because it's easy to swap objects that play the same role" (p. 17). The caller sees neither the neighbor's internal structure nor that of the system behind the role interface.

The counterexample is the "train wreck": a chain of getters "like the carriages in a train" (p. 17). The real excerpt found on the Internet chains `getModelisable()`, `getDockablePanel()`, `getCustomizer()`, `getSaveItem()`, `setEnabled(...)` to finally say `master.allowSavingOfCustomisations()` (p. 17). The short version "wraps all that implementation detail up behind a single call" and reduces the risk that a design change causes ripples at a distance (p. 17).

Second, subtler benefit: "It forces us to make explicit and so name the interactions between objects, rather than leaving them implicit in the chain of getters" (p. 17).

Naming the interaction brings out a concept that was buried in access mechanics. The short version is "much clearer about what it's for, not just how it happens to be implemented" (p. 17).

### But sometimes ask

The style is not absolutist: "Of course we don't 'tell' everything" (p. 17). You ask when reading information about **values** and **collections**, or when using a **factory** to create objects; occasionally to filter or find objects, provided you stay expressive and avoid train wrecks (p. 17-18).

The railway example is the most instructive. The naive version, in `Train.reserveSeats(ReservationRequest)`, loops over `Carriage` and tests `carriage.getSeats().getPercentReserved() < percentReservedBarrier`: it exposes `Carriage`'s internal structure, when there may be several types of carriages (p. 18). The corrected version asks the question actually meant: `carriage.hasSeatsAvailableWithin(percentReservedBarrier)` (p. 18).

> "Adding a query method moves the behavior to the most appropriate object, gives it an explanatory name, and makes it easier to test." (p. 18)

Important nuance: "We try to be sparing with queries on objects (as opposed to values) because they can allow information to 'leak' out of the object, making the system a little bit more rigid" (p. 18). When writing a query, it must describe "the intention of the calling object, not just the implementation" (p. 18).

### Unit-testing objects that collaborate

The chapter itself names the difficulty it has created: "We appear to have painted ourselves into a corner" (p. 18).

If objects are focused, send each other commands, and expose no way to interrogate their state, nothing remains to assert in a unit test. Figure 2.4 shows an object sending messages to three neighbors; how can you verify that it does so correctly without exposing its state? (p. 18). The figure is absent, but the statement is enough.

The answer is substitution: "One option is to replace the target object's neighbors in a test with substitutes, or mock objects" (p. 18).

You specify how the target object must communicate with its mocked neighbors for a triggering event; these specifications are called **expectations**. During the test, the mocks verify that they were called as expected and implement the stubbed behavior needed for the rest of the test (p. 18-19).

The decisive point is that collaborators **do not need to exist** when the test is written:

> "We can use the test to help us tease out the supporting roles our object needs, defined as Java interfaces, and fill in real implementations as we develop the rest of the system. We call this interface discovery." (p. 19)

This is where mocks become a **design** tool and not merely a testing tool: the test serves as a probe to discover missing roles. The announced example is extracting an `AuctionEventListener` in chapter 12 (p. 19) — out of scope.

Figure 2.6 ("Testing an object with mock objects") is absent, and Figure 2.5 bears the same caption: the text does not allow knowing what the two figures distinguish.

### The mockery and the structure of a test

The term **mockery** designates "the object that holds the context of a test, creates mock objects, and manages expectations and stubbing for the test" (p. 20) — an Ivan Moore pun adopted, the authors say, "in a fit of whimsy" (p. 20, note 2).

The essential structure of a test is given in five moves (p. 20): create the necessary mocks; create the real objects, including the target; specify how the mocks must be called by the target; call the triggering method(s); assert that the values obtained are valid and that all expected calls took place.

What is asserted is therefore not a state but a **relationship**:

> "The unit test makes explicit the relationship between the target object and its environment." (p. 20)

The test creates the whole cluster of objects and states the interactions between the target and its collaborators. The infrastructure can be hand-coded or provided by a mock framework (p. 20). And the instruction governing all the rest:

> "The important point […] is to make clear the intention of every test, distinguishing between the tested functionality, the supporting infrastructure, and the object structure." (p. 20)

---

## Chapter 3 — An Introduction to the Tools

Epigraph from Carlyle: "Man is a tool-using animal. Without tools he is nothing, with tools he is all." (p. 21).

### Choosing technologies

The book is about techniques, not technologies; but executable code was needed. Deliberate choice: Java with **JUnit 4** (version 4.6 at the time of writing), **Hamcrest**, and **jMock2** (p. 21). The authors hope to remain transposable: "If you're using something else, we hope we've been clear enough so that you can apply these ideas in your environment" (p. 21). The chapter is explicitly skippable for those who already know these tools (p. 21).

### JUnit 4

Principle: "JUnit uses reflection to walk the structure of a class and run whatever it can find in that class that represents a test" (p. 21).

- **Test case**: any method annotated `@Test`, with no return value or parameter (p. 22). The example is a `CatalogTest` with `containsAnAddedEntry()` and `indexesEntriesByName()` on a `Catalog` class managing `Entry` objects (p. 21).
- **Isolation**: JUnit creates a new instance of the test class for each method, which replaces fields before each test and makes tests independent (p. 22). The authors explicitly point out the divergence with NUnit, which reuses the same instance and requires resetting fields in `[Setup]`/`[TearDown]` or making them local (p. 22).
- **Assertions**: `assertTrue`, `assertNull`, `assertEquals`; on failure, `assertEquals` reports the expected value and the actual value (p. 22).
- **Expected exceptions**: the `expected` parameter of `@Test` declares the exception type; the test fails if there is no exception or if the type differs (p. 22).
- **Fixtures**: "A test fixture is the fixed state that exists at the start of a test" (p. 23), whose function is repeatability. The fixture lives in the fields of the test class; it can be initialized by field initializers, the constructor, or initialization blocks, and completed by `@Before` / `@After` (p. 23). Many tests do not need explicit teardown, the garbage collector being enough (p. 23).
- **Test runners**: the way JUnit explores and executes a class is controlled by a runner, configurable via `@RunWith` (p. 23-24). Example given: the `Parameterized` runner for data-driven tests, where the same methods run on values returned by a static method (p. 24). jMock uses a custom runner to check mocks automatically at the end of the test, before fixture teardown (p. 24).

The listings in this chapter are degraded by extraction (missing closing parentheses in `new Entry(...)` and `not(containsString(...))` calls). They are therefore not reproduced; their content adds nothing to the reasoning beyond what is summarized here.

### Hamcrest

> "Hamcrest is a framework for writing declarative match criteria." (p. 24)

It is not a testing framework, but it is used by several testing frameworks, including JUnit, jMock, and WindowLicker (p. 24). A **matcher** has three capabilities: say whether an object matches criteria, describe those criteria, and describe why an object does not match them (p. 24).

The mechanism is twofold:
- Matchers are not normally instantiated directly: static factories make the code readable — the example is a substring matcher applied to a sentence containing "bananas" (p. 24).
- They combine with `assertThat()`, which uses self-description to make the failure explicit (p. 24). The canonical example is negation: `not(containsString(...))` produces a message like "Expected: not a string containing 'bananas' / got: 'Yes, we have no bananas'" (p. 25).

> "Instead of writing code to explicitly check a condition and to generate an informative error message, we can pass a matcher expression to assertThat() and let it do the work." (p. 25)

Matchers are **extensible**: you write a new matcher by implementing the `Matcher` interface and a factory with an appropriate name, and it combines with existing expressions (p. 25). The book refers to Appendix B for writing custom matchers (p. 25) — absent from this file.

The interest for test design is indirect but real: a matcher that describes itself shifts effort from the error message to the expression of intent.

### jMock2

> "jMock2 plugs into JUnit (and other test frameworks) providing support for the mock objects testing style introduced in Chapter 2." (p. 25)

Two contributions: mocks are created dynamically, "so you don't have to write your own implementations of the types you want to mock"; and a high-level API allows specifying how the object under test must invoke its neighbors, and how those must behave in return (p. 25).

The design is explicitly expressive:

> "jMock is designed to make the expectation descriptions as clear as possible." (p. 25)

The authors accept unusual Java practices to achieve this, and ask the reader to suspend judgment until they have worked through the examples (p. 25).

Three concepts (p. 25-26):
- the **mockery** — the context of the object under test and its neighbors;
- the **mock objects** — the substitutes for the real neighbors during the test;
- the **expectations** — the description of how the object under test must invoke its neighbors.

The chapter's example is an `AuctionMessageTranslatorTest`: an `AuctionMessageTranslator` receives a raw close message and must notify its `AuctionEventListener` via `auctionClosed()`. The structure, described without copying the API: the test is run with the jMock runner; a `JUnit4Mockery` is held in a field named `context`, by convention; the `AuctionEventListener` mock is created by the mockery; the translator is instantiated with that mock; an expectation block declares that an `auctionClosed()` call is expected exactly once; then `processMessage` is called with the raw message (p. 26-27).

Two points of reasoning are worth retaining:

> "The AuctionMessageTranslator does not distinguish between a real and a mock listener: It communicates through the AuctionEventListener interface and does not care how that interface is implemented." (p. 26)

This is the concrete demonstration of chapter 2's *interface discovery*: the mock is acceptable only because the code depends on a role, not on an implementation.

> "Note that the test does not require any assertions. This is quite common in mock object tests." (p. 27)

The assertion is moved into the verification of expectations, performed by the runner at the end of the test (p. 26). A test without `assert` is therefore not a test without verification — but that reading is valid only within a framework that checks mocks.

The expectations API allows specifying (p. 27): the minimum and maximum number of invocations; whether an invocation is **expected** (failure if absent) or merely **allowed** (success if absent); parameter values, literal or constrained by Hamcrest matchers; ordering constraints between expectations; and behavior on invocation (return value, exception, other behavior).

The expectation block is also a design object:

> "An expectation block is designed to stand out from the test code that surrounds it, making an obvious separation between the code that describes how neighboring objects should be invoked and the code that actually invokes objects and tests the results." (p. 27)

The authors describe it as "a little declarative language" and refer to "Building Up to Higher-Level Programming" (p. 65) — out of scope (p. 27). They conclude on priority: "What really matters […] is not the implementation we happened to come up with, but its underlying concepts and motivations" (p. 27).

---

## What the book asserts without proving

This section distinguishes claims **argued** in the text from those that are **asserted** and referred to the authors' experience. None is false for all that; they are simply not supported in these 30 pages.

1. **The overall effect of TDD on quality.** "dramatically improves the quality of the systems we build, in particular their reliability and their flexibility" (p. 1). No measurement, no comparative case. It is an observation from professional experience.
2. **The testability → good design link.** "making code accessible for testing often drives it towards being cleaner and more modular" (p. 5) and, further on, easy testability ⇒ loose coupling and high cohesion ⇒ "well-designed" (p. 11). The reasoning is coherent, but it assumes testability is a reliable proxy for design. The book does not discuss cases where testability pushes toward an artificial structure.
3. **Loop redundancy.** "if a discrepancy slips through an inner loop, there is a good chance an outer loop will catch it" (p. 4). "Good chance" is not quantified; no detection rate is given.
4. **The urgency of feedback.** "The sooner we can get feedback about any aspect of the project, the better" (p. 4). Presented as a principle without cost. The cost of frequent deployment is not weighed here.
5. **Developers' dislike of testing.** "few developers enjoy testing their code" (p. 5). A sociological claim unsourced in the chapter.
6. **The robustness of tested code.** "it's actually quite hard to break the system—as long as we follow the practices" (p. 5). The conditional clause makes the statement unfalsifiable as it stands: nothing is said about what "following the practices" excludes.
7. **The small refactoring steps and avoidance of overengineering.** "applied rigorously and consistently, its many small steps can lead to significant structural improvements" (p. 7) is an argument from experience; the link between the outer loop and strictly necessary code ("we only write code that's directly relevant," p. 7) is posited as a consequence of the setup, not demonstrated.
8. **The horror anecdote** (p. 8-9) is a single, undated, uninstrumented case. Its force is rhetorical: it shows a possible failure mode, not its frequency.
9. **The domain model in communication patterns.** "In our view, the domain model is in these communication patterns" (p. 15). It is an ontological thesis assumed as such ("in our view"), not a result.
10. **The superiority of Tell, Don't Ask.** "Followed consistently, this style produces more flexible code" (p. 17). No counterexample of flexible code obtained otherwise is examined; "But Sometimes Ask" (p. 17) only acknowledges usage exceptions.
11. **Mocks as an interface-discovery tool.** *Interface discovery* (p. 19) is presented as a practice benefit; the chapter does not show a case where it would produce a bad role.

---

## What an agent can conclude, and what it cannot

### What is sufficiently established to be applied

- **The basic loop is unambiguously defined**: failing test → code to make it pass → refactoring toward the simplest implementation → start again (p. 6). The golden rule is operational: "Never write new functionality without a failing test" (p. 6).
- **There are two loops, not one.** An agent producing only unit tests misses the outer loop; the horror case shows that a system can be entirely green and do nothing (p. 7-9). Every task must therefore be anchored in a test that exercises visible behavior from the outside.
- **Each test level has its own question** (p. 9) and an associated quality type (p. 11): accept = the system works; integrate = our abstractions hold against immutable code; unit = our objects do what they should and are convenient to manipulate.
- **Difficulty in testing is design information**, not an obstacle to work around: "listening to the tests" (p. 11). The prescribed reaction is to investigate and then refactor, not to give up testing.
- **Values and objects are not tested the same way** (p. 13-14). On a value, you compare state. On an object, identity and evolution matter: you must observe messages, which makes mocks relevant.
- **Meaning lies in communication.** Following messages (p. 14-16) and naming interactions (p. 17) are directly usable review criteria: a chain of getters signals an unnamed interaction.
- **Mocks first serve to discover roles.** Collaborators may not exist when the test is written (p. 19); the test defines the interface, the implementation comes after. This is the strongest justification for using mocks in a TDD flow.
- **Tooling has distinct roles** (p. 21-27): JUnit structures and executes; Hamcrest expresses self-descriptive criteria; jMock2 creates substitutes and verifies interactions. A test without an explicit assertion can be complete if the runner checks expectations (p. 27).

### What these pages do not allow concluding

- **Nothing on metrics.** No productivity, defect-density, or cost data. The efficiency claims (p. 1, p. 5) remain programmatic.
- **Nothing on the quantity of tests.** The book does not say how many unit tests per class, nor when to stop coverage. The only bound given is qualitative: the acceptance test says when the feature is finished (p. 7), and the passing test says when enough has been done (p. 6).
- **Nothing on cases where mocks harm.** Chapter 2 presents them as the answer to the assertion problem; it does not discuss fragile tests, coupling to interactions, or cases where a state test would be preferable. An agent therefore cannot deduce a "mock systematically" doctrine from these pages.
- **Nothing on concrete refactoring.** The definition and status of microtechnique are set out (p. 7), but no catalog of transformations appears.
- **Nothing on the practices of later chapters.** The text repeatedly refers out of scope: chapter 10 (end-to-end build), chapter 12 (`AuctionEventListener`), chapter 20 ("listening to the tests" patterns), page 65 ("Building Up to Higher-Level Programming"), Appendices A and B. These references are **accepted holes**: they must not be filled by inference.
- **Nothing visual.** The six figures in scope are absent from the file. We know their captions, not their content; any graphical description would be an invention.
- **Nothing on performance or concurrency.** Absent from these pages.
- **Nothing that allows saying TDD *causes* good design.** The book establishes a feedback loop between testability and structure (p. 5, p. 11); it does not establish univocal causality, and the word "often" (p. 5) specifically invites not positing it.

### Practical consequence for an agent

The usable reading is therefore **procedural and critical**: apply the two-level loop, treat testing difficulty as a signal, distinguish value from object before writing an assertion, name interactions rather than chaining accessors. But do not present as proven what the book presents as its experience, nor fill absent chapters with plausible reconstructions.
