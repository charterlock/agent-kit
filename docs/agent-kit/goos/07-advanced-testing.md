# Persistence, threads, and asynchrony — chapters 25-27

Part Five of *Growing Object-Oriented Software* deals with what Freeman and Pryce call the topics that "regularly cause teams to struggle with test-driven development" (p. 287). Their common point, they write, is that they "cross the boundary between feature-level and system-level design": for multithreading, you must test both the behavior running in a thread and the way threads interact. Hence the diagnosis structuring the three chapters: "such code is difficult to test when we're not clear about which aspect we're addressing. Lumping everything together produces tests that are confusing, brittle, and sometimes misleading" (p. 287). The answer is the same everywhere — split the problem in two, test each half with a suitable setup, then check the assembly. Chapter 25 splits persistence and business logic; chapter 26 splits feature and concurrency policy; chapter 27 splits triggering an asynchronous activity and observing its effect.

## Landmarks

| Pages | Content |
|---|---|
| 287 | Opening of Part V; feature-level / system-level boundary |
| 289-291 | Opening of ch. 25; what an ORM hides; isolating persistent state; `DatabaseCleaner` |
| 292-294 | Explicit transactional boundaries; TRANSACTOR; "container-managed" transactions |
| 294-297 | Testing an object that persists; `CustomerBase`; matchers; naming types |
| 297-300 | Testing that an object *can* be persisted; ROUND-TRIP; reflection; related entities |
| 300 | Cost of database tests; unit / integration / end-to-end chain |
| 301-302 | Opening of ch. 26; imposed concurrency frameworks; synchronization responsibilities |
| 302-305 | Separating feature and policy; `Executor`; `DeterministicExecutor` |
| 306 | Testing synchronization; observable invariants; "Safety First" |
| 307-310 | Stress test of `AuctionSearch`; making it fail; two fixes |
| 311-314 | Passive objects; `MultithreadedStressTester`; limits of stress tests |
| 315-318 | Opening of ch. 27; synchronous vs asynchronous; sample or listen; flicker |
| 318-322 | `NotificationTrace`, `Poller`, `Probe`, `Timeout`; `assertEventually` |
| 322-325 | Runaway tests; return to the same state; lost updates |
| 325-327 | Action with no effect; synchronization vs assertion; externalized event sources |

Pages 288 and 328 are blank. Figures 27.1 to 27.3 (p. 323-324) are present only through their captions; the text does not describe them enough to reconstruct them, and nothing here claims otherwise. Java listings are abundant but extraction is locally faulty: the interface declares `customersWithExpiredCreditCardsAt(Date)` (p. 294) while the test calls `customersWithExpiredCreditCardsAsOf(date)` (p. 295); the name `auctionSearchFinshed` appears without an `i` in the comment on page 310; `MultiThreadedStressTester` and `MultithreadedStressTester` coexist (p. 311). None of these discrepancies changes the argument, but they forbid copying the code as is as a compilation reference.

---

## Chapter 25 — Testing Persistence (p. 289-300)

### 25.1 What an ORM shifts into the test (p. 289)

The chapter starts from the principle already set in chapter 8: when an abstraction is defined over a third-party API, you can test that it behaves as expected once integrated, but you can no longer use it to receive feedback on its design. An ORM is the textbook case: "ORM hides a lot of sophisticated functionality behind a simple API" (p. 289). The list of what must then be checked is long and heterogeneous — correct queries, correctly configured mappings, compatible SQL dialect, updates and deletions compatible with integrity constraints, correct interaction with the transaction manager, rapid release of external resources, driver bugs worked around.

To this technical difficulty is added a **test quality** difficulty: "There are components running in the background that the test must set up correctly. Those components have persistent state that could make tests interfere with each other" (p. 289). More effort is therefore needed to keep tests readable and to produce diagnostics saying in which component and why the test failed. The whole chapter addresses this additional complexity.

The running scenario is an *auction sniping* service: a client connects to several auction sites, has one or more payment methods (credit card or online "PayMate" service), a contact address, and a billing address for the card. The corresponding persistent entities are given only by a figure (25.1, p. 290), without a field list: the text specifies only that it "only includes the fields that show what the purpose of the entity is".

### 25.2 Isolating tests that touch persistent state (p. 290-291)

The starting observation is a tooling asymmetry: "Since persistent data hangs around from one test to the next, we have to take extra care to ensure that persistence tests are isolated from one another. JUnit cannot do this for us, so the test fixture must ensure that the test starts with its persistent resources in a known state" (p. 290). Concretely, for a database: delete rows from tables before the test. But the operation depends on integrity constraints — a strict order may be needed, and cascading deletions may clean several tables at once.

The placement rule is clear and counterintuitive: **clean at the beginning, not at the end**. "Each test should initialize the persistent store to a known state when it starts" (p. 291). The benefit is twofold. A test run in isolation leaves behind the data that caused the failure, which helps diagnosis; run in a suite, the next test cleans first, so isolation holds anyway. The book compares this choice to the "Recording the Failure" technique (p. 221), where the log was cleared before starting the application.

Knowledge about cleanup order is knowledge that expires with the schema: "The order in which tables must be cleaned up should be captured in one place because it must be kept up-to-date as the database schema evolves" (p. 291). Hence extraction into a subordinate object, `DatabaseCleaner`, built on an `EntityManager`, which opens a transaction, loops over an `ENTITY_TYPES` array in the desired order, executes one `delete from` per type, and commits. The array is the only copy of the order; it is called from a `@Before` method of the test.

The book does not say how to guarantee that this array remains complete. It is a hand-maintained list, and a forgotten entity will produce silent contamination — exactly the kind of defect the chapter seeks to make visible. The point is taken up below, in the section on unproven claims.

### 25.3 Making transactional boundaries explicit (p. 292-293)

The widespread technique consists in running each test in a transaction rolled back at the end: persistent state is identical before and after. The book sets it aside for three reasons, the first being the strongest:

> "The problem with this technique is that it doesn't test what happens on commit, which is a significant event." (p. 292)

The commit is the moment when the ORM flushes to the database the state of the objects it manages in memory and when the database checks its integrity constraints. "A test that never commits does not fully exercise how the code under test interacts with the database" (p. 292). Add the impossibility of testing interactions between distinct transactions and the loss of data useful for diagnosis.

