# Chapters 9 and 10 — Tests and classes (p. 121-152)

Chapter 9 (*Unit Tests*) defends a single thesis: test code is not second-class code, and dirty tests destroy more value than they create. Chapter 10 (*Classes*, with Jeff Langr) moves the question *how small?* from lines to **responsibilities**, and makes cohesion the concrete mechanism that produces several small classes. Both chapters share an economic reasoning: what makes change risky is coupling; tests reduce the risk of changing, small classes reduce the surface of a change. Martin gives neither metric nor threshold, but heuristics of naming, description and axis of change, to be decided when the code must move.

## Landmarks

| Section | Pages |
|---|---|
| Ch. 9: opening, disposable `Timer`, Three Laws of TDD | 121-123 |
| Keeping Tests Clean; Tests Enable the -ilities | 123-124 |
| Clean Tests; Domain-Specific Testing Language (Listings 9-1, 9-2) | 124-127 |
| A Dual Standard (Listings 9-3 to 9-6) | 127-130 |
| One Assert per Test; Single Concept per Test (Listings 9-7, 9-8) | 130-132 |
| F.I.R.S.T.; conclusion; bibliography | 132-133 |
| Ch. 10: Class Organization; Encapsulation; Classes Should Be Small! | 135-138 |
| The Single Responsibility Principle (Listing 10-3) | 138-140 |
| Cohesion (Listing 10-4) | 140-141 |
| Maintaining Cohesion… (Listings 10-5 to 10-8) | 141-146 |
| Organizing for Change (Listings 10-9, 10-10) | 147-149 |
| Isolating from Change; bibliography | 149-151 |

Pages 134 and 152 are blank. These chapters contain **no figure**: only listings, all present (9-1 to 9-8, 10-1 to 10-10). Two caveats: Listing 10-1 is abridged by the editor (`// ... many non-public methods follow ...`, p. 138), and Listing 10-10 arrives in the source with missing or shifted braces (`FindByKeySql extends Sql` without `{`, `generate() {` in `PreparedInsertSql`, p. 148) — printing artifacts, not author choices.

---

## Chapter 9 — Unit Tests (p. 121-133)

### 9.1 The disposable test (p. 121-122)

Martin opens with an admission. In the mid-1990s, for a real-time embedded `Timer::ScheduleCommand(Command*, int milliseconds)`, he writes a driver that listens to the keyboard and replays each character five seconds later; he sings a tune while typing, hears it again on screen, and throws the code away after the demonstration.

The modern counterexample bears on **mastery of time**: isolate the code from the system, mock timing functions, program commands that raise booleans, advance the clock and check the transition from `false` to `true` at the right moment. Two requirements are added: the suite must be convenient to run for anyone touching the code, and tests and code must be versioned together, in the same source package.

The transition diagnosis is nuanced: many programmers adopted automated tests while missing the subtlest and most important points of writing good tests. The chapter is therefore a treatise on test quality, not an apology for testing.

### 9.2 The Three Laws of TDD (p. 122-123)

The three laws come from an article by Martin, *Professionalism and Test-Driven Development* (IEEE Software, 2007, note 1, p. 122).

| Law | Statement | What it forbids in practice |
|---|---|---|
| **First** | "You may not write production code until you have written a failing unit test." (p. 122) | Any production code without a prior red test, including the small obvious addition. |
| **Second** | "You may not write more of a unit test than is sufficient to fail, and not compiling is failing." (p. 122) | Writing a complete test in one go; a compilation error is enough to constitute failure. |
| **Third** | "You may not write more production code than is sufficient to pass the currently failing test." (p. 122) | Anticipating cases not requested by the current test, generalizing in advance. |

Consequences Martin draws explicitly (p. 123): the cycle lasts about thirty seconds; tests and code are written together, the tests a few seconds ahead; one produces dozens of tests per day, hundreds per month, thousands per year; these tests cover almost all of the code; their volume can rival that of production code, which poses a management problem — hence the next section.

Two remarks the text does not make explicit. The second law makes compilation failure a legitimate failure: the test can therefore be written in several compilations, which allows a very small step. And Martin discusses no exception — neither generated code, nor spikes, nor legacy: the laws describe an ideal rhythm, not a regulation with exemptions.

### 9.3 Keeping Tests Clean (p. 123-124)

A team coached by Martin explicitly decides that test code does not have to meet the same standards: *quick and dirty* as a motto, poorly named variables, test functions neither short nor descriptive, no thoughtful partitioning. The only criterion: that the test works and covers the code. Martin concedes the sympathy this inspires, then turns the proposal around: dirty tests are worth, at best, no tests at all.

The causal chain is the heart of the argument:

1. tests must change when production code evolves;
2. the dirtier they are, the harder they are to change;
3. the time spent fitting in new tests then exceeds that of new code;
4. old tests fail and the mush prevents bringing them back to green;
5. the suite becomes a growing liability, cited as the first reason for estimates;
6. the suite is abandoned;
7. the defect rate rises, for lack of a safeguard;
8. fear sets in, one stops cleaning the code, and it rots.

The verdict is uncompromising: the testing effort did not fail, it is the decision to accept dirty tests that is its seed (p. 124). The moral is quoted as is:

> "Test code is just as important as production code. It is not a second-class citizen." (p. 124)

It therefore demands reflection, design and care. Note: Martin's certainty comes from his coaching experience, not from data — an accepted argument from authority, and the chapter does not claim otherwise.

### 9.4 Tests Enable the -ilities (p. 124)

The reasoning is an economy of fear. Without tests, every change is a potential bug; the most flexible architecture does not protect against the fear of introducing an undetected defect. With tests, this fear practically disappears, and the higher the coverage, the less it weighs: one can then modify poorly architected code, and therefore **improve** that architecture. Hence the formula that justifies the whole chapter:

> "Tests enable all the -ilities, because tests enable change." (p. 124)

Negative corollary in three steps: dirty tests → impeded ability to change → loss of the ability to improve the structure → the code in turn becomes dirty → the tests are lost, and the code rots. Note that coverage is never quantified: no threshold, no tool, no metric.

### 9.5 Clean Tests (p. 124-127)

The criterion fits in one line:

> "Readability, readability, and readability." (p. 124)

Readability matters perhaps more in tests than in production code, and its recipe is the same everywhere: clarity, simplicity, density of expression — saying much with few expressions. It is the only criterion of the chapter, and it is qualitative.

#### The counterexample: Listing 9-1 (p. 125-126)

`SerializedPageResponderTest.java` contains three correct tests but drowned in detail.

| Defect | Manifestation in 9-1 |
|---|---|
| Duplication | repeated calls to `addPage` and `assertSubString` (reference `[G5]`, p. 124) |
| Irrelevant detail | `PathParser.parse(...)` transforms strings into `PagePath`, unrelated to the intention |
| Construction noise | creation of the `Responder`, collection and cast of the `SimpleResponse` |
| Request noise | clumsy building of the URL from a resource and an argument |
| Name | `testGetPageHieratchyAsXml` — misspelling of *hierarchy* |

The verdict: this code was not designed to be read; the reader must digest a cloud of details before the test makes sense (p. 126).

#### The remedy: Listing 9-2 (p. 126-127)

The refactored version introduces named functions (`makePages`, `submitRequest`, `assertResponseIsXML`, `assertResponseContains`, `assertResponseDoesNotContain`) and removes the detail. The **BUILD-OPERATE-CHECK** pattern becomes visible: build the data, operate on them, check the result (p. 127).

| Before (9-1) | After (9-2) |
|---|---|
| `crawler.addPage(root, PathParser.parse("PageOne"))` | `makePages("PageOne", ...)` |
| `request.setResource(...)` + `request.addInput(...)` | `submitRequest("root", "type:pages")` |
| `assertEquals("text/xml", response.getContentType())` | `assertResponseIsXML()` |
| three separate `assertSubString` | variadic `assertResponseContains(...)` |
| `assertEquals` + `assertNotSubString` | `assertResponseDoesNotContain("SymPage")` |

Two fidelity details: the refactoring also fixes the names (`Hieratchy` → `Hierarchy`), and the third test goes from `testGetDataAsHtml` to `testGetDataAsXml` — the original name was wrong, the content already asserting XML.

### 9.6 Domain-Specific Testing Language (p. 127)

The technique behind 9-2 is named: building a **domain-specific testing language**. Rather than calling the APIs programmers use to manipulate the system, one builds functions and utilities that rely on them and make tests easier to write and read. This set becomes a specialized API, a language programmers give themselves and those who will read the tests.

The most important point is genetic:

> "This testing API is not designed up front; rather it evolves from the continued refactoring of test code" (p. 127)

The test DSL is a **product of refactoring**, not an initial investment. Martin gives neither catalog, nor naming convention, nor stopping criterion: he shows a before/after and trusts the reader to reproduce the gesture.

### 9.7 A Dual Standard (p. 127-130)

The section corrects a possible reading of 9.3: the team was **partly** right, the test API code follows different standards. It must remain simple, succinct and expressive, but

> "it need not be as efficient as production code" (p. 127)

because it runs in a test environment. Martin is precise about the boundary:

> "But they never involve issues of cleanliness." (p. 130)

The tolerated deviations concern memory and CPU, never cleanliness: **dual standard on performance, single standard on readability**.

#### Listings 9-3 to 9-6 (p. 128-129)

