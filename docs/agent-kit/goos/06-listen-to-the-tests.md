# Listening to the tests — chapters 20-24

Digest of *Growing Object-Oriented Software, Guided by Tests* (Freeman & Pryce), Part IV "Sustainable Test-Driven Development", p. 227-286.

## Framework: Part IV (p. 227)

Part IV opens with a thesis that governs everything else: tests must be given as much care as production code, "although the coding styles may differ" (p. 227). The targeted qualities — expressiveness, diagnostics, robustness to change — are presented as interdependent; the authors moreover admit they had trouble splitting the material into coherent chapters, proof that the division is pedagogical and not ontological.

The most useful point for an agent is the central warning: a testing difficulty is not first a test problem. "often it's a hint that our design ideas are wrong and that we ought to change the production code" (p. 227). In other words, the test is a design sensor, not only a safety net.

## Chapter 20 — Listening to the Tests

### Introduction (p. 229)

The chapter starts from concrete experience: when writing a test is painful, it is generally because the class is too coupled to its environment or has no clear responsibility. The prescribed approach is sequential: first ask whether this is an opportunity to improve the code, only then work around it with a more complicated test or a more sophisticated tool. The formula to remember: "the qualities that make an object easy to test also make our code responsive to change" (p. 229).

Two categories of test smells are distinguished. The first, Meszaros's, concerns the badly written test (confusing, fragile): it is not addressed here. The second — this chapter's — is where "a test is highlighting that the target code is the problem" (p. 229), a variant of Meszaros's "Hard-to-Test Code". The operational question is therefore not "how do I test?" but "why is this difficult to test?".

### I Need to Mock an Object I Can't Replace (without Magic)

#### Singletons Are Dependencies (p. 229-231)

Canonical example: `new Date()` fetches the time via `System.currentTimeMillis()`. A test wanting to check an expiry delay must either wait overnight, or intercept the constructor through aspects or bytecode manipulation. The smell is named: dependency on a global singleton.

The fix consists in introducing a `Clock` abstraction passed to the constructor. The authors' argument against the objection "that breaks encapsulation" is clear: "we've seen so many systems that are impossible to test because the developers did not isolate the concept of time" (p. 231). Making the dependency visible is presented as a gain, not a loss — especially when the service is deployed in several time zones.

#### From Procedures to Objects (p. 231-232)

Once `Clock` is introduced, the authors push further: the fact that `Receiver` must call `firstDateIsDifferentFrom(now)` reveals that calendar code landed in the wrong object. "It's the wrong object; that kind of work should be done in Clock" (p. 231). The test is rewritten to expect `clock.dayHasChangedFrom(date)`.

Then third iteration: `Receiver` keeps a date only to detect a day change; everything is delegated to a `SameDayChecker` with `hasExpired()`. The final `Receiver` knows nothing about dates anymore. The methodological lesson is that each time the test becomes simpler, a domain concept appears: `Clock`, then `SameDayChecker`. The test did not only validate, it *extracted* objects.

#### Implicit Dependencies Are Still Dependencies (p. 232-233)

A global value does not remove a dependency, it makes it inaccessible. Lived illustration: a .NET library that required ActiveDirectory to load, while the targeted feature did not need it, and installation was impossible on the machine. The developer wanted it to "just work"; result, nothing worked.

The principle stated: an object boundary must be visible; an object deals only with local or explicitly passed values, echoing "Context Independence" (p. 54). Secondary benefit emphasized: making time testable forced explicit statement of `Receiver`'s needs and clarified the domain.

#### Use the Same Techniques to Break Dependencies in Unit Tests as in Production Code (p. 233)

Frameworks that manipulate class loaders or bytecode to break dependencies without touching the target code are classified as "advanced techniques", with a hidden cost. The critique is severe: these tools "waste a valuable source of feedback" (p. 233). The reasoning is temporal — the developer will have to fix the structure anyway to deliver an emergency, but in the meantime the bad structure will have contaminated the neighbors and the original intent will be lost. Metaphor retained: grease is easier to remove before it is baked in.

### Logging Is a Feature (p. 233-235)

The logging case is announced as "more contentious". The founding distinction opposes two similar-looking lines:

- *support logging* (error, info) is part of the system's user interface; it is read by support, administrators, operators;
- *diagnostic logging* (debug, trace) is infrastructure for programmers, and should not be enabled in production.

Methodological consequence: the first must be driven by requirements (audit, incident recovery) and tested; the second is scaffolding, probably not test-driven, and may be less consistent. "After all, didn't we just agree that these messages are not to be used in production?" (p. 234).

#### Notification Rather Than Logging (p. 234)

The practical problem of static logging is described precisely: you must read the file system or manage a test appender, clean up after yourself, set the right level on the right logger. Noise in the test signals that the code works at two levels at once — the domain and the infrastructure.

The example shows an `if (logger.isInfoEnabled())` inserted in a filter-selection loop: vocabulary and style change abruptly between the functional part and the report part. The proposed replacement is `support.notifyFiltering(tracker, location, filter)`, where `support` can be a logger, a message bus, or pop-ups — a detail irrelevant at this level. Two gains: the test can pass a local mock, and you test "objects, rather than formatted contents of a string" (p. 234).

#### But That's Crazy Talk… (p. 235)

Anticipation of the "over-design" objection. The answer lists four benefits: writing in terms of intent (helping support) rather than implementation (logging); centralizing reporting in few places for consistency and reuse; structuring reporting according to the domain and not Java packages; and, by writing one test per report, avoiding the syndrome "I don't know what to do with this exception, so I'll log it and carry on" (p. 235), a source of log bloat and failures.

The objection "I can't pass a logger, I have them everywhere" is reframed as a smell: the design is not clear enough, part of support logging is actually diagnostic, or too much duplication remains and the "choke points" have not been found. The chapter refuses to decide on the fate of diagnostic logging (scaffolding to dismantle or infrastructure to maintain): it asserts that the distinction itself gives the freedom to choose. Final anecdote: a system whose logs had to be wiped after a week to fit on disk, so that useful logs had disappeared at diagnosis time — "If they'd logged nothing at all, the system would have run faster with no loss of useful information" (p. 235).