The prescription is therefore: "Tests should explicitly delineate transactions", and boundaries must **stand out on reading**. The setup is the TRANSACTOR, a subordinate object that executes a unit of work in a transaction. `UnitOfWork` is an interface with one method `work()`; `JPATransactor.perform(UnitOfWork)` opens the transaction, executes, commits, and rolls back on exception. The calling code passes an anonymous class, which makes the work visible at the call site.

A detail of the listing deserves flagging because the book does not comment on it: the `catch (PersistenceException e) { throw e; }` precedes the `catch (Exception e)` which calls `rollback()`. A `PersistenceException` is therefore relayed **without explicit rollback** in this transactor. One may assume the JPA provider has already marked the transaction as *rollback-only*, but the text does not say so and does not justify it.

The pattern is claimed beyond tests: "This pattern is so useful that we regularly use it in our production code as well" (p. 293).

### 25.4 The case of container-managed transactions (p. 293-294)

Predictable objection: many Java applications delegate transactional boundaries to the framework — Java EE, Spring — which opens the transaction on entering a component and commits or rolls it back depending on the request result. The book answers that the technique remains compatible: in application code, nothing marks the boundaries, but "The tests for those objects, however, need to manage transactions explicitly—which is what a transactor is for" (p. 294).

The validity condition is that the test transactor uses **the same transaction manager, configured the same way**, as the application. The argument is then normative more than empirical: "It should make no difference whether a transaction is controlled by a block wrapped around our code by the framework, or by a transactor in our tests. But if we've made a mistake and it does make a difference, our end-to-end tests should catch such failures by exercising the application code in the container" (p. 294). In other words, equivalence is postulated, and the net is elsewhere.

### 25.5 Testing an object that persists (p. 294-296)

The domain exposes `CustomerBase`, with `addCustomer(Customer)` and a search for customers whose card is about to expire. For code that *consumes* this interface, you can mock it. But the implementation `PersistentCustomerBase`, backed by JPA, must be tested for itself: "that the queries it makes and the object/relational mappings are correct" (p. 294).

The test proceeds through two helpers, each encapsulating a transaction: `addCustomers(...)` for the initial state, `assertCustomersExpiringOn(...)` for the query and assertion. Customers are built by test BUILDERS, with four dates around a deadline: January 1, June 5, exactly June 6 (the deadline), and June 7. The "exactly at the deadline" case is the one distinguishing `<` from `<=`: the implementation uses `d.expiryDate < :deadline`, and the test expects only two results, which pins the boundary.

Customer names are self-descriptive — "Alice (Expired)", "Bob (Expired)", "Carol (Valid)", "Dave (Valid)" — precisely so that the failure report is readable. The alternative, says the book, would have been to make the assertion bear on the persistence identifier assigned by JPA; that is more complex (the identifier is not exposed on `Customer`) and less telling.

Two method remarks, important for an agent reading this chapter as a recipe:

- `addCustomer()` is not tested in isolation. The test uses it to set up the database, and it is the **relationship** between the addition and the subsequent query that is checked: "what we actually care about is the relationship between the result of calling addCustomer() and subsequent queries, so we probably won't test addCustomer() independently" (p. 296). And if an effect of `addCustomer()` were visible through no system feature, you would have to "ask some hard questions about its purpose before writing a special test query to cover it" (p. 296).
- The separation is clear between what knows **what** to expect (the test body, which builds a Hamcrest matcher) and what knows **how** to query (the reusable helper). This is what the book calls "Better Test Structure with Matchers": `containsInAnyOrder(...)` composes sub-matchers, `customerNamed(...)` is a home-made matcher, and the final assertion reads like a sentence.

The passing implementation fits in two methods and four useful lines. The book warns against the temptation to find it trivial: it "relies on a lot of XML configuration that we haven't included and on a third-party framework that implements the EntityManager's simple API" (p. 297). The difficulty has been moved into configuration, hence into the tests.

### 25.6 Why neither "Repository" nor "DAO" (p. 297)

The `CustomerBase` / `PersistentCustomerBase` pair *is* a REPOSITORY / DATA ACCESS OBJECT, but the book refuses the three names in code, for three distinct reasons:

1. "Using such terms leaks knowledge about the underlying technology layers (persistence) into the application domain, and so breaks the 'ports and adapters' architecture" (p. 297). Objects using `CustomerBase` are indifferent to persistence; so are `Customer`s — a program must be able to create and use a `Customer` without a database. Only `PersistentCustomerBase` knows the mapping.
2. "We prefer not to name classes or interfaces after patterns": what matters is the relationship to other classes, not the pattern. If the implementation changes mechanism, the name becomes a lie.
3. Avoid generic words — "data", "object", "access" — and name a domain concept or a way of linking domain and technique.

It is a naming rule checkable in review, and an architectural thesis: the type name is where ignorance of the technical layer leaks.

### 25.7 Testing that an object *can* be persisted (p. 297-299)

A failure of `PersistentCustomerBaseTest` is hard to localize: "A test failure could be caused by a defect in a query, the mapping of the Customer class, the mapping of any of the classes that it uses, the configuration of the ORM, invalid database connection parameters, or a misconfiguration of the database itself" (p. 297). Hence an additional test, of finer granularity, whose only role is to reduce the space of possible causes:

> "A useful test is to 'round-trip' instances of all persistent entity types through the database to check that the mappings are configured correctly for each class." (p. 297)

The ROUND-TRIP is presented as a generic pattern, valid for any reflective translation of objects to another form — serialization, XML mapping, ORM: "The mapping can be defined by compact, declarative code or configuration, but misconfiguration creates defects that are difficult to diagnose" (p. 298).

The test `roundTripsPersistentObjects` loops over a list of BUILDERS, one per entity type. For each: build and persist in a transaction (`persistedObjectFrom`), then reload and compare in **another** transaction (`assertReloadsWithSameStateAs`). The separation between the two transactions is not cosmetic: it is what guarantees that reloading goes through the database and not through state already loaded in memory. The failure is wrapped to name the faulty type: `"could not round-trip " + typeNameFor(builder)`, where `typeNameFor` strips the `Builder` suffix from the class name.

