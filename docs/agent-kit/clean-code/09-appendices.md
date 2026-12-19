# Appendices A to C and epilogue — Concurrency, source code, cross-references (p. 317-412)

The appendices are not leftovers: appendix A is a self-contained treatise on concurrency that extends chapter 13 and surpasses it in technical precision; appendix B is the complete source file of `SerialDate`, raw material for the refactoring of chapter 16; appendix C is an index of cross-references to the smells and heuristics; the epilogue finally shifts the subject from technique to professional ethics. This file documents the four sets in the order of the volume, restating the reasoning and figures, pointing out missing figures and printing defects, and without copying the listings. Appendix A, the most technical, is treated through tables (model / problem / remedy / page) and targeted explanations; appendices B and C are described in their use rather than line by line.

## Landmarks

| Set | Content | Pages |
|---|---|---|
| Appendix A | *Concurrency II*, by Brett L. Schuchert | 317-348 |
| Appendix B | `org.jfree.date.SerialDate`, listings B-1 to B-16 | 349-408 |
| Appendix C | *Cross References of Heuristics* | 409-410 |
| Epilogue | the "Test Obsessed" wristband | 411-412 |

Pages 348, 408 and 412 are blank, with the usual mention of a page left empty. Appendix A contains only three figures (A-1, A-2, A-3), of which the textual source restores only the captions; appendix B contains no editorial commentary, only listings; appendix C fits in two pages of tables.

## Appendix A — Concurrency II (p. 317-348)

The appendix is signed Brett L. Schuchert and presents itself as a complement to chapter 13: "This appendix supports and amplifies the Concurrency chapter on page 177." (p. 317). It is written as a series of independent topics (p. 317), with accepted repetitions between sections to allow reading in any order. This autonomy has a cost: the same locking examples return several times, and the overall argumentative thread must be reconstructed by the reader.

### A.1 Client/server: measure before parallelizing (p. 317-321)

**The Server.** The initial server opens a `ServerSocket(8009)`, loops on `accept()`, then calls `process(socket)` sequentially. The client connects, sends a message, reads the response, closes. Performance is validated by a JUnit test `@Test(timeout = 10000)` that launches a batch of client threads and waits for their end; the setup is referred to `ClientTest.java` (p. 344). The test therefore measures a **throughput** — a series of requests must fit in ten seconds — and not the latency of an isolated request.

The preliminary diagnosis is the distinction between two bottlenecks:

| Origin | Examples | Effect of threads | Page |
|---|---|---|---|
| I/O bound | socket, database, swapping | one thread waits while another computes: real gain | 318 |
| Processor bound | numerical computation, regex, GC | CPU cycles are finite: no gain, even degradation | 318 |

Hence the formula to remember: "adding threads to a processor-bound problem will not make it go faster" (p. 318). The text gives no measurement method to decide between the two: one must profile or estimate, and the appendix provides neither threshold nor tool.

**Adding Threading.** The threaded version consists in wrapping the processing in a `Runnable` and starting a `new Thread` per connection. The test then passes in a little over a second (p. 319).

**Server Observations.** The remedy creates problems: unbounded number of threads (risk of reaching the JVM limit), and `process` accumulates four responsibilities — connection management, client processing, threading policy, shutdown policy — with mixed levels of abstraction. The diagnosis is an SRP verdict: the function has several reasons to change.

The restructuring isolates each responsibility: `connectionManager.awaitClient()`, `ClientRequestProcessor`, `clientScheduler.schedule(...)`. The `ClientScheduler` interface contains only one method; `ThreadPerRequestScheduler` is its immediate implementation; `ExecutorClientScheduler` (Listing A-1, p. 321) replaces it with a fixed pool. The principle stated holds as a review rule: "any code that manages threads should do nothing other than thread management" (p. 320).

| Model | Problem | Remedy | Page |
|---|---|---|---|
| Sequential server | one request blocks the following ones | thread per request | 317-319 |
| Thread per request | unbounded threads; four responsibilities in `process` | extract `ClientScheduler`; pool via Executor | 319-321 |
| `ThreadPerRequestScheduler` | hard-coded policy, hard to substitute | interface + interchangeable implementation | 320-321 |

The conclusion of the section (p. 321) claims only two gains: better throughput, validated by the test, and concurrency code concentrated in few classes, in the name of SRP.

### A.2 Two threads, how many paths? (p. 321-326)

`IdGenerator.incrementValue()` comes down to `return ++lastIdUsed;`. With a single thread, one path and one result. With two threads that each call once, starting from 93, three outcomes are possible:

| Thread 1 receives | Thread 2 receives | Final `lastIdUsed` |
|---|---|---|
| 94 | 95 | 95 |
| 95 | 94 | 95 |
| 94 | 94 | 94 |

The third outcome is the loss of an increment. To explain it, the appendix goes through bytecode: the Java line becomes eight instructions, and two threads can interleave them as a dealer shuffles two decks of cards.

**Number of Paths.** The number of paths for `N` instructions and `T` threads is:

```
(N × T)! / (N!)^T
```

The formula is corrupted in the source (p. 322), but the derivation in the sidebar *Calculating the Possible Orderings* (p. 322-323) is coherent: `(N*T)!` total permutations, divided by the `N!` internal permutations of each of the `T` threads. The sidebar is an email from "Uncle Bob" to Brett, not part of the body text.

| Case | N (instructions) | T (threads) | Paths |
|---|---|---|---|
| Two threads, two steps | 2 | 2 | 6 |
| Two steps, three threads | 2 | 3 | 90 |
| Three steps, three threads | 3 | 3 | 1,680 |
| `incrementValue`, bytecode | 8 | 2 | 12,870 |
| Same with `long` | 8, 64-bit accesses doubled | 2 | 2,704,156 (printed) |
| Three instructions, ten threads | 3 | 10 | 4.38679733629e+24 |

The figure of 2,704,156 corresponds, in the formula, to 12 instructions per thread: `C(24,12) = 2 704 156`. The appendix does not detail how the initial eight instructions become twelve with 64-bit accesses; it gives the result without the calculation. This is one more reason to read these numbers as orders of magnitude, not as a regression test expectation.

**Digging Deeper.** Moving to `long` is decisive: assigning a 32-bit value is atomic according to the Java Memory Model, but a 64-bit value requires two 32-bit assignments, between which another thread can interpose (p. 324). The text separates three useful notions: the **frame** (return address, parameters, local variables), the **local variable** (including `this` for any instance method) and the **operand stack** (LIFO stack of instruction parameters).

The lesson of this calculation is less the figure than its growth. Two threads on three instructions give 90 paths; ten threads on the same three instructions give 4.38 × 10²⁴. The combinatorial explosion makes exhaustive testing impossible and shifts effort toward three disciplines: reduce shared state, make operations that modify it atomic, and order accesses explicitly. It is the program of the following sections.

`resetId()` compiles to `ALOAD 0`, `ICONST_0`, `PUTFIELD`: three interruptible instructions, but whose operands are local to the frame, hence without interference; ten threads still produce a single result. `getNextId()` compiles to `ALOAD 0`, `DUP`, `GETFIELD`, `ICONST_1`, `IADD`, `DUP_X1`, `PUTFIELD`, `IRETURN`: the value read can age between `GETFIELD` and `PUTFIELD`.

The loss scenario is precise: thread 1 reads 42 then is preempted; thread 2 executes everything and writes 43; thread 1 resumes with 42 on its stack, adds 1 and writes 43. Both calls return 43 and one increment disappears. `synchronized` fixes the problem; the text then announces two paths for two threads and the factorial of the number of threads in the general case (p. 323), the notation `N` being reused loosely to designate threads.

**Conclusion.** The conclusion relativizes bytecode expertise: an intimate understanding is not necessary (p. 326); the essential point is to know how to spot shared reads-writes and how to guard them.

Two fidelity caveats. First, the bytecode table of p. 325 is printed jumbled: the mnemonics `ICONST_1 IADD DUP_X1 PUTFIELD value IRETURN` are grouped in a single cell, whereas the actual sequence is the one above. Second, the `Example` listing (p. 323-324) declares `int lastId` but its methods use `value`; it is an inconsistency in the example, not a language point.

### A.3 Know your library (p. 326-329)

**Executor Framework.** The `java.util.concurrent` framework, introduced with Java 5, manages a thread pool, resizes it and recreates threads if necessary. It accepts `Runnable`s and `Callable`s; a `Callable` can return a result. The `processRequest` example submits an external call, performs a local calculation, then calls `result.get()`, which blocks until the future completes. The advice is clear: if threads are created without a pool, using the Executor makes the code cleaner, more readable and shorter (p. 326). No pool sizing formula is given.

