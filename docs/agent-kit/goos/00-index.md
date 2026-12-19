# Growing Object-Oriented Software — reading map

Working reference for agents that **code from the outside in**: one failing acceptance test per feature, a WALKING SKELETON for the first increment, then a unit loop that lets the design emerge. This book owns the question `tdd/` leaves open: *where does the first test of a feature come from, and when is the feature finished?*

**Source**: Steve Freeman and Nat Pryce, *Growing Object-Oriented Software, Guided by Tests*, Addison-Wesley, 2010. **385-page** PDF, extractable text.

**Pagination**: printed page 1 is PDF page 26. The correspondence is **printed page = PDF page − 25**. Front matter uses Roman numerals (printed Roman = PDF − 1; page `ix` is PDF 10). All references (`p. 39`) point to the **printed page**, never to the PDF page. The printed book has 360 pages.

## What this kit contains

| File | Chapters | Content | Pages |
|---|---|---|---|
| `01-feedback-and-tdd.md` | 1-3 | Development as learning, feedback, nested loops, TDD in brief, objects and messages, tooling | 1-29 |
| `02-walking-skeleton.md` | 4-5 | Starting the cycle, WALKING SKELETON, acceptance test per feature, listening to the tests | 31-45 |
| `03-object-oriented-style.md` | 6-8 | Object style, peer stereotypes, emergent design, third-party code | 47-73 |
| `04-worked-example-1.md` | 9-13 | Running example: auction, skeleton, first test, first bid | 75-138 |
| `05-worked-example-2.md` | 14-19 | Winning, real interface, multiple items, teasing apart `Main`, failure | 139-225 |
| `06-listen-to-the-tests.md` | 20-24 | Test-revealed smells, readability, test data, diagnostics, flexibility | 229-285 |
| `07-advanced-testing.md` | 25-27 | Persistence, threads, asynchrony | 289-327 |
| `08-afterword-and-appendices.md` | Afterword, A-B | History of mock objects, jMock2 cheat sheet, Hamcrest matcher | 329-348 |
| `09-glossary.md` | — | Book vocabulary, original page | — |

## The chapters and what they settle

| Ch. | Title | Question it answers | Page |
|---|---|---|---|
| 1 | What Is the Point of TDD? | Why does writing tests first change development? | 3 |
| 2 | TDD with Objects | What is an object, and what is a message? | 13 |
| 3 | An Introduction to the Tools | Which tools, and what for? | 21 |
| 4 | Kick-Starting the TDD Cycle | Where does a project with nothing start? | 31 |
| 5 | Maintaining the TDD Cycle | How does a feature enter the cycle? | 39 |
| 6 | Object-Oriented Style | What does a maintainable object design look like? | 47 |
| 7 | Achieving Object-Oriented Design | How does test-first produce the design? | 57 |
| 8 | Building on Third-Party Code | What do we do with code we do not own? | 69 |
| 9 | Commissioning an Auction Sniper | How does a real project start? | 75 |
| 10 | The Walking Skeleton | What does the thinnest end-to-end slice look like? | 83 |
| 11 | Passing the First Test | How does the first acceptance test become green? | 89 |
| 12 | Getting Ready to Bid | How does the system discover the market? | 105 |
| 13 | The Sniper Makes a Bid | How does an intent become an outgoing message? | 123 |
| 14 | The Sniper Wins the Auction | How to model a state that changes under events? | 139 |
| 15 | Towards a Real User Interface | How does a real UI enter the loop? | 149 |
| 16 | Sniping for Multiple Items | How to go from one object to a collection of objects? | 175 |
| 17 | Teasing Apart Main | How to untangle an entry point that does everything? | 191 |
| 18 | Filling In the Details | When is a feature finished? | 205 |
| 19 | Handling Failure | How to handle failure without dirtying the normal flow? | 215 |
| 20 | Listening to the Tests | What do hard-to-write tests say about the design? | 229 |
| 21 | Test Readability | What does a test look like that you can reread in six months? | 247 |
| 22 | Constructing Complex Test Data | How to build test data without duplicating? | 257 |
| 23 | Test Diagnostics | How can a failure say what to do? | 267 |
| 24 | Test Flexibility | How does a test survive a change of representation? | 273 |
| 25 | Testing Persistence | How to test what touches durable state? | 289 |
| 26 | Unit Testing and Threads | How to test concurrency without flaky tests? | 301 |
| 27 | Testing Asynchronous Code | How to test what arrives later? | 315 |
| — | Afterword | Where do mock objects come from, and which controversies? | 329 |
| A | jMock2 Cheat Sheet | What do I need to write a mock? | 335 |
| B | Writing a Hamcrest Matcher | How to write a readable assertion? | 343 |