The comparison itself is doubly indirect: the identifier is extracted by reflection, `entityManager.find(type, id)` reloads a copy, and a home-made matcher `hasSamePersistentFieldsAs` compares persistent fields by reflection. The book explicitly justifies this breach of "test through the public API":

> "We're using these round-trip tests to test-drive the configuration of the ORM, as it maps our objects into the database. We're not test-driving the design of the objects themselves." (p. 299)

The argument is that the ORM itself uses reflection to save and reload this state; the test therefore uses the same technique as the tested code to verify its behavior. That is consistent, but it also means the test does not check a *behavior*: it checks a **configuration**, and it is as fragile as the configuration it covers.

### 25.8 Related entities and decorated builders (p. 299-300)

The builder list becomes more complicated as soon as there are relationships and saving is not cascading. The case given is reference data: the system knows a limited number of auction sites; a `Customer` has `AuctionSiteCredentials` pointing to these sites. Saving the customer saves its credentials, but not the referenced sites, which must already exist. And if the identifier is associated with a missing site, the integrity constraint is violated.

The solution is a DECORATOR on the builder: `persisted(new AuctionSiteBuilder())` returns a builder that builds then immediately persists the entity, before it is associated. Direct consequence on the list's contract: the builder must be called **within a transaction**, since some linked builders execute operations requiring an active transaction. The book notes this coupling without deploring it — it is the price of builders that can create a valid graph of entities.

The persistence test has therefore become, in practice, a test of **schema and mapping**: each builder is a case, each type is covered, and a failure points to a type. It is a real maintenance investment, which the book accepts for the diagnostic benefit.

### 25.9 The cost of database tests (p. 300)

The section title is a concession: "But Database Tests Are S-l-o-w!". Tests running against realistic infrastructure are much slower than all-in-memory tests. The answer is not to give up, but to **stratify**:

1. very fast in-memory unit tests, over a clean interface defined in domain terms, with a mocked persistence implementation — the book refers to "Only Mock Types That You Own" (p. 69);
2. slower integration tests, which leave the process, generally through third-party APIs, and depend on external service configuration (databases, brokers);
3. end-to-end tests against a packaged and deployed system in a production-like environment.

"This lets us organize our tests into a chain of phases" (p. 300): fast feedback if application logic breaks, incremental feedback on integration at increasingly coarse granularities. The chapter gives no duration or proportion measurement between stages; it gives an ordering criterion, not a budget.

---

## Chapter 26 — Unit Testing and Threads (p. 301-314)

### 26.1 Why concurrency resists TDD (p. 301-302)

Conan Doyle's epigraph — "It is decreed by a merciful Nature that the human brain cannot think of two things simultaneously" — announces the thesis: the problem is not only the code, it is what the tester is asked to hold in mind at the same time. The observation is uncompromising: "Unit tests cannot give you as much confidence in system quality because concurrency and synchronization are system-wide concerns" (p. 301). Three symptoms: synchronization must succeed *within* the system **and** between the test and the system; failures are hard to diagnose; "exceptions may be swallowed by background threads or tests may just time out with no clear explanation" (p. 301).

Hence a prescription of architectural order, made before the code: "it's worth thinking about the system's concurrency architecture ahead of time. You don't need to design it in great detail, just decide on a broad-brush architecture and principles by which the system will cope with concurrency" (p. 301). The book observes that this architecture is most often **prescribed by the framework**:

| Framework | Imposed policy | Consequence for the code |
|---|---|---|
| Swing | one event dispatch thread | a long handler freezes the interface; long processing must spawn *worker threads*, which must resynchronize with the EDT to update the UI |
| Servlet container | a thread pool | several threads active simultaneously in the same servlet instance |
| Java EE | the container manages everything | only one thread enters a component at a time; a component does not create its own threads |
| Smack (Auction Sniper) | a daemon thread for XMPP | messages arrive on a single thread; the application must synchronize Smack and Swing so as not to corrupt the UI |

When designing from scratch, the book mentions formal modeling tools — deadlock, livelock, starvation — and refers to Magee, *Concurrency: State Models & Java Programs*, and the LTSA tool. But modeling does not bridge the gap between design and implementation: "Even with a proven design, however, we have to cross the chasm between design and implementation" (p. 302). Hence the distribution of roles: "Once we've designed how the system will manage concurrency, we can test-drive the objects that will fit into that architecture. Unit tests give us confidence that an object performs its synchronization responsibilities [...] Coarser-grained tests, such as system tests, give us confidence that the entire system manages concurrency correctly" (p. 302).

### 26.2 Separating feature and concurrency policy (p. 302-303)

The problem is posed in terms of **diagnosis**, not elegance. An object mixing the two concerns makes each failure ambiguous: is it logic or synchronization? And the test itself must synchronize with background threads, lest assertions be premature or surviving threads pollute subsequent tests. "Worse, in the presence of threads, unit tests do not usually report failures well" (p. 302).

The example is a concurrent auction search. `AuctionSearch` sends keywords to each `AuctionHouse` and announces results to an `AuctionSearchConsumer`. If the object creates its own threads, "we will have to implement the searching and notification functionality and the synchronization at the same time" (p. 303) — and, in case of failure, untangle the two.

The design decision is injecting a **TASK RUNNER**, with a formula worth retaining: "We want to separate the logic that splits a request into multiple tasks from the technical details of how those tasks are executed concurrently" (p. 303). In tests, a runner is injected that executes tasks directly; in production, a runner that creates threads.

### 26.3 The EXECUTOR and the DETERMINISTIC EXECUTOR (p. 303-305)

The interface chosen is the JDK's, `java.util.concurrent.Executor`, with one method `execute(Runnable)`. For the test, tasks must execute **on the test thread**, after the call returns. The book sets aside the jMock mock with a custom action — "that sounds too complicated" — in favor of a small class, `DeterministicExecutor`, provided by jMock, which queues tasks and executes them on demand.

The test `searchesAllAuctionHouses` reads in three beats:

1. the `StubAuctionHouse`s are configured to return known results on the keywords;
2. expectations on the `consumer` mock are set with a jMock **state machine**: the two result notifications, in any order, only while the `searching` state is not `done`, then exactly one finish notification, which transitions to `done`;
3. `search.search(keywords)` fills the queue, then `executor.runUntilIdle()` drains it — so everything runs on the test thread.

The benefit is stated plainly: "The tasks run on the test thread, so any assertion failures will be caught and reported by JUnit, and we don't have to worry about synchronizing the test thread with background threads" (p. 304). The `searching` state is not decorative: it encodes the partial **order** ("the results, then the finish") without imposing an order between results, which is exactly the functional invariant.

The book also notes a stub rather than mock choice: a hand-written `StubAuctionHouse`, not a jMock `allowance`, to "reduce the 'noise' in the failure reports" (p. 303). This detail returns later, when failure reports become the main diagnostic tool.

The initial implementation counts ongoing searches in an `int runningSearchCount`, incremented before submitting the task, decremented at the end, decrementing to zero triggering the finish notification. The book immediately flags that it is **unsafe**: "Different threads may overwrite each other when they decrement the field" (p. 305). But it emphasizes two gains already acquired: the feature is testable without thread noise, and "the object's API no longer hides its concurrency policy" (p. 305).

This is where the architectural argument crystallizes: "Concurrency is a system-wide concern that should be controlled outside the objects that need to run concurrent tasks" (p. 305). By injecting an `Executor` into the constructor, you apply the *context independence* principle: the application can adapt the object to its thread policy — for example a bounded pool — without touching the implementation.

### 26.4 How to test synchronization (p. 306)

Moving from functional to synchronized changes the nature of things: you can no longer write a deterministic test. "Without precise control over the thread scheduler, we can't guarantee that our tests will find synchronization errors. The best we can do is run the same code enough times on enough threads to give our tests a reasonable likelihood of detecting the errors" (p. 306). It is an admission of probability, not certainty, and it structures the whole section.

The method relies on a precise notion, distinguished from *design by contract* invariants (note 1, p. 306): **concurrency-observable invariants**, that is, aspects of observable behavior that do not depend on the number of calling threads. Their practical interest is that you can vary the number of threads without rewriting assertions. Hence a four-step procedure: state an observable invariant; write a stress test that exercises the object several times from several threads; **watch the test fail and tune it until it fails reliably on every run**; make it pass by adding synchronization.

The most counterintuitive point is there: a stress test that has never failed proves nothing. The book adds a variant practice, "Safety First": in real life, it often writes the functional test **and** the stress test before any code, checks that both fail, then makes both pass together — "This helps us avoid checking in code that passes its tests but contains concurrency errors" (p. 306).

### 26.5 The AuctionSearch stress test (p. 307-308)

The chosen invariant: "it notifies the consumer just once when the search has finished, no matter how many AuctionHouses it searches—that is, no matter how many threads its starts" (p. 307). Note the wording: the invariant bears on the number of notifications, not on order or content.

The setup: a real `ExecutorService` (`Executors.newCachedThreadPool()`, hence real background threads); a `Mockery` configured with a `Synchroniser` via `setThreadingPolicy`, because jMock is not thread-safe by default; "stress degree" constants at the head of the class — `NUMBER_OF_AUCTION_HOUSES = 4`, `NUMBER_OF_SEARCHES = 8` — to make the setting visible and modifiable; `@Test(timeout=500)` on the method, and an `@After` that does `shutdown()` then `awaitTermination(1, SECONDS)`.

The test body ignores result notifications — `ignoring(consumer).auctionSearchFound(...)` — because the object of the test is clean termination, not content. Then it repeats `completeASearch()` eight times. Each call resets the state machine to `in progress`, sets the expectation `exactly(1).of(consumer).auctionSearchFinished(); then(searching.is("done"))`, triggers the search, and **waits**: `synchroniser.waitUntil(searching.is("done"))`.

The book justifies using jMock for this test while relativizing it: "We don't always use jMock for stress tests because expectation failures interfere with the threads of the object under test. On the other hand, jMock reports the actual sequence of calls to its mock objects when there is a failure, which helps diagnose defects" (p. 307). It is an explicit compromise between disturbance and diagnosis.

### 26.6 Making the test fail, and reading the failure (p. 308-309)

The rule is stated as a methodological imperative:

> "It's important to watch a stress test fail. It's too easy to write a test that passes even though the tested object has a synchronization hole. So, we 'test the test' by making it fail before we've synchronized the code, and checking that we get the failure report we expected." (p. 308)

If the report is not the expected one, threads or iterations must be increased "until we can trust the test to reveal the error". Note 2 concedes that these parameters may differ depending on the environment — development or build — and that it "needs addressing" without the chapter addressing it.

The failure report actually obtained is reproduced (p. 309). It says `unexpected invocation: consumer.auctionSearchFinished()`, recalls the expectations (`allowed, already invoked 5 times` for results; two `expected once, already invoked 1 time` expectations for the end), the state (`searching is done`), then unfolds the actual sequence of calls. The conclusion is immediate: "This says that AuctionSearch has called auctionFinished() once too often" (p. 309). Such a report is possible only because the mock records and restores the sequence — hence the chapter's insistence on message quality.

### 26.7 Fixing twice (p. 309-310)

First fix, the one everyone tries: replace the `int` with an `AtomicInteger` and use `incrementAndGet()` / `decrementAndGet()`. The test **still fails**. This is the chapter's most instructive moment.

The diagnosis relies on a symptom reversal: before, the unsafe access made **lost updates** and produced *fewer* notifications than expected; now there are *too many*. So the counter is not the only problem. The remaining race is described precisely (p. 310): the main thread increments before creating each task thread; once it has started creating them, the scheduler can preempt it and let already-launched tasks execute. If they all finish before it resumes, they decrement down to zero and the last one emits the finish notification. When the main thread resumes, it launches the remaining searches, which will trigger a **second** notification.

The book's comment on this moment stands as a thesis of method:

> "This sort of error shows why we need to write stress tests, to make sure that we see them fail, and to understand the failure messages—it's also a good motivation for us to write comprehensible failure reports. This example also highlights the benefits of splitting tests of 'raw' functionality from threaded tests." (p. 310)