**Nonblocking Solutions.** The `synchronized` lock is pessimistic: it always acquires the lock, even without contention. The classes `AtomicBoolean`, `AtomicInteger`, `AtomicReference` rely on an atomic **Compare and Swap** (CAS) operation, analogous to optimistic database locking: one checks that the value has not changed, otherwise one retries. The pseudo-code of `simulateNonBlockingSet` (p. 328) shows the `do / while` loop; the CAS itself is presented as `synchronized`. The gain is presented as almost systematic, without a benchmark: performance almost always exceeds the synchronized version (p. 327), with only slightly better cases and practically nonexistent slower cases.

**Nonthread-Safe Classes.** The list is short and heterogeneous:

| Class / family | Nature of the danger | Remedy |
|---|---|---|
| `SimpleDateFormat` | mutable internal state during formatting | instance per thread or synchronization |
| Database connections | shared session and transactions | pool, one connection per unit of work |
| `java.util` containers | atomic methods, non-atomic sequences | `ConcurrentHashMap`, copy, lock |
| Servlets | instance shared between requests | no mutable instance state |

The container case is the most instructive: `containsKey` then `put` are each thread-safe, but the pair is not; a thread can insert between the two. The text proposes three remedies: client lock, *adapter* with server lock, or concurrent collections with `putIfAbsent`. Careful: the `WrappedHashtable` listing (p. 329) prints `if (map.containsKey(key)) map.put(...)`, a condition inverted relative to the intention; the correct code uses `!containsKey`. The same passage contains the typo `conainsKey`. These are printing defects, not pedagogical choices.

### A.4 Dependencies between methods and locking (p. 329-333)

`IntegerIterator` synchronizes `hasNext()`, `next()` and `getNextValue()`. A client does `while (iterator.hasNext()) { int v = iterator.next(); ... }`. With two threads, the bug appears only at the last iteration: T1 sees `hasNext() == true`, is preempted; T2 consumes the last element, which makes `hasNext()` false; T1 resumes and calls `next()`, which throws `IteratorPastEndException`. Each method is correct; it is the **composition** that is not. The defect is all the more vicious because it is rare and appears well after production deployment (p. 330).

| Option | Principle | Cost | Page |
|---|---|---|---|
| Tolerate the failure | catch the exception and clean up | judged a bit negligent, compared to a nightly reboot | 330 |
| Client-based locking | each client surrounds `hasNext`/`next` with a `synchronized` | duplication, DRY violated, one omission is enough | 330-332 |
| Server-based locking | the server exposes an atomic operation `getNextOrNull()` | changes the API and the client | 332-333 |

**Tolerate the Failure.** The option of catching the exception is set aside as a bandage: it does not fix the race, it masks its effect.

**Client-Based Locking.** Client locking is illustrated by `synchronized (iterator) { if (!iterator.hasNext()) break; nextValue = iterator.next(); }`. The account of p. 331-332 is an argument from experience: a multi-terminal accounting system for Local 705, dedicated telephone lines and 600 bps half-duplex modems, a terminal that hangs about once a day, a ring buffer counter out of sync with its pointer, restarts hard to coordinate then a *trap* on the front buttons, finally weeks of reading assembly to find the single unprotected use. The conclusion is a sentence: "Client-based locking really blows." (p. 332). It is a dated anecdote (winter 1971 in Chicago), not a measurement.

**Server-Based Locking.** Server locking replaces the interface with `getNextOrNull()` and moves the end logic into the server; the client tests for `null`. Five reasons are lined up (p. 332-333): less repeated code, better performance (a non-thread-safe version can be substituted in single-thread deployment), fewer possible errors, a single policy, reduced scope of shared variables. If one does not own the server, an **ADAPTER** (`ThreadSafeIntegerIterator`) adds the lock; the `java.util.concurrent` collections with `putIfAbsent` are presented as even better.

### A.5 Increasing throughput (p. 333-335)

The textbook case is a web page reader: `PageReader.getPageFor(url)` does a `GetMethod`, reads the response, releases the connection; `PageIterator` distributes URLs and synchronizes only a small critical section. The rule is explicit: "It is always better to synchronize as little as possible as opposed to synchronizing as much as possible." (p. 334). The lock protects the iterator's advancement, not parsing, which is local to each thread.

**Single-Thread Calculation.** The calculation assumptions are stated: 1 second of I/O per page, 0.5 second of parsing, I/O at 0% CPU, parsing at 100%.

| Configuration | Cost per page | Throughput | 13 pages |
|---|---|---|---|
| Single thread | 1.5 s (1 s + 0.5 s) | 0.67 page/s | 19.5 s |

**Multithread Calculation.** With three threads, the I/O of one page (1 s) overlaps two parsings (2 × 0.5 s), that is two pages per second.