## Where to look for what

| Concrete question | File | Page |
|---|---|---|
| "Where do I start this project?" | `02` | 31-37 |
| "What is a WALKING SKELETON, exactly?" | `02` | 32 |
| "How does a feature enter the cycle?" | `02` | 39-40 |
| "Acceptance test or unit test: which do I write first?" | `02` | 39-40 |
| "Why is my test so hard to write?" | `02`, `06` | 44, 229-245 |
| "Where do we start coding: domain or boundary?" | `02` | 43 |
| "How do you name a test?" | `06` | 248-251 |
| "How do you build complex test data?" | `06` | 257-265 |
| "How can a failure be readable?" | `06` | 267-271 |
| "How do you test a database?" | `07` | 289-300 |
| "How do you test concurrent code?" | `07` | 301-314 |
| "How do you test asynchronous code?" | `07` | 315-327 |
| "What is a peer, a dependency, a notification?" | `03` | 50-53 |
| "Should a third-party class be mocked?" | `03` | 69-72 |
| "What does a bloated constructor reveal?" | `06` | 238-240 |

## Four reading paths

**Agent starting a feature** — `02` (ch. 5), then the chapter of `04` or `05` that looks most like the case. Finish with `06` ch. 20-21 as a test-review grid.

**Agent starting a project** — `02` (ch. 4) first, then `04` ch. 9-11 to see the skeleton being built. The rest waits.

**Agent reviewing a test suite** — all of `06`, then `02` p. 44 (listening to the tests) for the decision rule.

**Agent needing to test infrastructure** — all of `07`. Do not stop at chapter 25: chapters 26-27 cover the two most frequent causes of flakiness (threads, asynchrony).

## What the book repeats

1. **Feedback is the fundamental tool**: nested loops, from the second to the month, and every loop must be automatic to be trusted.
2. **One acceptance test per feature, written first.** It is the only object that says whether the feature is finished.
3. **The acceptance test speaks the domain language**; it knows neither the database nor the web server (p. 39).
4. **The unit test does the design, the acceptance test moves the project forward** (p. 40). Neither replaces the other.
5. **A test hard to write is a design defect**, not a test defect (p. 44).
6. **You develop from inputs toward outputs**, not from the model toward the boundary (p. 43).
7. **The WALKING SKELETON is the first proof that the system can exist**: built, deployed, automatically tested (p. 32).

## What the book does not provide

- **No user-story splitting method.** The book presupposes a bounded feature; splitting and scoping are explicitly out of scope (p. 34). For that question, the kit has no source.
- **No measurement.** Claims about the cost of late integration, the time of the skeleton, or the value of acceptance tests are observations from experience, not studies.
- **No single answer on test granularity.** The authors say so themselves: "We don't think there's a single answer to this question" (p. 45).
- **A dated technical context**: Java, JUnit 4, Hamcrest, jMock2, Swing. Techniques transpose, APIs do not. Listings have sometimes lost their indentation during extraction.
- **Nothing on product, estimation, or team organization** beyond scattered remarks. It is not an agile method book.
- **Nothing on distributed systems, security, or performance.** Chapter 26 deals with threads within a process, not distributed concurrency.

## GOOS and *TDD by Example*: two different loops

Both books are in the kit and do not contradict each other: they address two scales.

| | Beck, *TDD by Example* | Freeman & Pryce, *GOOS* |
|---|---|---|
| Starting point | a unit test, chosen by One Step Test | an end-to-end acceptance test, in business language |
| Loop | a single, internal one | two, nested: acceptance then unit |
| Role of doubles | rare, replaced by real code when possible | central: mocks at boundaries to discover collaborations |
| End criterion | the Test List is empty | the feature's acceptance tests pass |
| What it produces | duplicated-free, tested code | an integrated, deployable system whose design emerges from messages |

An agent applying Beck without GOOS produces clean units and a system never tested end-to-end. An agent applying GOOS without Beck produces acceptance tests and no fine design. Both skills must be loaded together for a complete feature.

## Provenance

385-page PDF, extractable text, with export watermark ("From the Library of Lee Bogdanoff / Download at WoweBook.Com") removed from quotations. Figures are images and do not appear in extraction: the digests only describe what the prose says about them. Java listings are sometimes degraded (lost indentation, broken lines); each file flags the cases encountered.

No full text is reproduced. Quotations are short, attributed, and paginated. The source remains outside the repository.