The fix consists in **setting the count to the expected number before launching anything**: `runningSearchCount.set(auctionHouses.size())` at the head of `search()`, and removing the increment in `startSearching()`. The invariant becomes true by construction: the counter no longer depends on the scheduling of creations.

The reusable pattern here is a pattern of **race at initialization**: count tasks *before* creating them, never as they are created. An agent rereading this passage should draw a review rule: look for any in-progress work counter whose increment is adjacent to task submission.

### 26.8 Stress-testing a passive object (p. 311-312)

`AuctionSearch` is active: it calls an executor. The more frequent case is the **passive** object: "Most objects that are concerned with threading, however, don't start threads themselves but have multiple threads 'pass through' them and alter their state" (p. 311). Servlets are the canonical example: they must support several threads on the same instance.

The correctness criterion is stated as an equivalence: "When all the threads have finished, the state of the object should be the same as if those calls had happened in sequence" (p. 311). It is the testable definition of linearizability, even if the word is not used.

The example is minimal: `AtomicBigCounter`, with a `BigInteger count`, a `count()` method, and an `inc()` method doing `count = count.add(BigInteger.ONE)`. Unsynchronized, it loses updates as soon as several threads call `inc()`. The test expects the final count to equal the number of calls — which is precisely the invariant "as if calls were sequential".

The thread mechanics are extracted into a subordinate object, `MultithreadedStressTester`, built with an iteration count (25,000 in the example), equipped with `stress(Runnable)`, `shutdown()`, and `totalActionCount()`. The test body fits in five lines and reads without noise: start, stop, compare. The book justifies the extraction by readability — "the mess of detail for launching and synchronizing threads would get in the way of understanding the intent" (p. 311).

The failure is reproduced: `Expected: <50000> got: <36933>` (p. 312). The exact number has no value in itself; what matters is that it is **lower** than the total, signature of a lost update. The fix is `synchronized` on `inc()` and `count()`.

### 26.9 Synchronizing the test thread with background threads (p. 312-313)

A test that launches threads can assert nothing before synchronizing its thread with them. The simplest solution is the fixed sleep — `Thread.sleep(250)` in a `waitForSearchToFinish()` method. The book tolerates then sets it aside: "This works for occasional use—a sub-second delay in a few tests won't be noticeable—but it doesn't scale" (p. 312). Two objections, of a different nature:

1. **Accumulation**: as delay tests multiply, the suite slows to the point of becoming a nuisance. Hence the standard: "We must be able to run all the unit tests so quickly as to not even think about whether we should" (p. 312).
2. **Portability**: a delay calibrated for a slow machine slows everything else down, and a new environment requires a new setting.

The alternative shown is jMock's `Synchroniser`, which waits on a state machine: `waitUntil(searching.is("finished"))` or `waitUntil(searching.isNot("in progress"))`. Two properties to retain: these methods **block indefinitely** if the condition never arrives, hence the obligation of a test timeout, `@Test(timeout=500)`; and the implementation relies on Java monitors, so a successful test proceeds immediately — "A test will run as fast as possible if successful [...] and only wait the entire 500 ms for failures. So, most of the time, the synchronization will not slow down the test suite" (p. 313).

The book mentions that an equivalent utility can be written if you do not use jMock, and refers to chapter 27 for other techniques.

### 26.10 The limits of unit stress tests (p. 313-314)

The section is an exercise in honesty, and it is probably what an agent should retain most firmly.

**What the split brings.** A separate test set for synchronization localizes the defect. Debugger diagnosis is explicitly disqualified: "It is very difficult to diagnose race conditions with a debugger, as stepping through code (or even adding print statements) will alter the thread scheduling that's causing the clash" (p. 313) — these are *Heisenbugs*. If a stress test breaks while functional tests pass, you know logic is intact and synchronization has been breached; and vice versa.

**What it cannot bring.** "Obviously, stress tests offer only a degree of reassurance that code is thread-safe, not a guarantee" (p. 313). The reasons are cumulative: scheduling differences between operating systems, between versions of the same system, between processor combinations; presence of other processes on the machine that disturb scheduling during the test. The only answer is processual: run tests often, in a range of environments — locally before commit, on several build servers after commit — and tune work volume and thread count to an "enough" reliability, which the book specifies is "an engineering decision for the team" (p. 313).

**The net.** The book accepts a "belt and braces" approach (p. 313) in four stages: unit stress tests to synchronize and localize; end-to-end tests to check that synchronization policies integrate at system scale; formal modeling (LTSA) when the architecture is not imposed by a framework; static analysis in the build, with Findbugs as an example. No stage is presented as sufficient, and the chapter explicitly refers to the next one for the higher scale: code spread over several processes, impossibility of controlling thread creation by an executor, synchronization events difficult to detect, errors swallowed before being reported (p. 314).

---

## Chapter 27 — Testing Asynchronous Code (p. 315-327)

### 27.1 The problem: control returns too early (p. 315-316)

The decisive difference from an ordinary test is stated in one sentence: "control returns to the test before the tested activity is complete—returning from the call to the target code does not mean that it's ready to be checked" (p. 315).

The contrast is given by two tests. The first is synchronous: adding the same string twice to a `HashSet` and checking that the size is 1 really tests uniqueness, because `add()` has finished its work on return. The second is asynchronous: send a purchase then a sale of the same security on the same day, and check that the net position is zero. The message is transmitted and processed concurrently with the test, so the assertion can happen after both messages (the test passes correctly), after only one (it fails wrongly), or before both — and then "passing, but testing nothing at all" (p. 316). The formula is the heart of the chapter: a badly synchronized asynchronous test is not only unstable, it can be **green and empty**.

The book adds that test frameworks offer little help: "They mostly assume that the tests run in a single thread of control, leaving the programmer to build the scaffolding needed to test concurrent behavior" (p. 316). Hence the chapter's aim: practices for reliable and responsive tests.

### 27.2 Sampling or listening (p. 316-317)

The founding principle is twofold, and the second member is most often forgotten:

> "An asynchronous test must wait for success and use timeouts to detect failure. This implies that every tested activity must have an observable effect" (p. 316).

Corollary: "If an activity has no observable effect, there is nothing the test can wait for, and therefore no way for the test to synchronize with the system it is testing" (p. 316). It is a testability criterion reaching back to design: an activity with no observable effect is not asynchronously testable, period.