| Configuration | Cost per page | Throughput | 13 pages |
|---|---|---|---|
| Three threads | 1 s of I/O overlaps 2 × 0.5 s of parsing | 2 pages/s | 6.5 s (calculated) |
| Gain | — | ×3 | — |

The reasoning is a perfect overlap: while one thread waits for the network, the other two parse. It assumes pages are independent, order does not matter and the CPU is not already saturated. The appendix speaks of an ideal world (p. 335) and gives no real measurement. Figures A-1 ("Single thread", p. 334) and A-2 ("Three concurrent threads", p. 335) are timing figures; in the textual source only the captions remain, so the exact distribution of bars and visual times cannot be restored. The values above come only from the prose.

### A.6 Deadlock (p. 335-339)

The scenario opposes two pools of size 10: database connections for local work, MQ connections to the master repository. The blocking account has `create` take the database then the master, and `update` take the master then the database. If ten `create`s take all the databases and ten `update`s all the masters, each camp waits for a resource held by the other: the system never unblocks. The text highlights the non-reproducible aspect and the false remedy of the debugger: traces change the timing, the deadlock disappears, and the debug code stays in place (note 4, p. 336).

The exact order is moreover floating in the source: the presentation bullet of `update` gives the database-then-master order (p. 336), whereas the scenario describes it taking the master before the database; the `create` bullet is silent on the order. Only the opposition of the two orders matters to produce the cycle, but the typographic contradiction deserves to be pointed out: it shows how much a deadlock statement depends on scheduling detail.

The four necessary conditions:

| Condition | Definition | In the scenario |
|---|---|---|
| **Mutual exclusion** | the resource cannot be used by several threads and its number is limited | a database or MQ connection is exclusive |
| **Lock & wait** | a thread keeps what it holds until it has obtained everything and finished | `create` keeps the database while waiting for the master |
| **No preemption** | no thread can take a resource back from another | only the holder can release |
| **Circular wait** | cycle of waiting between threads and resources | `create` waits for the master held by `update`, which waits for the database held by `create` |

The practical theorem is stated without formal proof: "Break any one of these conditions and deadlock is not possible." (p. 337). Four families of remedies follow:

| Condition broken | Strategy | Risk / limitation | Page |
|---|---|---|---|
| Mutual exclusion | shareable resources (`AtomicInteger`), pool ≥ number of threads, check that everything is free before taking | little applicable: rare resources, identity of the second often dependent on the first | 337 |
| Lock & wait | try, release everything and start again if a resource is busy | **starvation** (rare combination), **livelock** (threads synchronize in a take/release cycle), low throughput or wasted CPU | 338 |
| No preemption | ask the holder to release; if it is also waiting, it releases everything and starts again | complex request management; the thread may wait, which reduces restarts | 338-339 |
| Circular wait | global acquisition order identical for all | acquisition order does not follow usage order; resources held longer; impossible if the order depends on the result of an operation | 338-339 |

The global order is presented as the most widespread approach (p. 338) and the simplest to implement: a convention often suffices. But the appendix warns that every remedy has a price: starvation on one side, wasted CPU on the other, and concludes that there is no free lunch (p. 339). The final organizational recommendation is to isolate the threaded part to be able to experiment and tune.

### A.7 Testing multithreaded code (p. 339-342)

The guinea pig is `ClassWithThreadingProblem.takeNextId()`, which does `return nextId++`. The test (Listing A-2, p. 339-341) records the starting value, launches two threads that call the method, waits for `join()`, then checks that the final value has increased by two. If it observes a gap, it `return`s: the test **passes** because it has proved the bug. If it loops 50,000 times without ever seeing the gap, it calls `fail(...)`. The semantics are therefore inverted relative to an ordinary test: a failure means "I did not manage to demonstrate the defect", not "the code is correct".

The empirical result is the heart of the section: 50,000 iterations almost never suffice; more than a million are needed to hope for an occurrence, and over ten runs of a million turns the problem appeared only once (p. 341). For reasonable reliability, well over a hundred million iterations would be needed. The number depends on the machine, the OS and the JVM version: a test calibrated here is not elsewhere. Hence the formula: "the vast majority of times this test won’t detect it" (p. 341).

Three mitigation strategies are proposed, to which instrumentation is added:

| Strategy | What it does | What it does not prove |
|---|---|---|
| **Monte Carlo testing** | variable parameters, loop execution, logging of failure conditions | the absence of bugs |
| Multi-platform | replays the test on each target OS/JVM | coverage of all environments |
| Variable load | approaches production conditions | reproducibility |
| **ConTest** | instruments classes to favor unfavorable interleavings | correctness of the code |