`EnvironmentControllerTest` initial version (9-3) chains `assertTrue(hw.heaterState())`, `assertTrue(hw.blowerState())`, `assertFalse(hw.coolerState())`, `assertFalse(hw.hiTempAlarm())`, `assertTrue(hw.loTempAlarm())`. The problem is not correctness but reading: the eye alternates between the state name and the meaning of the assertion — `heaterState` maps to `assertTrue`, `coolerState` to `assertFalse`. Martin calls this back-and-forth tedious and unreliable (p. 128).

The refactored version (9-4) fits in two lines:

```java
wayTooCold();
assertEquals("HBchL", hw.getState());
```

The encoding of `getState()` (Listing 9-6) is: uppercase = on, lowercase = off, fixed order `{heater, blower, cooler, hi-temp-alarm, lo-temp-alarm}` (p. 128).

| String | heater | blower | cooler | hi-temp | lo-temp | Situation |
|---|---|---|---|---|---|---|
| `HBchL` | on | on | off | off | on | way too cold |
| `hBChl` | off | on | on | off | off | too hot |
| `HBchl` | on | on | off | off | off | too cold |
| `hBCHl` | off | on | on | on | off | way too hot |

Martin acknowledges that this is close to violating the *Avoid Mental Mapping* rule (reference p. 25, note 3 p. 128), but judges the encoding appropriate: once the convention is known, the eye glides over the string and interprets it at a glance. Listing 9-5 (p. 129) shows four tests of this format, one assertion each.

Listing 9-6 is the textbook case of the dual standard: `getState()` concatenates strings where a `StringBuffer` would be more efficient. Martin accepts it — `StringBuffer`s are a bit ugly, he avoids them even in production when the cost is low; here the application is real-time embedded and probably constrained, whereas the test environment is not (p. 129).

### 9.8 One Assert per Test (p. 130-131)

One school — Dave Astels's (note 4, p. 130) — wants a JUnit test function to contain one and only one assertion. Martin sees the advantage in 9-5: these tests lead to a single conclusion, quick to understand. But 9-2 resists: it seems unreasonable to merge an assertion on the output type (XML) and an assertion on the contained substrings. Listing 9-7 therefore splits into two tests named in `given/when/then`. The first:

```java
givenPages("PageOne", "PageOne.ChildOne", "PageTwo");
whenRequestIsIssued("root", "type:pages");
thenResponseShouldBeXML();
```

The second takes the same two steps and ends with `thenResponseShouldContain("<name>PageOne</name>", ...)`.

The cost is immediate: duplication of `given` and `when`. Martin considers two remedies — **TEMPLATE METHOD** with `given`/`when` in the base class and `then` in the derived classes (reference `[GOF]`), or `@Before` for `given`/`when` — then sets them aside: it would be too much machinery for such a minor problem (p. 130). His conclusion: he prefers the multiple assertions of 9-2.

Then the position of principle:

> "I think the single assert rule is a good guideline." (p. 131)

He says he tries to build a test DSL that makes it possible (like 9-5), but does not fear multiple assertions. Hence the reformulation: the number of assertions must be minimized (p. 131).

### 9.9 Single Concept per Test (p. 131-132)

A better rule according to Martin: **a single concept per test function**. The counterexample, Listing 9-8, `testAddMonths()` chains nine assertions on three dates derived from May 31, 2004.

| Block | Input | Expected |
|---|---|---|
| 1 | +1 month on May 31, 2004 | June 30, 2004 |
| 2 | +2 months on May 31, 2004 | July 31, 2004 |
| 3 | +1 month, twice | July 30, 2004 |

This test must be split into three independent tests, because it tests three independent things; mixed, they force the reader to reconstruct why each section exists (p. 131). Martin then reformulates the two concepts as business rules: on a 31-day month (May), +1 month gives the 30th, +2 months gives the 31st; on a 30-day month (June), +1 month gives the 30th, not the 31st.

The reformulation reveals a hidden general rule — when incrementing the month, the date cannot exceed the last day of the month — and therefore a missing test: February 28 must give March 28 (p. 132). It is the strongest argument of the section: **it was the grouping that masked the boundary case**.

The conclusion shifts the criterion: it is not the multiple assertions that pose a problem, but the fact that more than one concept is tested. Hence the final rule:

> "minimize the number of asserts per concept and test just one concept per test function" (p. 132)

### 9.10 The tension between the two rules

Martin presents the two rules as a progression, but never formally reconciles them: they do not measure the same thing.

| | One Assert per Test | Single Concept per Test |
|---|---|---|
| Axis | mechanical counting of assertions | semantic unit of intention |
| Optimizes | local diagnosis, test name = conclusion | reading cost, revelation of boundary cases |
| Cost | duplication of `given`/`when`, factoring machinery | temptation of the catch-all test |
| Status | a good guideline (p. 131) | the best rule, according to him (p. 132) |

Three textbook cases:

- **9-5**: the two rules agree — one assertion, one concept. Ideal case, obtained by a test DSL.
- **9-8**: the two rules agree against the test — nine assertions, three concepts.
- **9-2**: the rules diverge. One concept (the hierarchy is rendered as XML), several assertions. Martin decides for the concept and keeps four assertions spread over two calls (`assertResponseIsXML`, then `assertResponseContains` with three values).

An observation on 9-7: the *single assert* split leaves `thenResponseShouldContain` with three values, hence three assertions if arguments are counted. The rule applied literally does not survive a variadic assertion; Martin does not point out the difficulty, which confirms that his real criterion is the **concept**, the assertion being only a cost indicator.

The implicit hierarchy, formulable without betraying the text: the concept is the unit of splitting; the number of assertions is an overload signal, to be minimized *per concept*. 9-8 is bad because it tests three things, not because it contains nine `assertEquals`; a test verifying nine facets of a single decision would remain acceptable if the decision is single and nameable.

### 9.11 F.I.R.S.T. (p. 132-133)

Five additional rules, as an acronym (note 8: *Object Mentor Training Materials*, p. 132). The middle column describes the failure mode as the book presents it — what is observed when the criterion is not met.

| Criterion | Failing test (described symptom) | Page |
|---|---|---|
| **Fast** | Slow tests → they are not run often → problems found too late → one no longer feels free to clean → the code rots. | 132 |
| **Independent** | One test sets up the conditions for the next: the first failure causes a downstream cascade, difficult diagnosis, downstream defects masked. | 132 |
| **Repeatable** | Not reproducible everywhere (prod, QA, laptop without network): one always has an excuse for failure and cannot run anything when the environment is missing. | 132 |
| **Self-Validating** | Non-boolean output: one must read a log or compare two files by hand, failure becomes subjective and execution requires long manual evaluation. | 132 |
| **Timely** | Tests written after the code: the code may prove difficult to test, one may decide it is too difficult, it was not designed to be testable. | 133 |

Notes: **Fast** is the only criterion for which Martin unfolds the whole causal chain to code rot. **Independent** is a diagnostic rule as much as a hygiene rule: it serves to locate the fault. **Repeatable** explicitly targets environment dependencies (network, database, time) and later justifies the doubles and dependency injection of chapter 10. **Self-Validating** excludes two precise practices: reading a log, comparing two text files. **Timely** is the only rule that looks at the *moment* of writing, and the only one that speaks of induced design. None of the five criteria is quantified: neither duration for *Fast*, nor definition of what an identical environment is for *Repeatable*.

### 9.12 Conclusion and bibliography (p. 133)

Martin acknowledges having barely skimmed the subject and that a whole book could be devoted to it. Then the final thesis, stronger than the initial one: tests are as important to the health of a project as production code, perhaps more, because they preserve and improve the flexibility, maintainability and reusability of that code.

Three injunctions: keep the tests constantly clean; make them expressive and succinct; invent testing APIs that work like a domain-specific language. And the threat in one sentence: if the tests are left to rot, the code will rot too.

| Reference | Work |
|---|---|
| `[RSpec]` | *RSpec: Behavior Driven Development for Ruby Programmers*, Hellesøy & Chelimsky, Pragmatic Bookshelf, 2008 |
| `[GOF]` | *Design Patterns*, Gamma et al., Addison-Wesley, 1996 |

Other references: Martin's IEEE Software article (note 1, p. 122), *FitNesse Acceptance Test Patterns* (note 2, p. 127), Dave Astels's blog on the single assertion (note 4, p. 130), *Avoid Mental Mapping* (note 3, p. 128, reference p. 25). No cited work on test doubles, coverage or property-based testing.

---

## Chapter 10 — Classes (p. 135-152)

### 10.1 Class Organization (p. 136)

The prescribed order follows the Java convention: public static constants, private static variables, private instance variables, public functions, then private utilities **immediately after** the public function that calls them. Two principles justify this order: there is rarely a good reason to expose a variable, and placing the private utility just after its caller follows the **stepdown rule** and makes the program read like a newspaper article — headline, lead, then increasing detail.

#### Encapsulation (p. 136)

Private by default, with an accepted flexibility: one is not fanatical. A variable or function can become `protected` or *package scope* to be accessible to a test — at Martin's, tests come first. But the formula is immediately bounded: one first looks for a way to preserve privacy, and loosening remains the last resort.

> "Loosening encapsulation is always a last resort." (p. 136)

A remarkable position: it subordinates a design principle to a verification need, while refusing to make it the default solution. The asymmetry — the test is in the same package, so the breach remains local — is not commented on.

### 10.2 Classes Should Be Small! (p. 136-138)

The formula takes up that of chapter 3 — small, then smaller still — but the measure changes, and that is the whole interest:

> "With classes we use a different measure. We count responsibilities." (p. 136)