Two ways to observe: **sample** the observable state, or **listen** to emitted events. "Sampling is often the only option because many systems don't send any monitoring events" (p. 316), but the two frequently combine on both ends of the same system. The example is Auction Sniper: end-to-end tests sample the interface via WindowLicker, but listen to chat events in the fake auction server.

### 27.3 Flickering tests (p. 317)

Placed before the implementation of the two strategies, this warning is a cultural as much as a technical argument. A test flickers if its timeout is too close to normal execution time, or if it does not synchronize properly. On a small system, this may seem tolerable; it is not, for three reasons: as the suite grows, it becomes increasingly difficult to get a run with no flicker at all; "Flickering tests can mask real defects" (p. 317), because if the system sometimes fails, the tests that detect it **correctly** look like unstable tests and an intermittent failure detected by a reliable test ends up ignored; finally, "Allowing flickering tests is bad for the team. It breaks the culture of quality where things should 'just work', and even a few flickering tests can make a team stop paying attention to broken builds" (p. 317).

The conclusion is nuanced but firm: a compromise is sometimes necessary, "but this should be done reluctantly and include a plan for when it will be fixed" (p. 317).

### 27.4 Succeeding fast (p. 317-318)

Fixed sleep is set aside for the same reason as in chapter 26, with a formulation that fixes the golden rule: "We know we'll have to wait for failing tests to time out, but succeeding tests should be able to finish as soon as there's a response from the code" (p. 317).

Hence the comparison of the two observation strategies, which is the chapter's table to retain:

| | Listen (notifications) | Sample (polling) |
|---|---|---|
| Mechanism | the test thread blocks on a monitor until notification or timeout | repeated calls to a probe, with a short delay between samples |
| Latency on success | immediate on signal | up to one polling interval |
| Cost | almost none | load imposed on the system, proportional to frequency |
| Main risk | notification arriving before waiting (race) | lost update, missed intermediate state |
| Availability | requires the system to emit events | works on any observable state |

The book decides: "Of the two observation strategies we outlined in the previous section, listening for events is the quickest" (p. 317). But it adds the flip side: polling frequency "has to be tuned to the system under test, to balance the need for a fast response against the load it imposes" and, "In the worst case, fast polling might slow the system enough to make the tests unreliable" (p. 317) — the remedy producing the disease.

### 27.5 A single place for timeouts (p. 318)

Both strategies need a timeout to detect failure. The setting is a compromise: too short, tests become unstable; too long, failures cost dearly. This compromise varies by environment and changes as the system grows. Hence: "When the timeout duration is defined in one place, it's easy to find and change" (p. 318). A single parameter, findable, that the team adjusts.

The justification for the split is twofold, and it directly targets hand-written tests:

> "Scattering ad hoc sleeps and timeouts throughout the tests makes them difficult to understand, because it leaves too much implementation detail in the tests themselves." (p. 318)

And: "Synchronization and assertion is just the sort of behavior that's suitable for factoring out into subordinate objects [...] It's also just the sort of tricky code that we want to get right once and not have to change again" (p. 318). It is the same move as the transactor in chapter 25 and the stress tester in chapter 26: extract a subordinate object, once, well.

### 27.6 Listening: NotificationTrace (p. 318-320)

An assertion per event blocks on a monitor until notification or timeout; on waking, it checks whether the expected event arrived, otherwise it blocks again. If the timeout expires, it fails.

`NotificationTrace<T>` stores notifications in a `trace` list, protected by a `traceLock`. Only two methods count: `append(T)`, called from a worker thread, adds the notification then `notifyAll()` on the lock; `containsNotification(Matcher<? super T>)`, called from the test thread, searches already received notifications, and if none matches, waits then rechecks until timeout — which produces an `AssertionError` whose description includes the matcher and **all received notifications**.

Two details carry the essence of the design. First, the list is kept and not merely consumed, for two explicit reasons (note 1, p. 319): to allow other queries on the history, and to include received messages in the failure message — the same diagnostic concern as throughout the book. Second, the class avoids a precise race: "it does avoid a possible race condition where a background thread delivers a notification before the test thread has started waiting" (p. 320); the history is consulted *before* waiting, so an event that already arrived is not lost.

`NotificationStream` is the nested subclass that materializes the cursor: a `next` index, a `hasMatched()` method that advances while the index is in the list and stops at the first element satisfying the matcher. The list can grow between two calls; the search resumes where it stopped. The book notes the alternative — search only in messages received since the previous call — and decides by context: "What is appropriate depends on the context of the test" (p. 320).

Usage reads: `trace.containsNotification(startsWith("WANTED"))` waits for a notification starting with `WANTED`.

### 27.7 Sampling: Poller, Probe, Timeout (p. 320-322)

Polling is decomposed into two responsibilities, and this is what makes the setup reusable: "There are two aspects to the process of sampling: polling the system and failure reporting, and probing the system for a given state. Separating the two helps us think clearly about the behavior, and different tests can reuse the polling with different probes" (p. 320).

The `Probe` interface has three methods: `sample()` takes a snapshot of the state that interests the test; `isSatisfied()` says whether that snapshot satisfies the criterion; `describeFailureTo(Description)` produces the failure message. A design tolerance is explicitly allowed: `isSatisfied()` may be called **before** `sample()` — which simplifies the poller loop.

`Poller` holds a timeout and a polling delay. Its loop is of instructive simplicity: while `!probe.isSatisfied()`, if the timeout is exceeded, throw an `AssertionError` described by the probe; otherwise sleep `pollDelayMillis` and call `sample()`. In other words, **synchronization with the system is delegated to the probe**; the book notes that a more sophisticated version could hoist it into the poller to share it across probes.

Usage is wrapped in an expressive assertion: `assertEventually(fileLength("data.txt", is(greaterThan(2000))))`, with `assertEventually(Probe)` building a `new Poller(1000L, 100L)`. The `fileLength` probe memorizes the last observed length and restores it in the failure message — "length was ..." — which is exactly the announced benefit: keeping the sample makes it possible to say *what was seen* when the criterion was not satisfied.