### Mocking Concrete Classes (p. 235-237)

Technique: inherit from the class to be mocked and override the called methods, by hand or via a framework. Verdict: "a technique that should be used only when you really have no other options" (p. 235-236).

The hand-written example (a `MusicCentre` that must start a `CdPlayer` at the requested time, with a `MutableTime` captured by an anonymous subclass) works but leaves the relationship implicit. The central argument: the mock object serves to bring out a relationship between objects; by subclassing, nothing in the domain code makes that relationship visible. You lose the possibility of spotting that the service provided could be useful elsewhere.

The demonstration is striking: `CdPlayer` also exposes `stop()`, `gotoTrack()`, `spinUpDisk()`, `eject()`, whereas `MusicCentre` only uses start and stop. Requiring a `CdPlayer` is therefore an overspecification; the real need is a `ScheduledDevice`. The authors link this to Robert Martin's Interface Segregation Principle (1996): "Clients should not be forced to depend upon interfaces that they do not use" (p. 236) — exactly what mocking a concrete class does.

Second argument, called "more subtle but powerful": extracting an interface forces you to *name* the discovered relationship. "Once something has a name, we can talk about it" (p. 236). Naming is presented as a thinking tool, not a formality.

#### Break Glass in Case of Emergency (p. 237)

Three tolerances: legacy that we control but cannot change all at once; immutable third-party code (refer to chapter 8); and the case where writing a veneer over the external library costs more than it returns. The authors admit having broken the rule for `Logger` in chapter 19, apologizing for it. They add a hard rule, valid even in an emergency: never override a class's internal mechanisms, only visible methods — otherwise the test locks onto implementation quirks. Corollary: exposing an internal method to override it in a test is also forbidden. If the structure is missing, it is because the test asks you to split the class into composable features.

### Don't Mock Values (p. 237-238)

Dry rule: "There's no point in writing mocks for values (which should be immutable anyway). Just create an instance and use it" (p. 237). The example mocks two `Video`s to return 40 and 23 minutes and check a sum — an absurdity flagged by a comment in the code itself: `// Don't do this`.

Two heuristics to recognize a value: it is immutable (with the caveat that it may be an *adjustment object*, cf. "Object Peer Stereotypes", p. 52); and you cannot find a meaningful name for the class that would implement the interface — if `Video` were an interface, what would the implementation be, if not `VideoImpl`? Refer to "Impl Classes Are Meaningless" (p. 63). If the value is too complicated to instantiate, the answer is the builder from chapter 22, not the mock.

### Bloated Constructor (p. 238-240)

Diagnosis of an overlong constructor: it got there by adding dependencies one by one. It is "not dreadful" — the process served to sort out the design — but it must be cleaned up. The main lead: look for an implicit structure, that is, arguments that together form a concept.

Case studied: `MessageProcessor` takes unpacker, auditor, counterpartyFinder, locationFinder, domesticNotifier, importedNotifier. The mere thought of writing expectations for all these objects "makes us wilt" (p. 239) — testing effort is used here as a measure of complexity. Two successive extractions: `counterpartyFinder` pushed into the unpacker (always used together, one calls the other); then the trio locationFinder + two notifiers grouped into `MessageDispatcher`. The final constructor holds three arguments and the processor exposes the three canonical steps: receive, process, forward.

Two detection conditions are made explicit: arguments always used together in the class, and arguments with the same lifetime. Once the coincidence is spotted, "we have the harder task of finding a good name that explains the concept" (p. 239). Sign of a healthy design: the change integrates easily, it suffices to find the creation points. The authors note that you can then extract the dispatcher's creation to reduce syntactic noise.

### Confused Object (p. 240-241)

Another diagnosis of the same symptom: the object is too big, it has too many responsibilities. `Handset` (network, camera, display, dataNetwork, addressBook, storage, tuner…) is compared to the mobile phone: we accept hardware confusion for lack of pockets, "but that doesn't apply to code" (p. 241). Refer to Feathers (2004, ch. 20) for splitting techniques.

The signal on the test side is remarkable: the test suite also looks confused, the tests of different features have nothing to do with one another, you can modify one area without touching the others. Operational test proposed: if you can split the test class into slices that share nothing, you should probably split the object the same way.

### Too Many Dependencies (p. 241-242)

Third diagnosis: not all arguments are dependencies. Recall of peer typology (p. 52): dependencies are passed to the constructor; *notifications* and *adjustments* can have defaults and be reconfigured later.

`RacingCar` example with eight parameters. The decisive clue is syntactic but meaningful: "it's the only field that's final" (p. 242) — only `track` is a true dependency. `listener` is a notification, the rest (tyres, suspension, wings, fuel, strategy) are adjustments modifiable by the user before or during the race. The constructor is reduced to `Track`, each other peer receiving a named default value (`TyreTypes.mediumSlicks()`, `WingTypes.mediumDownforce()`, `fuelLoad = 0.5`), and the listener a null object (`CarListener.NONE`). Note: `final` as a dependency marker is a language clue, not a universal rule — the book does not discuss languages without `final`.

### Too Many Expectations (p. 242-243)

A test where everything is an expectation makes everything equally important: "we can't tell what's significant and what's just there to get through the test" (p. 243). The diagnosis is made by classifying the called methods: only `thirdParty.proceedWith()` and `thirdParty.adjourn()` have effects outside the class, and calling them more than once would be an error; the others are queries, repeatable without consequence.

Hence the operational distinction: *stubs* simulate real behavior to get the test through; *expectations* are assertions about how the object interacts with its neighbors. Rewrite: `allowing(...)` for queries, `one(...)` for the command. The test becomes explicit about "how we expect the object to change the world around it" (p. 243). Refer to "Allowances and Expectations" (p. 277).

#### Write Few Expectations (p. 243)

Rule calibrated by the experience of a colleague, Romilly Cocking, surprised by the small number of usual expectations. The parallel is explicit with the "not too many assertions" rule: too many expectations means either a test unit that is too big, or excessive locking of interactions.