None proves the absence of bugs; they only increase the probability of encounter. The text says it plainly: "Such problems are the terror of complex systems." (p. 342).

**Tool Support for Testing Thread-Based Code.** ConTest (IBM) instruments classes to make unfavorable interleavings more likely. The procedure has three steps: write tests simulating several users under load, instrument tests and production code, run. The reported gain is spectacular: from about one failure per ten million iterations to about one failure per thirty. The loop values of the instrumented runs are printed as is: `13, 23, 0, 54, 16, 14, 6, 69, 107, 49, 2` (p. 342); the `0` suggests an immediate failure. The appendix specifies that it has no link with IBM: the tool was pointed out to him by a colleague.

### A.8 Conclusion and complete code (p. 342-347)

The conclusion claims four contributions: synchronization and locking disciplines against concurrent update, I/O/CPU overlap for throughput, anti-deadlock disciplines, and strategies for exposing defects through instrumentation. It acknowledges the limit: "We barely scratched the surface." (p. 342), and refers to Doug Lea, *Concurrent Programming in Java: Design Principles and Patterns* (note 7).

The final tutorial (p. 343-347) gives the complete code; the table lists the five numbered listings A-1 to A-5, of which A-1 and A-2 predate the tutorial:

| Listing | File | Pages | State in the source |
|---|---|---|---|
| A-1 | `ExecutorClientScheduler.java` | 321 | present |
| A-2 | `ClassWithThreadingProblemTest.java` | 339-341 | present; numbering 18 → 20 in the source; the test uses `lastId` whereas the class declares `nextId` |
| A-3 | `Server.java` | 343-344 | present |
| A-4 | `ClientTest.java` | 344-346 | **anomaly**: the body presented is that of `Server.java`, duplicated; the real client test is absent from the source |
| A-5 | `MessageUtils.java` | 346 | present |
| — | threaded server (`process` with `Runnable`) | 346-347 | present, without listing number |

The threaded code differs from the sequential code only in `process`: creation of an anonymous `Runnable`, `new Thread(clientHandler)`, `start()`. The server's `Thread.sleep(1000)` introduces a one-second wait that makes the overlap observable. The fact that Listing A-4 is announced as `ClientTest.java` but presents `Server.java` is an editing defect to point out: one cannot reconstruct the client test from the appendix alone.

### A.9 Cross-cutting synthesis

| Model | Problem | Remedy | Page |
|---|---|---|---|
| Sequential server | throughput capped by processing one request | thread per request | 317-319 |
| Thread per request | unbounded threads, four mixed responsibilities | SRP, `ClientScheduler`, Executor pool | 319-321 |
| `++lastIdUsed` | non-atomic read-modify-write | `synchronized`, `AtomicInteger`, CAS | 321-328 |
| `containsKey` + `put` | non-atomic compound action | lock, adapter, `ConcurrentHashMap` | 328-329 |
| `hasNext` + `next` | dependency between two synchronized methods | client or server locking | 329-333 |
| `PageIterator` | temptation to synchronize parsing too | keep the lock on iterator advancement | 333-334 |
| `create` / `update` pools | circular wait | global acquisition order | 335-339 |
| Test at 50,000 iterations | bug too rare to be observed | ConTest instrumentation, repeated tests | 339-342 |

## Appendix B — `org.jfree.date.SerialDate` (p. 349-408)

Appendix B is a **code facsimile**: sixty pages of Java listings, without a line of editorial prose. It opens directly with the appendix title, the package name and Listing B-1 (p. 349), and ends with the last line of `SpreadsheetDate.java` (p. 407), followed by a blank page. It does not explain itself: its instructions for use are in chapter 16, *Refactoring SerialDate*, for which it provides the source file.

### B.1 Nature and structure

The corpus is twofold. The first six listings give the original material; the last ten give the **final** versions, marked `(Final)` in their title, resulting from the refactoring.