`Timeout` is the class shared by both setups: it fixes an `endTime` at construction, exposes `hasTimedOut()` and `waitOn(lock)`, which waits only the remaining time if positive. It is the kind of "write once" code spoken of in section 27.5.

### 27.8 Re-equipping the test, then runaway tests (p. 322-323)

The purchase/sale test is rewritten: `holdingOfStock(...)` no longer returns a value to compare but a `Probe`, and the assertion becomes `assertEventually(holdingOfStock("A", tradeDate, equalTo(0)))`. The test structure does not change; it is the observation point that becomes *waiting*. What is instructive is that this rewrite is not enough.

The defect is named *runaway*: the assertion waits for the position to become zero, yet it **already is** at the start. The test can therefore pass before the system has started processing anything.

> "The worst aspect of runaway tests is that they give false positive results, so broken code looks like it's working." (p. 323)

Three aggravations are listed: passing tests are not reread — "We don't often review tests that pass"; the defect can remain invisible for a long time; and the code may have worked at writing time, because synchronization happened to be fine during development, then broke without anything signaling it.

It is the exact symmetrical of the introduction's "passing, but testing nothing at all", and that should be enough to disqualify any asynchronous assertion that does not wait for a **change**.

### 27.9 Returning to the same state: requiring the intermediate state (p. 323)

The rule is directly derived:

> "Be careful when an asynchronous test asserts that the system returns to a previous state. Unless it also asserts that the system enters an intermediate state before asserting the initial state, the test will run ahead of the system." (p. 323)

The fix consists in waiting for the effect of the **first** event before sending the second: after the purchase, wait for a position of 10; then send the sale, wait for 0. The same pattern is already used in the Auction Sniper interface acceptance tests: `reportPrice(...)`, then check the sniper is declared winning, then `announceClosed()`, then check it has won. You want to make sure the sniper has responded to each message before moving to the next.

The generalizable pattern: **one phase = one stimulus + one wait for a new observable effect**. It returns in 27.10 in more explicit form.

### 27.10 Lost updates: the fundamental difference between the two strategies (p. 323-325)

This is the section that most clearly justifies the choice to "listen" when possible.

"A significant difference between tests that sample and those that listen for events is that polling can miss state changes that are later overwritten" (p. 323, figure 27.1). If the system goes through A then B, and the poller samples after B, A never existed for the test. A test that **records** notifications, by contrast, can reread its history and find a significant event (figure 27.2). The practical consequence is that sampling imposes a phase discipline: send a stimulus; wait for the change to become visible, or expire; only then trigger the next interaction.

"To be reliable, a sampling test must make sure that its system is stable before triggering any further interactions" (p. 324). And the limit is accepted: "All the test can do between 'stimulate' and 'sample' is wait" (p. 325). You cannot make sampling more precise by the test's ingenuity alone; you can only avoid confusing steps and triggering a change while the previous one is not yet visible.

### 27.11 Testing that an action has no effect (p. 325-326)

An asynchronous test looks for a change; testing the absence of change requires a construct. A synchronous test does not have this problem: it controls execution, so after the call it can query state or check that no unexpected call was made to neighbors.

Asynchronously, "If an asynchronous test waits for something not to happen, it cannot even be sure that the system has started before it checks the result" (p. 325). The example: check that a transaction from another region is not counted. An `assertEventually(holdingOfStock(... equalTo(0)))` does not distinguish "correctly ignored" from "not yet received".

The obvious workaround — wait a fixed delay then check that nothing arrived — is set aside because it slows passing tests, hence violates "succeed fast". The solution retained:

> "The test should trigger a behavior that is detectable and use that to detect that the system has stabilized. The skill here is in picking a behavior that will not interfere with the test's assertions and that will complete after the tested behavior." (p. 325)

Concretely: send the out-of-region transaction (10), then an in-region transaction (66), and wait for the position to be 66. The value 66 proves both that the system processed the second and that it did not count the first — the absence of effect is **encoded in a total**, not observed directly.

The price is explicit: the test assumes events are processed **in sequence**, otherwise the second can overtake the first and produce a false positive. "That's why such tests are not completely 'black box' but have to make assumptions about the structure of the system" (p. 325). These assumptions make tests fragile: they would be wrong if the system changed. Two proposed answers: add a test confirming the assumption — for example a stress test on processing order, which would alert the team if circumstances change — or, more economically, rely on existing tests and **group** the relevant tests in the same package.

### 27.12 Distinguishing synchronizations and assertions (p. 326)

The chapter finally makes explicit what everything else assumed: the mechanism is **single**. Waiting for an observable condition, with timeout if it does not arrive, serves both to synchronize the test with the system and to assert something about it. "The only difference between the two activities is our interpretation of what they mean" (p. 326).

Hence a very concrete maintenance risk: a late reader sees two similar-looking waits, concludes they are duplicates, removes one — and introduces a race. "As always, we want to make our intentions explicit, but it's especially important here" (p. 326).

Two conventions are proposed, either one: a set of names separating the intentions — `waitUntil(...)` to synchronize, `assertEventually(...)` to assert — over a common implementation; or else reserve the word `assert` for synchronous tests and use another convention for asynchronous ones, as in the Auction Sniper example (`hasShownSniperIsWinning()`). The criterion is not aesthetic: it is what prevents accidental removal of a synchronization.

### 27.13 Externalizing event sources (p. 326-327)

Last section, and perhaps the most architectural. Some systems trigger themselves, most often by timer: frequent repeated actions (batching emails to forward) or deferred actions days or weeks later (confirming a delivery date).

The problem is twofold. "Hidden timers are very difficult to work with because they make it hard to tell when the system is in a stable state for a test to make its assertions" (p. 326). And waiting for a repeated action is too slow to "succeed fast", not to mention an action scheduled a month later. Add interference: a test can break because a scheduled activity fired at the wrong moment. The sentence is scathing: "Trying to test a system by coinciding timers is just too brittle" (p. 326).

The solution is unique and radical: "The only solution is to make the system deterministic by decoupling it from its own scheduling" (p. 326). Event generation is extracted into a shared service, driven from outside. Two implementations are cited: a scheduler exposed as a web service, where components register via HTTP request and receive *postbacks*; or a scheduler publishing to a message bus topic that components listen to.