#### Special Bonus Prize (p. 244)

Additional improvement, presented with humor ("Moment of Smugness™"): the test revealed a chain of objects traversed to reach the `case`, hence irrelevant dependencies. Better tell the nearest neighbor to do the work (`organization.adjudicateBetween(...)` or `thirdParty.startAdjudication(...)`), which also gives more balanced code. It is an application of "Tell, Don't Ask" at the design level, discovered by the test.

### What the Tests Will Tell Us (If We're Listening) (p. 244-246)

Four benefits generalize the chapter:

- **Keep knowledge local** — smells of the "magic to create a mock" type signal a leak of knowledge between components; if knowledge remains internal or passed, the implementation is independent of its context and the object is movable.
- **If it's explicit, we can name it** — refusing to mock concrete classes aims to name the *relationships* as much as the objects; "if we have something's true name, we can control it" (p. 244).
- **More names, more domain information** — emphasizing communication rather than being produces types defined in domain terms, hence more business vocabulary in the code.
- **Pass behavior rather than data** — applying "Tell, Don't Ask" leads to passing callbacks (example of `SniperCollector`, ch. 17) rather than exposing a collection to fill.

The chapter ends on a testimony posted to the jMock list: unreadable tests, 500-line test classes inheriting from a 500-line abstract class, refactorings causing massive changes in tests. Authors' comment: "A unit test shouldn't be 1000 lines long!" (p. 245). A test must focus on a few classes and not require a large fixture or much preparation. The final diagnosis is circular and accepted: poor internal quality of the system produces bad tests, and bad tests slow development to the point where the team hacks. Hence the interest of being attentive early, "long before our unit tests approach 1000 lines of code" (p. 246).

## Chapter 21 — Test Readability

### Introduction (p. 247)

Trajectory observation: teams adopting TDD first gain in productivity, then the pace drops when tests become a maintenance burden. Readability is posited as a condition of sustainability, with a simple economic argument: each time a developer stops to decipher a test, they are not producing a feature.

The asymmetry between test code and production code is stated precisely: the test must be *concrete about values* and *abstract about the mechanism*; production is the opposite — abstract about values, concrete about the manner. Another asymmetry: the test is at the end of the dependency chain, so it does not have to fit into an object graph; it must express the intent of the target code. Stated objective: "a declarative description of what is being tested" (p. 247).

### Could Do Better (p. 248)

Five readability problems are listed, and this list serves as the chapter's table of contents:

1. test names that describe neither the purpose of the case nor its difference from the others;
2. single test cases that seem to exercise several features;
3. test structures that differ from one test to another, preventing diagonal reading;
4. tests invaded by setup and exception-handling code, which buries the essential logic;
5. literal values ("magic numbers") whose significance is unknown.

The section title comes from a phrase on British school reports, flagged in a note.

### Test Names Describe Features (p. 248-250)

Three generations of naming are reviewed. `test1`, `test2`, `test3`: "naive", almost gone. Naming after the exercised method (`isReady`, `choose`, `choose1`): better, but at best a duplication of information already readable in the target class, hence a DRY violation (Hunt 1999). "We don't need to know that TargetObject has a choose() method — we need to know what the object does in different situations" (p. 249).

The right practice is the TestDox convention (attributed to Chris Stevenson): each test name reads as a sentence whose target class is the implicit subject. The examples given are sentences about `List`: keeps insertion order, accepts multiple references to the same item, throws an exception when removing an absent item. Translation into method names gives `holdsItemsInTheOrderTheyWereAdded()`, `canHoldMultipleReferencesToTheSameItem()`, `throwsAnExceptionWhenRemovingAnItemItDoesntHold()`. Names can be long since they are called only by reflection.

The point of the convention is to force thinking in terms of *what the object does*, not *what it is*, and to provide a continuous style from user stories to unit tests via tasks and acceptance tests.

Complementary style rule: a name must state the expected result, the action, and the motivation of the scenario. `pollsTheServersMonitoringPort()` is judged insufficient — why, and what happens next? The positive counterexample is `notifiesListenersThatServerIsUnavailableWhenCannotConnectToItsMonitoringPort()`.

#### Test Name First or Last? (p. 250)