| | Functions (ch. 3) | Classes (ch. 10) |
|---|---|---|
| Unit of measure | physical lines | responsibilities |
| Signal that a class is too big | length, nesting, level of abstraction | name, the conjunction *and* in the description, reasons to change |
| Remedy | function extraction | class extraction |

**Proof by example.** Listing 10-1, `SuperDashboard`, exposes about 70 public methods (abridged listing); Martin notes that one would speak of a *God class*. Listing 10-2 reduces the class to five methods — `getLastFocusedComponent`, `setLastFocused`, `getMajorVersionNumber`, `getMinorVersionNumber`, `getBuildNumber` — and the conclusion falls: five methods is still too many, because the class has too many responsibilities (p. 138). It is the demonstration that size in lines says nothing about size in responsibilities.

**Three qualitative heuristics**, usable in review:

1. **The name** must describe the responsibility fulfilled; naming is the first means of determining size: if one cannot derive a concise name, the class is probably too big (p. 138).
2. **Indicator words** — `Processor`, `Manager`, `Super` — often betray an unfortunate aggregation of responsibilities.
3. **The 25-word description**, without `if`, `and`, `or`, or `but`. The description of `SuperDashboard` — access to the last focused component *and* tracking of version numbers — contains an *and*: that is the signal.

The *and* test is the most operational and the most fragile: it relies on phrasing, not on code.

### 10.3 The Single Responsibility Principle (p. 138-140)

> "a class or module should have one, and only one, reason to change" (p. 138)

SRP gives both a definition of responsibility and a size rule. The rest of the book will make the reason to change a question of actor; here, the criterion remains the observed axis of change.

**Application.** The slimmed-down class of 10-2 has two reasons to change: it tracks version information, to be updated at each delivery; it manipulates Swing components (it derives from `JFrame`). Martin nuances: one will probably update the version when changing Swing code, but the converse is false — the version can change for other code. Two independent axes, hence two responsibilities. The extraction (Listing 10-3) gives `Version` and its three accessors, with a secondary benefit: strong reuse potential (p. 139).

The form of the reasoning matters more than the example: it is neither the number of methods nor their size that decides, it is the existence of **two independent causes of modification**. A `Version` with three getters is small and reusable; a `SuperDashboard` with five methods remains big.

**Why SRP is so often violated** (p. 139): making the software work and making it clean are two very different activities; mental space is limited, one focuses on operation, which is legitimate; the problem is to believe the work finished when the program works. One moves on to the next problem instead of splitting overstuffed classes.

**The symmetrical fear** — many small classes would make the big picture incomprehensible — receives a quantitative answer: a system with many small classes does not have more moving parts than a system with a few large ones, and there is as much to learn in one as in the other. Hence the analogy: would you prefer toolboxes with many small well-labeled drawers, or a few drawers where everything is thrown?

The goal is to know **where to look** and to have to understand only the complexity directly concerned; a large multifunction class, on the contrary, forces one to wade through what is not needed now (p. 140). The creed: systems composed of many small classes, each encapsulating one responsibility, having a single reason to change, and collaborating with a few others.

### 10.4 Cohesion (p. 140-141)

Cohesion is defined by the use of instance variables: a class should have few variables; each method should manipulate one or more; the more a method manipulates, the more cohesive it is; a class where **every** variable is used by **every** method is *maximally cohesive*. Martin immediately adds that this maximum is neither advisable nor possible: one aims for high cohesion, codependent methods and variables that hold together as a logical whole.

**The `Stack` (Listing 10-4, p. 140)** serves as a positive counterexample: two fields (`topOfStack`, `elements`), three methods, and only `size()` does not use both variables.

```java
private int topOfStack = 0;
List<Integer> elements = new LinkedList<Integer>();
public int size() { return topOfStack; }
public void push(int element) { topOfStack++; elements.add(element); }
public int pop() throws PoppedWhenEmpty { /* abbreviated body here */ }
```

**The splitting signal** is an undesirable side effect: keeping functions short and parameter lists short sometimes leads to multiplying the instance variables used by a subset of methods. When this happens, it is almost always that another class is trying to get out of the too-large class (p. 140-141), and variables and methods must be separated into two or more classes. Cohesion therefore works as a **detector of latent classes**: a variable shared by two or three methods outlines a class that does not yet exist.

### 10.5 Maintaining Cohesion Results in Many Small Classes (p. 141-146)

#### The mechanism

1. A small part of a large function is extracted; the extracted code uses four local variables.
2. Should they be passed as arguments? No: they are promoted to instance variables, and the extraction takes no parameter anymore.
3. But the class loses cohesion, since it accumulates variables that exist only to let a few functions share them.
4. Yet functions that want to share certain variables form a class in themselves.

Hence the key sentence of the section:

> "When classes lose cohesion, split them!" (p. 141)