| Listing | File | Pages | Role |
|---|---|---|---|
| B-1 | `SerialDate.java` | 349-365 | original abstract class, 1,034 lines |
| B-2 | `SerialDateTest.java` | 366-371 | original JUnit 3 tests |
| B-3 | `MonthConstants.java` | 372-373 | month constants interface |
| B-4 | `BobsSerialDateTest.java` | 374-381 | Bob's characterization tests, many commented assertions |
| B-5 | `SpreadsheetDate.java` | 382-389 | original serial-number implementation |
| B-6 | `RelativeDayOfWeekRule.java` | 390-393 | relative day calculation rule |
| B-7 | `DayDate.java (Final)` | 394-396 | target abstract class |
| B-8 | `Month.java (Final)` | 397 | `enum` of months |
| B-9 | `Day.java (Final)` | 398 | `enum` of days |
| B-10 | `DateInterval.java (Final)` | 399 | `enum` of intervals (open, closed, etc.) |
| B-11 | `WeekInMonth.java (Final)` | 400 | `enum` of weeks in the month |
| B-12 | `WeekdayRange.java (Final)` | 401 | `enum` `LAST`, `NEAREST`, `NEXT` |
| B-13 | `DateUtil.java (Final)` | 402 | utilities (leap year, last day, count) |
| B-14 | `DayDateFactory.java (Final)` | 403 | abstract factory |
| B-15 | `SpreadsheetDateFactory.java (Final)` | 404 | concrete factory |
| B-16 | `SpreadsheetDate.java (Final)` | 405-407 | target implementation |

The original class `SerialDate` implements `Comparable`, `Serializable` and `MonthConstants`. It concentrates dozens of `public static final int` constants: days of the week copied from `Calendar`, months, weeks of the month, bound inclusion codes, relative codes (`PRECEDING`, `NEAREST`, `FOLLOWING`), date bounds. Then come a protected constructor, `createInstance` factories, abstract accessors (`toSerial`, `toDate`, `getYYYY`, `getMonth`, `getDayOfMonth`, `getDayOfWeek`), comparisons (`compare`, `isOn`, `isBefore`, `isAfter`, `isInRange`), date calculations (`addDays`, `addMonths`, `addYears`, `getPreviousDayOfWeek`, `getFollowingDayOfWeek`, `getNearestDayOfWeek`, `getEndOfCurrentMonth`) and string conversions (`stringToWeekdayCode`, `weekdayCodeToString`, `monthCodeToString`, `stringToMonthCode`). The Javadoc is abundant, sometimes longer than the code it describes.

### B.2 Why this listing is provided

Chapter 16 cannot explain a refactoring of several hundred lines without showing the patient. Appendix B provides that patient in full, and allows three readings that the chapter alone does not allow:

1. **Verify the transformations.** The `(Final)` versions show the arrival state: constants replaced by `enum`s, primitives replaced by types, methods moved to `DateUtil`, construction delegated to a factory, `SerialDate` become `DayDate`. The reader can compare B-1/B-5 to B-7/B-16 and reconstruct the steps.
2. **See the characterization tests.** `BobsSerialDateTest` (B-4) is a suite written against the original API, with very many commented assertions (`// assertEquals(...)`): it is probably the trace of progressive work, where cases do not yet pass or document a behavior to preserve. The listing does not say which fail, nor why; one must deduce it.
3. **Judge on the evidence.** The original code violates many principles defended elsewhere in the book: duplicated constants, bare `int`s for months and days, overloaded abstract class, long methods, invasive Javadoc, an API based on numeric codes. That is precisely the interest: appendix B is the "before", not a model of cleanliness.

The link with chapter 16 is therefore structural, not decorative. The chapter tells the decisions; the appendix gives the full text so that these decisions can be verified. It contains neither diff, nor commit history, nor explanation of the steps: it does not replace the chapter, it archives it.

The `(Final)` files make it possible to reconstruct the transformation map:

| Before (B-1, B-3, B-5) | After (B-7 to B-16) |
|---|---|
| abstract `SerialDate`, `int` codes | abstract `DayDate`, dedicated types |
| constants `MONDAY`…`SUNDAY` | `enum Day` |
| constants `JANUARY`…`DECEMBER` + `MonthConstants` | `enum Month` |
| `FIRST_WEEK_IN_MONTH`…`LAST_WEEK_IN_MONTH` | `enum WeekInMonth` |
| `INCLUDE_NONE`, `INCLUDE_FIRST`, `INCLUDE_SECOND`, `INCLUDE_BOTH` | `enum DateInterval` |
| `PRECEDING`, `NEAREST`, `FOLLOWING` | `enum WeekdayRange` |
| static date calculation methods | `DateUtil` |
| `createInstance(...)` | `DayDateFactory` / `SpreadsheetDateFactory` |

This map is a reading of the titles and declarations, not a claim of exhaustiveness: some methods may have been moved, renamed or deleted without leaving a trace in the listings alone.

### B.3 Fidelity caveats