Two practices coexist: provisional name then test body then final name; or name first (Steve's preference) to clarify intent. The book does not decide, only final consistency counts.

#### Regularly Read Documentation Generated from Tests (p. 250)

The TestDox format fulfills TDD's documentary promise; tools (IntelliJ plug-in) unfold camel case and link it to the tested class. The operational recommendation is to regularly reread the generated documentation: it gives a fresh perspective. Lived example: while generating a screenshot for figure 21.1, Nat notices an obscure test name and renames it to "translates numbers to key strokes in all known layouts".

### Canonical Test Structure (p. 251-252)

The standard structure has four beats: Setup (context), Execute (trigger), Verify (expected visible effect), Teardown (cleanup). "Arrange, Act, Assert" is cited as a variant merging certain steps. The argument is cognitive: the standard form allows quickly spotting expectations and assertions and linking them to the tested code. And, as elsewhere in the book, failure of form is a signal: if writing the test in standard format is difficult, "that's often a hint that the code is too complicated or that we haven't quite clarified our ideas" (p. 251).

Variant for mocks: some assertions (expectations) are declared before execution and verified implicitly afterward; the chapter 19 example (`LoggingXMPPFailureReporterTest`) is annotated Setup / Expect / Execute / Assert / Teardown.

#### Write Tests Backwards (p. 252)

The writing order is not the reading order: name first (to decide the objective), then the call to the target code (entry point), then expectations and assertions (to know which effects are expected), then setup and teardown (to define the context). A few adjustments to satisfy the compiler are allowed. Then you run the test and watch it fail — explicit link with "Watch the Test Fail" (p. 42).

#### How Many Assertions in a Test Method? (p. 252)

The "one assertion per test" rule is recognized as useful as a *training rule* for beginners, but judged impractical. Replacement rule: one coherent feature per test, representable by a handful of assertions. If the test asserts things about different features, split it. Final criterion: "as a reader of this test, can I figure out what's significant?" (p. 252).

### Streamline the Test Code (p. 252)

Principle: all code should favor the "what" over the "how", tests included; the more implementation detail in the test method, the less the reader sees what matters. Everything that does not contribute to the description in domain terms must be moved out of the method — sometimes by restructuring, sometimes by ignoring syntactic noise.

#### Use Structure to Explain (p. 253)

The book accepts writing tiny methods like `translatorFor()` purely to reduce Java noise. The central example is a composed matcher: `assertThat(instruments, hasItem(instrumentWithPrice(greaterThan(81))))`, whose line expresses the intent while a `FeatureMatcher` implements the check. Accepted verdict: "This may create more program text in the end, but we're prioritizing expressiveness over minimizing the source lines" (p. 253). This matcher will later produce the diagnostic message cited in chapter 23.

#### Use Structure to Share (p. 253)

Extraction of common methods for setup, teardown, assertions, and sometimes event triggering; example of `expectSniperToFailWhenItIs()` in chapter 19. The warning is important and nuanced: do not abstract to the point of no longer seeing what the test does. "We refactor enough to be able to see its flow, but we don't always refactor as hard as we would for production code" (p. 253). It is an explicit exception to the dogma of uniform refactoring.

#### Accentuate the Positive (p. 253-254)

Rule: an exception is caught in a test only if you want to assert something about it. The counterexample catches `TemplateFormatException` to call `fail()` with a concatenated message, which destroys stack trace information. Solution: let it propagate, adding `throws Exception` to the signature — possible because the method is called only by reflection. The final test holds in one assertion. Side benefit: "which tells us just what is supposed to happen and ignores everything else" (p. 254).

#### Delegate to Subordinate Objects (p. 254)

When methods are no longer enough, auxiliary objects are needed: the chapter 11 test rig (`ApplicationRunner`, `AuctionSniperDriver`, `FakeAuctionServer`) makes it possible to write in terms of auctions and Snipers rather than Swing and messaging. The test data builder (ch. 22) is the most common variant for data structures.

Two methods of manufacturing these objects are opposed: first write the dream test then fill in the supporting objects (ch. 11 approach); or write the code directly in tests then extract clusters of behavior — origin of WindowLicker, born as auxiliary code in JUnit tests to talk to the Swing event dispatcher.

### Assertions and Expectations (p. 254-255)

Assertions and expectations must state precisely what matters. The frequent defect is excessive detail, which makes the test unreadable and fragile (refer to "Too Many Expectations", p. 242). The rule is to define as narrowly as possible: in the assertion on the instrument, only the strike price is checked; in a chapter 19 expectation, only the identifier and the message count, the third argument accepting any `RuntimeException`. Nod to pre/postconditions learned in class.

Specific warning about `assertFalse()`: combining the message and the negation makes reading ambiguous. `assertThat("end date", first.endDate(), not(equalTo(second.endDate())))` is preferred, with the advantage of showing the received value in the failure report.

### Literals and Variables (p. 255-256)

The test is more concrete than production, hence richer in literals. The problem is semantic: a literal does not say whether it is significant (just outside the allowed range) or arbitrary (a value to trace and pass along). Solution: allocate literals to variables and constants whose name describes the function. Examples: `UNUSED_CHAT = null` in chapter 12, to say an argument is not used by the target code; team conventions such as `INVALID_ID = 666`. "We name variables to show the roles these values or objects play in the test" (p. 256). The chapter refers to chapter 23 for techniques that make the value itself speak.

## Chapter 22 — Constructing Complex Test Data

### Introduction and Object Mother (p. 257-258)

The problem arises from a good practice: if you are strict about constructors and immutable value objects, every creation in a test requires all arguments. In production, these objects are built in few places, with available values (input, database, received message); in tests, everything must be supplied by hand. The example `new Order(new Customer("Sherlock Holmes", new Address("221b Baker Street", "London", new PostCode("NW1", "3RX"))))` drowns the test in information that does not contribute to the tested behavior.

Double consequence: degraded readability, and fragility — a constructor change breaks many tests.

The *object mother* pattern (Schuh 2001) answers with a class of factory methods: `ExampleOrders.newDeerstalkerAndCapeOrder()`. Benefits: readability through naming, reuse for maintenance. Structural limit: every variation requires a new factory (`newDeerstalkerAndCapeAndSwordstickOrder()`, `newDeerstalkerAndBootsOrder()`), and the class ends up either duplicated or shattered into an infinity of fine methods. The book does not condemn the pattern, it shows its breaking point: variation.

### Test Data Builders (p. 258-259)

A test data builder has one field per constructor parameter, initialized to a safe value; chainable public methods to override these values; and, by convention, a `build()` called last. Optional refinement: a static factory for the builder itself, to make the test clearer (`anOrder()`). The `OrderBuilder` example includes a `CustomerBuilder().build()` as default, an empty list of lines, and a zero discount. Footnote: the pattern is essentially a Smalltalk cascade.

Three claimed properties, plus one:

1. it wraps the syntactic noise of object creation;
2. the default case is simple (`new OrderBuilder().build()`), the special case barely more complicated;
3. it protects the test against structural changes — adding an argument to the constructor requires changing only the builder and the tests that motivated the argument;
4. it makes errors visible, because each method names the intent of its parameter.

The fourth point is illustrated by a reading bug: `TestAddresses.newAddress("221b Baker Street", "London", "NW1 6XE")` does not say that "London" is passed as the second address line rather than as city; the builder version, with `withStreet` / `withStreet2` / `withPostCode`, makes the error obvious.

### Creating Similar Objects (p. 259-260)

For several close objects, creating one builder per object produces duplication and hides the difference (two orders identical except for the discount). Better approach: initialize a builder with the common state, then, for each object, define only what differs and call `build()`. "We can name the builder after the features that are common, and the domain objects after their differences" (p. 260).

Important limit: this works well only if the objects differ by the *same* fields. If the fields differ, each `build()` inherits previous modifications — the example shows an `orderWithGiftVoucher` silently carrying the 10% discount applied before. Three remedies: builder copy constructor (`new OrderBuilder(hatAndCape)`), a `but()` method returning a copy, or — safest for complex setups — functional `with` methods returning a new copy instead of mutating. The last choice turns the builder into an immutable value, at the price of allocations.

### Combining Builders (p. 261)

When one builder uses others, passing the *builders* rather than the built objects removes nested `build()` calls and highlights what is being built rather than the construction mechanics. The result is more readable, with a syntax nuance in the listing (parentheses) that should not be overinterpreted.

### Emphasizing the Domain Model with Factory Methods (p. 261-262)

Factories (`anOrder()`, `aCustomer()`, `anAddress()`) compress the expression further to a sentence: `anOrder().fromCustomer(aCustomer().withAddress(anAddress().withNoPostcode())).build()`.

The compression makes a duplication visible: the type name appears both in the `with` method name and in the builder's. Hence the use of overloading — a single `with(...)` letting the type system choose the field. That only works if there is a single argument of each type; with `String`s, explicit names are needed. The book turns this constraint into an argument: "This should encourage us to introduce domain types" (p. 262), refer to "Domain Types Are Better Than Strings" (p. 213). A `PostCode` allows `with(postCode("NW1", "3RX"))` where the rest requires `withStreet` / `withCity`.

### Removing Duplication at the Point of Use (p. 262-264)

#### First, Remove Duplication (p. 262-263)

Context: an asynchronous order-processing system, with `requestSender`, `progressMonitor`, `gui`. The initial test repeats creation, sending, and waiting for two orders. The first reflex — a method `submitOrderFor(String... products)` — works for one case but does not scale: variants (discount, gift voucher, cancellation, amendment) produce a family of overloads (`submitOrderFor(String product, int count, String otherProduct, int otherCount)`…). That is exactly the limit of the object mother, found again at the level of the helper method.

The fix consists in passing the *builder* through the helper method, not its arguments: `sendAndProcess(anOrder().withLine("Deerstalker Hat", 1))`. The method adds support details (`withDefaultCustomersReference(nextCustomerReference())`), builds, sends, and waits. The name `withDefault...` explicitly marks that the test can override the value.

#### Then, Raise the Game (p. 264)

The test remains a script. Renaming `sendAndProcess` to `havingReceived` and `checkDisplayedTotalSalesFor` to `displaysTotalSalesFor` moves the emphasis from mechanism to expected behavior. The second test shown (`takesAmendmentsIntoAccountWhenCalculatingTotalSales`) introduces `anOrderAmendment()` and a shared customer, which shows that the setup holds when the scenario becomes more complex.

The assessment is a trajectory: from a procedural test, behavior is extracted into builders, and you arrive at a declarative description of the feature, "the sort of language we could use when discussing the feature with someone else, even someone non-technical" (p. 264).

### Communication First (p. 264-265)

Builders are tied to a broader obsession: the language of code, with the principle that code is made to be read. Combined with factories and test scaffolding, they produce literate, declarative tests that describe intent, not a sequence of steps.

Claimed consequence: these tests can serve to communicate with non-technical stakeholders, "if they're willing to ignore the obscure punctuation" (p. 265). FIT (Mugridge 2005) is cited as a tool dedicated to this collaboration; the LiFT team is cited as proof that you can get the essentials while staying in development tooling — and, in any case, write better tests for yourself.

## Chapter 23 — Test Diagnostics

### Design to Fail (p. 267)

Founding reversal: "The point of a test is not to pass but to fail" (p. 267). A failing test has done its job. Even an unexpected failure, in an unrelated area, is valuable: it reveals implicit relationships that were not spotted.

The case to avoid absolutely is the test you do not know how to diagnose. Having to open the debugger to find the point of disagreement signals at minimum that the test does not express requirements clearly enough; at worst, you enter "debug hell" with deadlines to meet and no idea of the time to fix — the moment when the temptation to delete the test becomes strong, with loss of the safety net.

Sidebar "Stay Close to Home": synchronize frequently with the repository, down to every few minutes, so that going back costs little; and do not hesitate to throw code away to start again with a clear head. The link with chapter 21 is explicit: there static readability, here information at execution time.

### Small, Focused, Well-Named Tests (p. 268)

The best diagnostic is structural: keep each test small, focused, and well named (ch. 21). If the test is small, its name says the essentials of what failed. No tool replaces this discipline.

### Explanatory Assertion Messages (p. 268)

JUnit offers an overload whose first parameter is a failure message; the authors observe it is underused. Without a message, the failure displays `ComparisonFailure: expected:<[16301]> but was:<[16103]>`, which describes the symptom (the balance is 16103) and not the cause (the balance calculation is wrong). With a message, you read `outstanding balance expected:<[16301]> but was:<[16103]>`. Point of doctrine: the message must name *what is asserted*, not repeat the value.

### Highlight Detail with Matchers (p. 268)

`assertThat()` with Hamcrest matchers adds a level of detail: the Matcher API knows how to describe the value that failed. The strike price example produces `Expected: a collection containing instrument at price a value greater than <81>` then `but: price was <50>, price was <72>, price was <31>` — you see which values are involved, not only that an element is missing. The mechanism relies on the `FeatureMatcher` extracted for the test in chapter 21: the two chapters hold together.

### Self-Describing Value (p. 269)

Alternative to the message: put the detail in the value itself. The idea is put "in the same spirit as the idea that comments are a hint that the code needs to be improved": if you must explain the assertion, the failure could be made more obvious.

Example: giving the customer account the value `"a customer account id"` produces `expected:<[a customer account id]> but was:<[id not set]>`; no message needed anymore, the value says its role and the failure says what is missing.

For reference types, the book goes further with dates: `new Date(1000)` and `new Date(2000)` produce an unreadable GMT-time failure with no indication of origin. A factory `namedDate(1000, "startDate")` returning an anonymous subclass of `Date` whose `toString()` returns the name gives `Expected: <startDate> got: <endDate>` — the failure says the wrong field was assigned. The footnote links this to "Domain Types Are Better Than Strings" (p. 213): domain types give a place to hang this behavior.

### Obviously Canned Value (p. 270)

When a value cannot self-describe (a `char`, an `int`), implausible values are used, impossible to confuse with a production value: a negative (if the code supports it), `Integer.MAX_VALUE` (if out of range), or a 1970 date for a system that does not go back that far. Team conventions reinforce the effect: `INVALID_ID` with three digits where real identifiers have five or more is immediately noticeable.

### Tracer Object (p. 270-271)

Need: check that an object is properly carried by the tested code and routed to the right collaborator. The *tracer object* is a special case of Obviously Canned Value: a dummy object with no behavior of its own, whose only function is to describe its role in case of failure.

The example uses named mocks: `context.mock(LineItem.class, "item1")`, `"item2"`. The failure report becomes readable: `expected once, already invoked 1 time: billing.add(<item1>)`, then `! expected once, never invoked: billing.add(<item2>)`, with the history `what happened before this`. The book notes that jMock accepts a name when creating the mock and *requires* it when several mocks have the same type.

The tracer object is also presented as a design tool: an empty interface can mark and name a domain concept and show its role in a collaboration; it is then filled with methods as the code grows.

### Explicitly Assert That Expectations Were Satisfied (p. 271)

A test mixing expectations and assertions can produce a misleading failure: expectations are verified after the test body, so an assertion can fail before, masking the missing collaboration that is the real cause. In some cases, you must call `context.assertIsSatisfied()` before the assertions to get the right report.

The link with general discipline is explicit: it is a reason to "Watch the Test Fail" (p. 42). If you expect an unsatisfied expectation failure and a postcondition fails, you discover the need for the explicit call.

### Diagnostics Are a First-Class Feature (p. 271-272)

The TDD cycle goes from three to four beats: *fail, report, pass, refactor*. The "report" step — checking that the failure is understandable — is presented as proof that the feature has been understood, and as a gift to whoever changes it in a month. Figure 23.1 (p. 272) places diagnostic improvement inside the cycle, on the same footing as code cleanliness.

## Chapter 24 — Test Flexibility

### Introduction (p. 273-274)

Framework: as the system grows, test maintenance becomes a burden if tests are badly written. Readability and diagnostics reduce that cost; it remains to guarantee that a test fails only when *its* code is broken, otherwise you get fragile tests that slow development and inhibit refactoring.

Three causes of fragility are named:

- coupling too strong to parts or behaviors unrelated to what is tested;
- overspecification of expected behavior;
- duplication when several tests exercise the same production behavior.

Crucial point: fragility is not only a property of test writing, it is also a property of design. An object with many dependencies, or hidden dependencies, will see its tests break when distant parts change. "We can use test brittleness as a valuable source of feedback about design quality" (p. 273).

Virtuous relation posited between readability and resilience: a focused test, with clean setup and little duplication, is easier to name and more obvious as to its purpose. The whole chapter then boils down to one rule.

### Specify Precisely What Should Happen and No More (p. 274)

The single rule: JUnit, Hamcrest, and jMock allow specifying exactly what is wanted from the target code. The more precise you are, the more the code can vary in uninvolved dimensions without falsely breaking a test. Secondary benefit: precision makes the test clearer about what is important and what is not.

### Test for Information, Not Representation (p. 274-275)

A test must sometimes supply a value to trigger behavior (parameter, or return of a stubbed query). If it is structured according to the *representation* of that value by other parts of the system, it depends on those parts and will break when they change.

Textbook case: `CustomerBase.findCustomerWithEmailAddress` returns `null` if no customer. The test stubs `will(returnValue(null))`. Two problems: the test is not self-explanatory (what does `null` mean here?), and maintenance is costly. Later, a `NullPointerException` in production makes the API change to a `Maybe<Customer>` type. The compiler cannot warn, since `null` is also a valid value of `Maybe<Customer>`: you must watch all tests fail and fix them one by one.

With a well-named constant, `NO_CUSTOMER_FOUND`, a single line changes (`null` → `Maybe.nothing()`) and tests remain intact. Rule: "Tests should be written in terms of the information passed between objects, not of how that information is represented" (p. 275). Corollary: significant values are defined in one place (`UNUSED_CHAT` in ch. 12 is the other example). For complex structures, the chapter 22 builders play the same screen role.

### Precise Assertions (p. 275-276)

Assertions must focus on what is relevant to the scenario: do not assert values that the test inputs do not determine, nor re-assert behavior covered elsewhere. Expected benefits: one test per unique aspect of behavior, increased robustness, less duplication.

Simple equality does not scale when the result becomes complex: comparing the whole result on every scenario is misleading and creates an implicit dependency on the global behavior of the tested object. Two sources of complexity are distinguished.

**Structured value types**: you can assert directly on an attribute — `assertEquals("strike price", 92, instrument.getStrikePrice())` without comparing the whole instrument. Matchers refine further: `assertThat(instrument.getTransactionId(), largerThan(PREVIOUS_TRANSACTION_ID))` says that only being larger counts, not the exact value, and produces a good failure message.

**Text strings**, implicit and very frequent complexity. Sometimes you know the exact text (the `FakeAuctionServer` of ch. 8 looks for precise messages); often you only want to check the presence of certain values. The example is the generation of a failure message: you do not want to lock the current formatting (spaces, timestamps), so you compose `containsString` on the critical information. If formatting matters, another test covers it.

Design observation, important: the effort to write precise assertions on text often suggests an intermediate object is missing — here an `InstrumentFailure`, a structured value carrying the relevant fields, converted to a string at the last moment, the conversion being tested in isolation.

### Precise Expectations (p. 277)

The same principle extends to expectations: each mock test specifies only the relevant details of the interactions between the tested object and its neighbors. The set of unit tests of an object describes its communication protocol with the rest of the system. jMock is presented as designed for this; the API sometimes requires more code than alternatives, but "the extra rigor keeps the tests clear" (p. 277).

#### Precise Parameter Matching (p. 277)

As much precision on arguments as on the return value. Two cases: accept any `RuntimeException` when the exact class does not matter; or a dedicated matcher, `sniperForItem(itemId)`, checking only the identifier of an `AuctionSniper` and ignoring the current price or last price — precisely so as not to make the test fragile. The same treatment applies to string inputs: an audit expectation composed of `containsString` on significant fragments.

#### Allowances and Expectations (p. 277-278)

jMock requires all expectations to be satisfied; allowances may or may not be satisfied. The distinction serves to highlight what matters: expectations describe interactions essential to the tested protocol; allowances support the tested interaction. They serve as stubs to bring the object into the desired state, or to ignore irrelevant interactions.

Two uses shown: `ignoring(auction)` to say you are not interested in messages sent to the auction (covered elsewhere); `allowing(sniperListener).sniperStateChanged(with(aSniperThatIs(BIDDING)))` to record what the Sniper announced, without requiring that the call occur. You can also attach action clauses (`will(returnValue(...))`) to stub a return.

Memorable rule: **Allow Queries; Expect Commands** (p. 278). A command is a call likely to have a side effect; the number of calls changes the system state. A query changes nothing and can be called zero, one, or several times. The benefit is decoupling: if the implementation adds a cache or changes algorithm, the test remains valid. Explicit exception: when testing a cache, you want to know exactly how many times the query is made.

jMock cardinalities go beyond `allowing()` and `oneOf()`: `atLeast(1).of(...)` says you care about the call but not the number. Appendix A lists the other clauses; the chapter does not inventory them.

#### Ignoring Irrelevant Objects (p. 279)

`ignoring()` simplifies the test by neutralizing irrelevant collaborators: no call is verified. jMock provides "zero" results for ignored methods that return a value: `false`, `0`, empty string, empty array, ignored mock for a mockable type, `null` otherwise.

The JPA example shows the scope: ignoring an `EntityManagerFactory` yields an ignored `EntityManager`, which yields an ignored `EntityTransaction` on which `commit()` and `rollback()` are ignored. A single clause disables the whole transaction and lets you focus on the domain.

Warning: "Like all 'power tools,' ignoring() should be used with care" (p. 279). A chain of ignored objects may signal that a new collaborator should be extracted; you must check that ignored features are tested elsewhere and that higher-level tests cover integration. In practice, `ignoring()` only appears once the basics are in place, in specialized tests.

#### Invocation Order (p. 280-282)

By default, jMock imposes no order: expectations need not follow the sequence of calls. "The less we say in the tests about the order of interactions, the more flexibility we have with the implementation" (p. 280). Secondary benefit: expectations can be grouped into helper methods for readability. A note corrects a received idea: strict "record/playback" frameworks have disappeared, but the belief persists.

**Only Enforce Invocation Order When It Matters.** When order is significant, explicit constraints are added, in minimal number: this avoids locking production and makes each constraint visible — "ordered constraints are so uncommon that each use stands out" (p. 280).

Two mechanisms: *sequences* (ordered list of invocations) and *state machines* (more sophisticated constraints). Sequences are simpler to understand, but their restrictiveness can make tests fragile if misused.

Canonical use case for sequences: confirming that an object notifies its neighbors in the right order. The `AuctionSearcher` example must call `searchMatched()` for each found auction then `searchFinished()`. The first test does not prevent it: the interface exists but its protocol is not described. Adding a `Sequence` and `inSequence(events)` makes the test fail if `searchFinished()` arrives too early.

With two auctions, the sequence also imposes the order of matches — which raises the question: is this over-constraining? Perhaps you only want "the right matches before closure". A named `States` (`searching`) allows relaxing: each match is expected `when(searching.isNot("finished"))`, and `searchFinished()` triggers `then(searching.is("finished"))`, which blocks any later match. The initial state is undefined (default). States and sequences combine if the protocol requires it; the book specifies this is rare, typically for external event streams whose protocol you do not control, and that it is always a sign you should split into simpler pieces.

**When Expectation Order Matters** (p. 282): the *declaration* order of expectations is sometimes significant, but not because it should reflect invocation order. Expectations are added to a list and invocations are matched by walking that list; if two expectations can match, the first declared wins. If this first is actually an allowance, the second will never see the call and the test will fail. It is a tool implementation trap, to know for diagnosis.

#### The Power of jMock States (p. 283)

`States` serves to model three types of participants:

- **the tested object**: the test listens to events emitted toward peers and uses them to trigger transitions and reject events that would violate the protocol. It is a *logical* representation of state (cf. "Representing Object State", p. 146), not of its internal structure — the goal is not to constrain the implementation.
- **a peer**: you can require it to be ready before receiving results, with a `States` `listenerState` and a `when(listenerState.is("ready"))`.
- **the test itself**: for example ignore some interactions during the setup phase, with `ignoring(auction); when(testState.isNot("running"))` then `testState.become("running")` before the active expectations.

#### Even More Liberal Expectations (p. 283)

jMock exposes extension points for arbitrary expectations: accept any getter (`method(startsWith("get")).withNoArguments()`), or a call to one of a set of objects (`oneOf(anyOf(same(o1), same(o2), same(o3)))`). The comment is unambiguous: you move from a statically typed world to a dynamic one, with the associated power and risk. They are "our strongest 'power tool' features", to be used with care.

### "Guinea Pig" Objects (p. 284-285)

Context: in the ports and adapters architecture (p. 47), adapters project application domain objects onto technical infrastructure. Most are generic — often by reflection — hence applicable to any type, which allows changing the domain model without touching the mapping.

Natural temptation: test the adapter with application domain types. That is induced coupling: the test links the application domain and the adapter domain, and falsely breaks when the application model changes. Example: `XmlMarshallerTest` round-trips `AuctionClosedEvent`, a type really sent in production. The day the system stops sending that event and you want to delete the class, refactoring fails: the class is still used by the test, for the wrong reasons.

The second problem is subtler and more serious: the coupling prevents seeing that the test's assumptions have become false. The same test checked transient and non-transient fields because `AuctionClosedEvent` contained both kinds. After removing transient fields from the application type, the corresponding tests are no longer meaningful — but they still pass. "Nothing is alerting us that we have tests that have stopped working" (p. 284).

Solution: types dedicated to testing, explicit about the characteristics they represent, with no link to the real system. `MarshalledObject` carries a private field, a public final field, a primitive field; `WithTransient` inherits from it and adds a transient field. These classes are "guinea pigs": they make it possible to exercise the marshaller exhaustively before letting it loose on the production model. They also improve readability, because class and field names are Self-Describing Values (p. 269) saying their role.

A typographical error appears in the final listing (the declared type of `unmarshalled` remains `AuctionClosedEvent` while the original is a `WithTransient`): it is not flagged in the text and does not affect the argument.

## What the book asserts without proving

- **The difficult-test → bad-design causality.** The book asserts it as accumulated experience ("our experience"), with examples chosen to illustrate, never measurement. The real counterexample — an intrinsically complex domain, or a non-negotiable external dependency — is handled by the "break glass" clause rather than analyzed.
- **The superiority of the builder over the object mother.** The argument is qualitative: variation, duplication, shattering into fine methods. No quantified comparison, no case where the object mother would remain preferable is examined.
- **The maintenance cost of badly written tests.** The jMock list anecdote (500-line classes, massive refactorings) is an unverifiable testimony, not a study.
- **The value of tested Support logging.** The claim "support logging is part of the user interface" is a design decision presented as a fact, with strong methodological consequences (test it, type it per object). The case where report volume would make a support object unmanageable is not discussed.
- **The general benefits of readability.** The argument is economic and plausible (reading time), but no data is produced; the link between readability and team velocity remains an inference.
- **Dependency-breaking tools as a waste of feedback.** The judgment "waste a valuable source of feedback" is categorical, without examining cases where the tool allows testing unmodifiable legacy — yet admitted elsewhere as legitimate.
- **The effectiveness of TestDox names on understanding.** The claim that sentence-names force thinking in terms of behavior is a pedagogical thesis, supported by an anecdote of rereading generated documentation.
- **The diagnostic superiority of `States` over `Sequence`.** Presented as a balance between constraint and flexibility, without an objective "over-constraint" criterion: it is a design judgment.
- **The exhaustiveness of guinea pig objects.** The book says they make it possible to exercise the marshaller "exhaustively", but exhaustiveness depends on the hand-written types; nothing guarantees coverage of all reflection cases.
- **The communicational value of tests with non-technicians.** Nuanced by "if they're willing to ignore the obscure punctuation", hence already tempered by the authors themselves.

## What an agent can conclude, and what it cannot

### What an agent can conclude

- **A test hard to write is an exploitable design signal.** Faced with a test requiring impossible mocks, magic, or a huge fixture, the first action is to examine the dependency (global? implicit? misplaced?) before adding a tool. It is a heuristic applicable as is in code review.
- **Test smells have named, converging countermeasures.** Global singleton → inject an abstraction (`Clock`); mocked concrete class → extract and name an interface; bloated constructor → look for co-used or same-lifetime arguments and extract a concept; too many expectations → distinguish allowances and expectations. Each countermeasure also produces a naming gain.
- **The canonical Setup / Execute / Verify / Teardown structure is a mechanizable review criterion.** A test that does not fit it without effort signals a code or idea problem, not a style problem.
- **Readability has concrete rules:** feature-oriented sentence-name, one coherent feature per test (not one assertion), no unasserted exception capture, no unnamed literal, shared structure but not to the point of obscuring the flow.
- **Diagnostics are designed.** Assertion message naming what is asserted, composed matchers, self-descriptive values, implausible values, named tracer objects, explicit `assertIsSatisfied()` when expectations and assertions coexist. The four-step cycle (fail, report, pass, refactor) is directly transposable into a checklist.
- **Flexibility boils down to "specify precisely, and no more".** This breaks down into three moves: test information and not its representation (`NO_CUSTOMER_FOUND` constant), assert only what the inputs determine, impose invocation order only when significant.
- **Test data builders are preferable to fixed factories as soon as there is variation.** The key mechanism is *safe default + targeted override*, and passing the builder (not its arguments) to helper methods. The shared-mutation trap between two `build()` calls is documented, with three remedies.
- **Coupling tests to production types can make tests silently obsolete**, not just fragile. It is a strong argument for test-dedicated types when the tested unit is generic.

### What an agent cannot conclude

- **That an "ugly" test proves bad design.** The book itself reserves cases (legacy, third party, complex domain) and speaks of compromises. An agent cannot deduce from a painful test that production must be refactored: it can only propose the hypothesis and have it validated.
- **That there is a quantitative threshold.** "More than a few expectations", "a handful of assertions", "not 1000 lines": these are rhetorical orders of magnitude, not measurable rules. No figure should be presented as normative in the book's name.
- **That the "Allow Queries; Expect Commands" rule is universal.** It is explicitly relative (the cache test is the given exception) and formulated as an aid, not a law.
- **That mock tools are interchangeable.** All described mechanics (allowances, `ignoring()`, cardinalities, `Sequence`, `States`, `assertIsSatisfied()`, mandatory mock names, "zero" values) are jMock features. The book does not claim they exist elsewhere; an agent must present them as jMock-specific.
- **That guinea pig objects guarantee coverage.** They guarantee independence from the application domain; they do not guarantee that all cases of the generic mechanism are exercised.
- **That builders are always the right answer.** The book recommends them for values with complex setup and data structures; it does not address cases where construction itself is the test subject, nor the maintenance costs of a builder hierarchy.
- **That the naming style is transposable as is.** The TestDox convention relies on Java reflection and camel case; the book does not discuss languages where test names are strings or constrained identifiers.
- **That the code examples are exact.** Several listings contain artifacts (`fromCustomer` method used where the builder declares `withCustomer`, unbalanced braces, wrong type in the marshaller test). These are editing errors, not prescriptions; an agent must not turn them into APIs.
- **What the book does not say about measurement.** No metric is proposed to evaluate the readability, flexibility, or diagnostic quality of a test suite. An agent wanting to instrument these properties will have to leave the text.