Consequence: splitting a large function into many small functions often gives the opportunity to also extract several small classes, and the program gains a more transparent organization and structure.

#### The `PrintPrimes` example (p. 141-146)

The case comes from Knuth, *Literate Programming* (note 3: `[Knuth92]`). Martin explains honestly that it is not the program as Knuth wrote it, but the output of his WEB tool (p. 141).

**Initial state (Listing 10-5, p. 141-142)**: everything is in `main`. Constants `M`, `RR`, `CC`, `WW`, `ORDMAX`; variables `P[]`, `PAGENUMBER`, `PAGEOFFSET`, `ROWOFFSET`, `C`, `J`, `K`, `JPRIME`, `ORD`, `SQUARE`, `N`, `MULT[]`; two successive blocks, one for the sieve, the other for pagination. Diagnosis: deeply indented structure, plethora of odd variables, tight coupling (p. 143).

**Final state (Listings 10-6 to 10-8)**: three classes, three axes of change.

| Class | Responsibility | What would make it change |
|---|---|---|
| `PrimePrinter` (10-6) | Execution environment: named constants (`NUMBER_OF_PRIMES`, `ROWS_PER_PAGE`, `COLUMNS_PER_PAGE`), call to the generator, handover to the printer. | The invocation mode — a conversion to a SOAP service would affect this class (p. 146). |
| `RowColumnPagePrinter` (10-7) | Pagination: split a list into pages of `rowsPerPage` × `columnsPerPage`, header, line and page breaks, injectable output stream. | The output format (p. 146). |
| `PrimeGenerator` (10-8) | Generation of prime numbers; static `generate(n)`, class-scoped state. | The calculation algorithm (p. 146). |

Useful details: `PrimeGenerator` is not meant to be instantiated — it is only a convenient scope to declare and hide its variables (p. 146); `RowColumnPagePrinter` exposes `print(int[])` and `setOutput(PrintStream)`, which makes it testable; `PrimePrinter` keeps only the `main` and three local constants.

#### The cost, accepted

The refactored program is **longer**: from a little over one page to almost three (p. 146). Three reasons given: longer and descriptive names; declarations of functions and classes used as comments; spaces and formatting for readability. Martin therefore does not hide the trade-off — small classes cost lines and files — and gives no threshold where splitting would cease to be profitable.

#### This was not a rewrite

> "This was not a rewrite!" (p. 146)

Both versions use the same algorithm and the same mechanics. The transformation was done by first writing a suite of tests verifying the precise behavior of the first program, then applying a myriad of tiny changes, one at a time, with re-execution after each step. This is the definition of refactoring: small steps, constant behavior, tests as a safety net.

Missing to point out: the book **shows none** of these tests. It asserts that a suite was written, but no test listing for `PrintPrimes` appears — although chapter 9 has just made testability the central argument. The reader must take the author's word for it.

### 10.6 Organizing for Change (p. 147-149)

In most systems, change is continual; each change risks breaking the rest; in a clean system, classes are organized to **reduce the risk of change**.

The textbook case is `Sql` (Listing 10-9, p. 147), which generates correctly formed SQL strings from metadata. It is a work in progress, without support for `update`. Adding this feature will require opening the class — now opening a class introduces a risk: any modification can break other code in the class, which must be entirely retested.

**SRP diagnosis.** `Sql` has two reasons to change: adding a new statement type, and modifying the detail of an existing type (for example support for subqueries in `select`). Two reasons, hence an SRP violation (p. 147). Structural clue: private methods like `selectWithCriteria` concern only a subset of the class — private behavior linked to a small subset is a useful heuristic for spotting areas to improve.

**The decisive criterion** is the most often forgotten passage of the chapter: the trigger for action is a real change in the system, not theoretical elegance. If `Sql` is judged logically complete, there is no need to separate responsibilities; if `update` is not needed in the foreseeable future, it must be left alone; but as soon as one catches oneself opening a class, a design correction must be considered (p. 147). An indication of violation therefore does not trigger a refactoring: it is the **likely axis of change** that triggers it.

**The solution (Listing 10-10, p. 148-149).** Each public method of the old `Sql` becomes a subtype: abstract `Sql` (`generate()`), then `CreateSql`, `SelectSql`, `InsertSql`, `SelectWithCriteriaSql`, `SelectWithMatchSql`, `FindByKeySql`, `PreparedInsertSql`. Two utilities collect the common behavior: `Where` (criterion) and `ColumnList` (columns). Private methods follow their usage — `valuesList` in `InsertSql`, `placeholderList` in `PreparedInsertSql`.

| Benefit | Book's formulation |
|---|---|
| Local simplicity | the code of each class becomes *excruciatingly simple* |
| Comprehension | comprehension time reduced to almost nothing |
| Internal risk | almost zero that one function breaks another |
| Testability | easier to prove all the logic, isolated classes |
| Extension | adding `update` = creating `UpdateSql`, no existing class changes |