The benefit for tests is direct: the test impersonates the scheduler and advances the system step by step, deterministically. The book draws a broader thesis:

> "This is a nice example of a testing requirement leading to a better design." (p. 327)

The design argument: scheduling abstraction prevents several implementations hidden in the system; this kind of event infrastructure then serves monitoring and administration. The compromise is stated plainly: "We've prioritized test speed and reliability over fidelity" (p. 327). Tests no longer cover the entire system. The compensation is twofold: keep the scheduler API as simple as possible and test it rigorously — presented as an additional advantage — and write a few slow tests, in a separate build, that exercise the complete system with the real scheduler.

---

## The common thread of the three chapters

When a test becomes unreliable, it is almost never the test that should be made more tolerant: it is an implicit dependency that must be made explicit and injectable — the transaction in chapter 25, the thread in chapter 26, the clock and time in chapter 27. The seven recurring moves (clean before, make the boundary explicit, reduce the space of causes, inject the policy, separate then stress, wait for a change, make time explicit) are seven applications of this single rule.

---

## What the book asserts without proving

**Reliability thresholds.** The stress test procedure asks to tune threads and iterations "until we can trust the test to reveal the error" (p. 308), then to aim for an "enough" reliability which is "an engineering decision for the team" (p. 313). No metric is given: neither detection rate, nor number of runs, nor time budget. The concrete values — 25,000 increments, 4 sites, 8 searches, `timeout=500` — are presented as set, never as justified. Note 2 on page 308 itself acknowledges that these parameters may differ between development and build, and that this "needs addressing".

**Transaction equivalence.** "It should make no difference whether a transaction is controlled by a block wrapped around our code by the framework, or by a transactor in our tests" (p. 294). It is a postulate, explicitly backed by the hope that end-to-end tests will catch any divergence. No test compares the two modes.

**Cleanup completeness.** `DatabaseCleaner` relies on an `ENTITY_TYPES` array maintained by hand (p. 291). The book asserts the order must be "kept up-to-date as the database schema evolves" without offering a mechanism that detects a forgotten type. An added entity not listed will silently contaminate subsequent tests.

**The transactor exception path.** The listing on page 293 intercepts `PersistenceException` to rethrow it **before** the `catch` that rolls back. The book does not comment on this asymmetry and does not say whether rollback is guaranteed by the provider. It is an implicit claim about JPA behavior, not verified in the text.

**Homogeneity of the payment collection.** The scenario announces two payment methods — credit card and PayMate — but the query navigates `d.expiryDate` over elements of `c.paymentMethods` (p. 296), a property meaningful only for the card. The text does not show the mapping that makes this query legal. `[content missing]` on this point.

**The value of the round-trip.** The test compares persistent fields by reflection. The book asserts it checks "that the mappings are configured correctly for each class" (p. 297). It does not demonstrate that field-by-field equality covers what matters: identity, relationships, collections, lazy loading, proxies. A mapping can be functionally wrong and reflectively identical.

**The superiority of listening.** "Listening for events is the quickest" (p. 317) is asserted without measurement, and the book immediately concedes that many systems emit no events — which makes the advice inapplicable where it would be most useful.

**The cost of database tests.** Stratification into three stages (p. 300) is presented as the answer to slowness, with no figure on the real time of integration tests nor on the number that is reasonable to have.

**The fidelity of the externalized scheduler.** The compromise is named — "We've prioritized test speed and reliability over fidelity" (p. 327) — and the proposed compensation (simple API, rigorous tests, a few slow tests elsewhere) is neither quantified nor validated.

**Debugger diagnosis.** The claim that stepping and traces alter scheduling (p. 313) is true in principle, but it serves to justify a heavy investment without any cost comparison.

---

## What an agent can conclude, and what it cannot

**What an agent can establish by reading code and its tests.**

- Whether persistent state is reset to a known state **at the start** of each test, and whether cleanup order is centralized in one place rather than scattered.
- Whether transactional boundaries are explicit in tests, or simulated by systematic *rollback* that never tests commit.
- Whether there exists, per persistent entity type, a ROUND-TRIP test distinct from query tests, and whether its failure names the faulty type.
- Whether concurrency policy is injected — an `Executor`, a runner, a pool — or buried in constructors and `new Thread`.
- Whether functional tests and synchronization tests are **separated**, and whether the latter fail reproducibly before the fix.
- Whether the test thread synchronizes on a state or event, or sleeps for a fixed time; and whether timeouts are defined in one place.
- Whether an asynchronous assertion waits for a **change** or only a value, and whether a return to a previous state is preceded by an assertion on the intermediate state.
- Whether tests claiming an absence of effect trigger a stabilization stimulus, and what ordering assumption they make.
- Whether internal event sources — timers, schedulers — are externalized or hidden.

**What an agent cannot conclude.**

- That an object is thread-safe. The book says so itself: a stress test gives "only a degree of reassurance [...] not a guarantee" (p. 313). A green stress test is an absence of proof of failure in a given environment, not a proof.
- That a given stress test will detect a given race. The parameterization is empirical and depends on the scheduler, the system, the processor, and the machine load.
- That a green asynchronous test tested anything. The "runaway" failure mode (p. 323) produces exactly the opposite: a green test on broken code. Without having seen the test fail at least once, its value is unknown.
- That persistence coverage is complete: a wrong mapping can be reflectively identical, and an entity missing from the cleanup list or the round-trip list does not announce itself.
- That transaction equivalence between test and production is acquired: it is postulated, and the only recourse is an end-to-end test that has not necessarily been run.
- That timeouts suit another environment. The book recommends centralizing them precisely because the value is local and dated.
- That externalizing the scheduler preserves the fidelity of the tested system: the book explicitly assumes the opposite and bets on separate slow tests.

**Reading rule for a report.** An agent taking up these chapters must cite the book for the **moves** — clean before, make transactions explicit, inject the policy, make the stress test fail, wait for a change, externalize time — and remain silent on the **guarantees**. Chapters 25 to 27 are a catalog of uncertainty-reduction techniques, not a corpus of proofs; their strength is in diagnosis, and their weakness, which the book itself names, is never being able to promise more than a reasonable probability.