- No accompanying text: there is no caption explaining that B-1 to B-6 are the original and B-7 to B-16 the result. This partition is deduced from the `(Final)` titles and from chapter 16.
- The listings are printed with their original line numbers; some continuation headers are glued to the code (for example `SerialDateTest.java125 */`, p. 368), which makes mechanical reading difficult.
- B-4 contains whole blocks of commented assertions, without explanation; one cannot know whether they were disabled due to failure, API change or Bob's choice.
- The tests are in JUnit 3 (`extends TestCase`), not JUnit 4: they do not compile as is with the annotations of Listing A-2.
- Listing B-1 is 1,034 lines long; summarizing it does not dispense with consulting it for a precise audit, but documenting it line by line would not make sense here.

## Appendix C — Cross References of Heuristics (p. 409-410)

Appendix C is a **concordance**, not a chapter. It fits in two pages and answers a single question: for each smell or heuristic identified by a code, in which chapters and at which landmarks does the book speak of it? Its subtitle, *Cross references of Smells and Heuristics* (p. 409), says enough. The sentence that follows, "All other cross references can be deleted." (p. 409), is an editorial instruction left in the file; it has no value for the reader.

### C.1 Format and coverage

Each entry starts with a code, then a list of references in the `chapitre-page` format:

```
G4 ................................ 9-31, 16-279, 16-286, 16-291, 17-297
```

The first number is the chapter, the second a page of that chapter. The convention is verified on most entries: `5-86` refers to chapter 5, p. 86; `16-279` to chapter 16, p. 279; `17-297` to chapter 17, p. 297. No caption makes it explicit, and a few pairs are wrong or refer to a different pagination: `1-40` (chapter 1 ends on p. 16), `9-31` (chapter 9 begins on p. 121), `17-322`, `17-328` and `17-336` (chapter 17 ends on p. 316). Each reference must therefore be checked before use; the pair indicates a lead, not a guaranteed address.

The codes are distributed in seven families, which correspond to the sections of chapter 17:

| Prefix | Family | Codes | Number |
|---|---|---|---|
| C | Comments | C1-C5 | 5 |
| E | Environment | E1-E2 | 2 |
| F | Functions | F1-F4 | 4 |
| G | General | G1-G36 | 36 |
| J | Java | J1-J3 | 3 |
| N | Names | N1-N7 | 7 |
| T | Tests | T1-T9 | 9 |

That is 66 entries. The references point massively to chapters 16 and 17, but also to chapters 1, 2, 5, 6, 9, 14 and 15. The table therefore serves to link a symptom spotted in code to its occurrences in the book, and not to define the symptom: the definition is in chapter 17, the example in the indicated chapter.

### C.2 Use and limits

The natural use is top-down: one identifies a problem, looks up its code (for example `G30`), then opens the cited pages to find the reasoning and examples. The reverse use — starting from a chapter to list all the heuristics it illustrates — is not tooled: one would have to go through all 66 entries. No caption explains the format, no introduction says what a "heuristic" is; one must have read chapter 17.

Two anomalies should be pointed out. First, the `G23` entry refers to `??-44`, an unresolved reference (p. 410). Second, several pages exceed the end of their chapter (`1-40`, `9-31`, `17-322`, `17-328`, `17-336`): they are probably editing typos or references to a manuscript, not locations in this printing. These numbers must therefore not be treated as a verifiable truth; they indicate a proximity, not an address.

## Epilogue (p. 411-412)

The epilogue is a one-page narrative. In 2005, at the Agile conference in Denver, Elisabeth Hedrickson gives Martin a green wristband of the kind popularized by Lance Armstrong; it bears the inscription "Test Obsessed". He puts it on and wears it proudly: since he learned TDD with Kent Beck in 1999, he has indeed been obsessed with test-driven development. Then he discovers that he can no longer take it off — not because it is physically stuck, but because he is morally stuck. The wristband is a public statement: "The band made an overt statement about my professional ethics." (p. 411). It is the visible proof of a commitment to writing the best possible code; taking it off would be a betrayal. He still wears it, sees it in his peripheral vision when coding, and sees in it "a constant reminder of the promise I made to myself to write clean code" (p. 411).

What the epilogue adds to the book is a change of register, not a technical idea. After seventeen chapters of rules, cases and lists, it asserts that cleanliness is not an aesthetic preference nor a set of techniques: it is a **personal obligation**, visible and acknowledged. The wristband does not say "Clean Code" but "Test Obsessed"; the choice is significant: it is testing that makes change possible, and hence cleanliness tenable. Martin gives no method for keeping the promise, no indicator, no audit: he shows an object and a posture. It is both the strength and the limit of the page — a profession is recognized by commitments, but the epilogue does not say how to transmit them to a team.