Hence OCP (reference `[PPP]`, note 4, p. 149):

> "Classes should be open for extension but closed for modification." (p. 149)

And the ideal: incorporating new features by extending the system, not by modifying existing code.

**What the demonstration does not show.** The number of classes goes from 1 to 10, which shifts the cost to navigation — precisely the fear analyzed on p. 139, not re-examined here. The possible duplication between `SelectSql`, `SelectWithCriteriaSql` and `SelectWithMatchSql` is not discussed (the listing is a skeleton: the bodies of `generate()` are absent). The likely-change criterion remains a judgment, without estimation method. Nothing is said about migrating existing callers or about the duration of the split.

### 10.7 Isolating from Change (p. 149-150)

The reminder of OO 101 is brief: concrete classes contain details, abstract ones represent only concepts; a client that depends on concrete details is at risk when those details change, and interfaces and abstract classes isolate the impact.

The link with tests is explicit: if `Portfolio` depends directly on a `TokyoStockExchange` API, tests suffer the volatility of the quote — it is hard to write a test when the answer changes every five minutes (p. 149). Hence a one-method interface:

```java
public interface StockExchange {
  Money currentPrice(String symbol);
}
```

`TokyoStockExchange` implements it; the `Portfolio` constructor takes a `StockExchange` reference. The test provides `FixedStockExchangeStub`, fed by `exchange.fix("MSFT", 100)`, which reduces the implementation to a lookup table. The test becomes: `portfolio.add(5, "MSFT")` then `assertEquals(500, portfolio.value())`.

Two properties of the setup, which the book uses without theorizing them: **determinism** — the price is fixed by the test, so the result is reproducible (link with *Repeatable*, p. 132) — and **constructor injection** — the dependency is a parameter, not an internal `new`, which makes substitution possible without a framework.

The benefits listed: a system decoupled enough to be tested this way is more flexible, favors reuse, isolates its elements from change and makes each easier to understand. Then the principle, with reference `[PPP]` (note 5):

> "our classes should depend upon abstractions, not on concrete details" (p. 150)

It is the **Dependency Inversion Principle**: `Portfolio` no longer depends on the details of `TokyoStockExchange` but on the `StockExchange` interface, an abstract concept of the current price request for a symbol, which isolates all details of obtaining the price, including its source.

Progression of the three principles in the chapter: SRP splits by reason to change, OCP protects against axes of extension, DIP directs the arrows toward abstractions. The three are presented by example, never by a complete formal definition.

### 10.8 Bibliography (p. 151)

| Reference | Work |
|---|---|
| `[RDD]` | *Object Design: Roles, Responsibilities, and Collaborations*, Wirfs-Brock et al., Addison-Wesley, 2002 |
| `[PPP]` | *Agile Software Development: Principles, Patterns, and Practices*, Robert C. Martin, Prentice Hall, 2002 |
| `[Knuth92]` | *Literate Programming*, Donald E. Knuth, CSLI, Stanford, 1992 |

Fidelity caveat: in the source, the order of the three entries is scrambled (the publisher of `[PPP]` is detached from its title, the `[Knuth92]` block interposes itself). The content can be reconstructed unambiguously, but the layout of that page is not reliable.

---

## What the chapters do not say

**Tests.** No metric: neither coverage threshold, nor maximum duration for *Fast*, nor number of tests per class; coverage is never quantified, only assumed higher (p. 124). No taxonomy of doubles: *mock* appears once (p. 122), *stub* once (p. 150), without distinction or selection criterion. No tooling: no framework, configuration, CI, parallelization — although *Fast* would largely depend on it. No exception to the three laws (spike, generated code, legacy): the chapter asserts a rhythm, not a system of exemptions. No cost of test cleanliness: it says they must be kept clean, never how much time that takes nor how to arbitrate against a deadline. The *one concept per test* rule is not tooled: nothing indicates how to identify a concept, and Listing 9-8 is described, not transformed. Finally, the link between the three laws and F.I.R.S.T. is not made: the two lists follow one another without articulation.

**Classes.** No threshold: the chapter says *small*, then *smaller than that*, refuses measurement in lines, proposes responsibility — without ever giving a bound, even an indicative one. The reason to change is not operationalized: the criterion depends on a judgment about future changes, and Martin explicitly recommends doing nothing as long as the change is not there (p. 147). Cohesion rests on a single indicator, the use of instance variables: a class can be cohesive around a package of data without conceptual coherence, a case not addressed. The cost of small classes is acknowledged (one page becomes almost three, p. 146) but never arbitrated. The splitting of `Sql` is not shown in full: bodies of `generate()` absent, duplication between variants of `select` not addressed, migration of callers not mentioned. `PrintPrimes` asserts a test suite that no listing shows. SRP, OCP and DIP are illustrated, not defined: the complete formulations belong to `[PPP]` and to *Clean Architecture*, referenced without being named. Finally, inheritance is not treated as a coupling problem, although Listing 10-10 makes intensive use of it (seven subclasses of `Sql`), and composition is never opposed to inheritance.

**Together.** The logical link is asserted — tests make change possible (p. 124), splitting is not a rewrite (p. 146) — but no example unfolds the two together: one never sees the tests that made it possible to split `Sql` or `PrintPrimes`. No case of contradiction between the pieces of advice is examined, for example a test very coupled to the concrete class one wants to split — a banal situation, since splitting `Sql` breaks tests written against `Sql`. No economic figures either: the arguments are narratives and analogies (toolbox, newspaper article, melody), not measurements.

## Agent reading

**The only hard criterion of chapter 9 is readability, and it is tested by reading.** A test whose intention cannot be stated in one sentence, without opening the production code, is to be refactored. The symptoms of 9-1 are directly detectable: duplicated setup, conversion calls unrelated to the intention, construction of technical objects in the middle of the scenario, misspelled names. The remedy is mechanical: extract a test DSL (`makePages`, `submitRequest`, `assertResponseIsXML`), bring out BUILD-OPERATE-CHECK, iterate. And do not design this DSL in advance (p. 127): it emerges from refactoring existing tests — do not propose a test abstraction before three tests demand it.

**The assert/concept split, in practice.** Do not apply the single-assertion rule as a counting rule. Apply the concept test: does the name state a single decision? If so, multiple assertions are acceptable (9-2), especially when splitting would produce duplication of `given`/`when`. If not, split (9-8) — and check that the split does not reveal a missing boundary case, like February 28 on p. 132. The cost of factoring (`TEMPLATE METHOD`, `@Before`) must remain less than the gain: Martin explicitly judges that it would be too much machinery for so little (p. 130).

**What is allowed in a test and not in production code.** One can sacrifice efficiency (concatenations instead of `StringBuffer`, p. 129), never cleanliness (p. 130). An agent can therefore let a naive and slow test implementation pass; it cannot let cryptic names, duplicated scenarios or unreadable intention pass. Careful: inefficient does not mean non-deterministic — *Repeatable* is still required.

**Measuring the size of a class: do not count methods.** Three passes: does the name describe a responsibility, without `Manager`/`Processor`/`Super`? can the class be described in 25 words without using *and*? how many independent reasons to change exist? `SuperDashboard`, with its five methods, fails the name test (`Super`) as well as the *and* test in its description (p. 138); a long class can pass if it has only one reason to change.

**Detecting a latent class: look at variable usage, not length.** If a subset of methods shares a subset of variables, there is probably a class to extract (p. 140-141). The gesture is reversible and cheap: promote locals to fields, extract, observe the loss of cohesion, separate. It is a discovery mechanism, not a style rule.

**When to split — and above all when not to split.** The criterion is the real change (p. 147). An indication of an SRP violation, like a private method tied to a single use case, is a hypothesis, not a refactoring order. Stable and complete class: leave it. As soon as one opens it to modify it, consider splitting — that is the moment when the risk is already paid.

**The splitting pattern by axis of change.** The two splitting examples of the chapter, and the dependency inversion case, read the same way: name the responsibilities, then check that a change touches only one class.

| Example | Identified axes | Resulting classes |
|---|---|---|
| `PrintPrimes` (p. 146) | invocation / output format / algorithm | `PrimePrinter`, `RowColumnPagePrinter`, `PrimeGenerator` |
| `Sql` (p. 147-149) | statement type / detail of a statement / common syntax | abstract `Sql`, one subtype per statement, `Where`, `ColumnList` |
| `Portfolio` (p. 149-150) | value calculation / obtaining quotes (dependency inversion, not splitting into several classes) | `Portfolio`, `StockExchange` interface, concrete and test implementations |

Each row is verified by a single question: if X changes, how many classes must I reopen? One: the axis is good. All: the axis is badly chosen.

**Safeguards against an overzealous agent.** Three refusals based on the text: refuse to split a stable class in the name of SRP (p. 147); refuse to introduce an abstraction before the change is real, while directing toward abstractions the dependencies already identified as volatile (p. 149-150); refuse to rewrite — the model is the tested small step, not the clean rewrite (p. 146). And one sequence: `PrintPrimes` is not split without the test suite proving that behavior does not move. Tests first, splitting afterwards.

**The blind spot to point out in a report.** An audit based on these two chapters can establish the readability of tests, size in responsibilities, cohesion and dependency direction. It cannot conclude on real coverage, suite speed, duplication between subclasses, or migration cost. These chapters give heuristics of judgment, not a dashboard: any quantified conclusion must come from a measurement external to the book.