The contrast with appendix A is clear: Schuchert writes an engineering manual, with figures and remedies; Martin ends with a biographical vignette. The book does not choose between the two: it makes technical rigor the material of ethics, and ethics the reason to maintain rigor.

## What the appendices do not give

**Appendix A.** No formal proof, no model checking, no systematic treatment of the Java Memory Model beyond 32/64-bit atomicity: `volatile`, `happens-before` and safe publication are not developed. No benchmark: the throughput and bug probability figures are orders of magnitude, dependent on the machine and the JVM. No pool sizing formula, no contention threshold, no criterion for choosing between `synchronized`, CAS and explicit lock. No treatment of alternative models (actors, STM, async/await, message queue). No deadlock detection tool: the appendix explains the conditions, not how to instrument them. Figures A-1 to A-3 are not restored in the textual source and give neither exact times nor the resource cycle. The concurrency test never proves the absence of bugs: it only increases the probability of observing one. Finally, the code is dated Java 5 (Executor, ConTest, Commons `HttpClient`), and some listings are incomplete or faulty (A-4 duplicated, `lastId`/`nextId`, inverted `putIfAbsent`).

**Appendix B.** No commentary, no diff, no explanation of the original/final partition, no build script, no test execution. The listings are not necessarily compilable as is (JUnit 3, glued line numbers, printing cuts). The commented assertions of B-4 are not explained. The appendix therefore does not make it possible to replay the refactoring identically: it gives the text, not the gesture. The link with chapter 16 must be reconstructed by the reader.

**Appendix C.** No definition of the heuristics, no caption of the format, no reverse index, and at least one broken reference (`??-44`) as well as pagination targets that do not coincide with this volume. It is an editorial index, not autonomous documentation.

**Epilogue.** No method of transmission, no evaluation criterion, no discussion of the cost of commitment nor of team disagreements. One must not look there for an argument: it is a testimony.

## Agent reading

**Use appendix A as a review grid, not as a course.** Faced with concurrent code, the order of verification is that of the sections: (1) is the need I/O bound or CPU bound? (2) how many threads can be created, and where is the pool policy? (3) which shared reads-writes are not atomic? (4) which sequences of methods form a compound action? (5) what is the scope of the lock, and are resources acquired in a global order? (6) how is the defect tested, and with which tool? An answer "the test passes" to questions 3 to 6 is not proof.

**The least costly remedy is often the acquisition order.** Before touching locks, check whether a global resource order is possible. It is the strategy the appendix recommends as the most common, and the one that requires the least code. If the order depends on a value calculated on the first resource, it is inapplicable: then move to preemption with restart, accepting starvation or livelock.

**Prefer server locking, unless you do not own the server.** The five reasons of p. 332-333 are a good design test: if each client has to remember to surround two calls, the API is a trap. If the server is third-party, an ADAPTER exposing an atomic operation is worth more than scattered client locking. And if a concurrent collection already offers the compound operation, use it rather than reimplementing it.

**Do not confuse "thread-safe" and "composition-safe".** `hasNext`/`next`, `containsKey`/`put`, `get`/`set`: each method can be correct and the pair not. It is the most profitable review point of the appendix, and the one that most often escapes single-thread unit tests.

**Treat a green concurrency test as an absence of observation, not as proof.** Test A-2 is explicitly probabilistic: it passes when it has found the bug, it fails when it has not found it. An agent reporting "no problem detected" must specify the number of iterations, the machine, the load and the tool. Without instrumentation, a failure rate of one in ten million makes the test almost useless.

**Read appendix B as an archive file.** It serves to verify a refactoring, to find the original API again, to understand the characterization tests. It does not serve as a model: the original code is precisely the one chapter 16 criticizes. To learn style, read the `(Final)` files; to understand the work, compare the two. Do not cite B-1 as an example of "clean code" without specifying that it is the starting point.

**Use appendix C to navigate, not to conclude.** A smell code refers to pages, not to a definition; one must open chapter 17. And check the reference before asserting it: `G23` and the `17-3xx` references are doubtful. In a report, cite the chapter and page of the book, not only the code.

**The epilogue reads like an exit criterion.** The question is not "does the code comply with the rules?" but "am I ready to sign this code?". An agent can use this question as a final review test: if the answer requires a justification, the code is not ready. It is a posture, not a metric — and the book does not claim to measure it.
