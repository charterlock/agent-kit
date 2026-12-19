# Afterword and appendices — pages 329-348

This file covers four heterogeneous sets: a historical afterword signed Tim Mackinnon, two technical appendices (jMock2, Hamcrest), and a bibliography. The afterword and the two appendices illuminate the same practice from three angles — its origin, its mechanical tooling, the writing of the assertions it uses — and the bibliography gives the list of readings surrounding the book. The afterword is treated as a narrative to decipher (who speaks, what is dated, what is claimed); the appendices are described by their scope rather than copied, their API tables being of interest only in situation; the bibliography is read as a map of declared influences, with the caution that status imposes.

## Landmarks

| Set | Content | Pages |
|---|---|---|
| Afterword | "A Brief History of Mock Objects", by Tim Mackinnon | 329-333 |
| — | blank page | 334 |
| Appendix A | "jMock2 Cheat Sheet" | 335-342 |
| Appendix B | "Writing a Hamcrest Matcher" | 343-345 |
| — | blank page | 346 |
| Bibliography | 34 entries, from Abelson to Yourdon | 347-348 |

An editorial status point first: the afterword is not written by the book's two authors but by Tim Mackinnon, one of the technique's inventors. The book therefore delegates its origin narrative to a third-party stakeholder, which is consistent with its thesis — the technique is collective — but has an effect on the regime of proof: you read a testimony, not a documented history.

## The afterword: a brief history of mock objects (p. 329-333)

### Origins: a roundabout, getters, an onion (p. 329-330)

The narrative begins "on a roundabout near Archway station in London in late 1999" (p. 329). Members of a London software architecture group — Tim Mackinnon, Peter Marks, Ivan Moore, and John Nolan (n. 2, p. 329) — discuss Agile and the effect of tests on code, even before the first book on XP appeared. The starting point is not a theory of testing but a design discomfort: Mackinnon sees his team adding `get` methods to objects so they can be tested, and judges that contrary to object orientation. The discussion concerns the tension between testing pragmatism and pure object design.

Two images remain from that evening. First a colleague, Oli Bye, replacing the Java Servlet API with stubs to test a web application without a server (p. 330). Then an onion diagram drawn by Nolan, with the formula "No Getters! Period!" (p. 330): how to peel and test layers without damaging the design. The answer is composition — Brad Cox's ideas on components, discussed several times by the group — that is, what is called dependency injection today. Composition therefore did not arrive through testing: it arrived as a remedy to a testing concession.

### Connextra: from practice to name (p. 330)

The next day, the small Connextra team applies the idea: Tim Mackinnon, Tung Mac, and Matthew Cooke, under the direction of Peter Marks and John Nolan (n. 4, p. 330). Getters disappear, replaced by constructors taking as parameters the coveted objects. The author notes the resistance of two new graduates and his own Smalltalk developer reflex, for whom composition and delegation were self-evident. The argument is interesting: "no getters" is presented as a way to recover an object feeling in a language that makes it poorly.

The motifs emerge from use. Conversations increasingly concern what must happen between objects, and variables are called `expectedURL`, `expectedServiceName`. Then, tired of debugging, they add `actualURL`, `actualServiceName` so that the doubles produce useful messages: "Printing the expected and actual values side-by-side showed us immediately what the problem was" (p. 330). The concern for diagnostics is therefore present from the origin, not added afterward.

The classes stabilize: `ExpectationValue` for a value, `ExpectationList` for several ordered values, `ExpectationSet` for unique values without order, then `ExpectationCounter` (Tung Mac's addition) when you only want to count calls. The name comes from Peter Marks, after a few proposals: "mock", usable as a noun and as a verb, and which "refactored nicely into our code" (p. 330). The naming criterion is therefore explicitly the book's: a word that lets itself be written in code.

### Dissemination: XTC, XP2000, and a mixed reception (p. 331)

The group creates the London Extreme Tuesday Club (XTC) — Tim Mackinnon, Oli Bye, Paul Simmons, and Steve Freeman, the name being Oli Bye's invention (n. 5, p. 331). Mackinnon presents the experiment there, judging it "such an obvious technique that I'm sure most people do it eventually anyway"; Steve Freeman objects that obvious things are precisely the hardest to describe. Collaboration with Philip Craig gives the XP2000 paper and the first library.

The narrative does not hide the relative failure: "The XP2000 paper and the initial mock objects library had a mixed reception—for some it was revolutionary, for others it was unnecessary overhead" (p. 331). The explanation offered is technical: Java did not offer good reflection at first, so many steps remained manual or went through code generation, and "they couldn't separate the idea from the implementation" (p. 331). It is the first formulation of a misunderstanding the book fights: confusing the tool with the approach. Note 6 then credits Java 1.1 and then Tammo Freese's EasyMock — a curious dating, since the narrative places `Proxy` in Java 1.3 (p. 331) and begins in late 1999; there is an approximate chronology that is better not to cite as exact.

### The Pryce generation: from parameter to message (p. 331-332)

Nat Pryce takes up the ideas in Ruby, exploits the language's reflection to write expectations in blocks, and — influence of his doctorate on protocols between components — shifts the emphasis: "from asserting parameter values to asserting messages sent between objects" (p. 331). It is the decisive conceptual shift. The port to Java uses Java 1.3's `Proxy` type and `constraint` objects; Pryce offers his library to the project and comes to work at Connextra.

What this generation brings, according to the text, is first diagnostic comfort. The `constraint`s produce explicit messages, for example: "Expected a string parameter beginning with 'http' but was called with a value of 'ftp.domain.com'" (p. 332). And Mackinnon draws a method observation: an obscure failure message is often the symptom of an object with too many responsibilities (p. 332). The error message thus becomes a design indicator, not just comfort.

The version is published under the name Dynamock. Then the API grows until it becomes hard to maintain, notably because of support for several Java versions. Steve Freeman, tired of syntactic duplication, introduces Smalltalk-style cascading; he then notices that in a statically typed language the cascade can return a chain of interfaces controlling the available methods — "in effect, we could use types to encode a workflow" (p. 332) — and guide IDE completion. Over a year, Freeman and Pryce turn it into jMock, ported to C# under the name NMock. They then observe that they are writing in Java a language for expressing expectations, and document it in an OOPSLA paper [Freeman06].

### Consolidation: roles, needs, type ownership (p. 332-333)

Three contributions from this phase. Steve Freeman coins "needs-driven development", inspired by early lean texts (p. 332). Joe Walnes proposes a visualization in islands of communicating objects, and above all the idea of using mocks to drive the design of interfaces between objects. At the time, the technique is perceived — including by some authors — as a simple unit-test accelerator; Walnes settles it with a heuristic: "Only mock types you own" (p. 332).

The second paper, "Mock Roles not Objects" [Freeman04], corrects the first description, too centered on implementation: the critical idea is that of the roles objects play for each other (p. 333). Mackinnon observes that those who use mocks well draw first, or act out relationships with CRC cards, before translating into expectations. Finally, jMock2 and Hamcrest (the constraints extracted by Walnes, adopted by JUnit) close the loop; note 7 (p. 332) recalls that the adoption of constraints by NUnit is due to Charlie Poole, and that matchers took "some extra years" to enter JUnit. The conclusion is measured: "there is now a well-documented and polished technique" (p. 333).

### What the afterword adds to the book

Four things, and not minor ones. A **dated and situated origin**, anchoring the technique in a coding practice and not in a theory. A **genealogy of errors**: getters added for testing, the tool/approach confusion, the API that grows. A **naming criterion** — a word that refactors into the code — that illuminates the chapters on names and code expressiveness. And an **explanation of the central misunderstanding** the book confronts: mocks as a tool for designing relationships, and not as a server substitute. The afterword finally brings what the technical chapters cannot bring: the testimony that the approach was tried by real teams — a testimony, precisely, not a measurement.

## Appendix A — jMock2 Cheat Sheet (p. 335-342)

### What it covers

The appendix is explicitly a cheat sheet: "This chapter summarizes its features and shows some examples of how to use them" (p. 335), with a reference to www.jmock.org for complete documentation, and a JUnit 4.6 setting (JUnit 3 remaining supported). It follows the construction order of a test: the `Mockery` and its single field imposed by `@RunWith(JMock.class)` (p. 336); creating mocks and the mandatory naming of same-type duplicates, for readability of failure reports (p. 336); expectation blocks, their accumulation and their interleaving with the call to the code under test (p. 337); the structure of an expectation — mandatory invocation count, then optional `inSequence`, `when`, `will`, `then` (p. 338); the counts (`exactly`, `oneOf`, `atLeast`, `atMost`, `between`, `allowing`, `ignoring`, `never`, and their application to the whole object); the distinction between values and argument matchers, with the requirement of homogeneity (p. 339-340); standard actions and custom actions via the `Action` interface (p. 341); `Sequence`s for order (p. 341-342); `States` for conditions, with `when`, `when(...isNot(...))`, `then` (p. 342).

Two substantive remarks are slipped in, worth more than the syntax. On one hand, the double brace is accepted as "a hack, but with a purpose" (p. 337): anonymous subclass plus instance initializer block, to give scope to expectation construction and tighten IDE completion; the text explicitly links it to the Builder pattern and the chapter "Building Up to Higher-Level Programming" (p. 65). On the other hand, `allowing` and `ignoring` are recommended to indicate that an expectation is a stub intended to "get the test through to the interesting part of the behavior" (p. 339): the stub/expectation distinction is therefore carried by the choice of verb, not by a different type.

### What it does not cover

No theory of doubles: no taxonomy, no criterion for choosing between mock, stub, and fake, no discussion of the cost of coupling to expectations. Nothing on the limits of Java's `Proxy` method — hence nothing on final types, static methods, or constructors, which is explained by the book's style (interfaces we own are mocked) but is never said in the appendix. Nothing on asynchronous or multi-threaded tests. Nothing on competing tools: EasyMock is cited in a note (p. 331) but never compared. Nothing on JUnit 3 despite its mention. The examples are deliberately minimal: a `TurtleDriver`, not a real case.

Two typos to flag, since they hinder reading the only complete example: p. 335, `new TurtleDriver(turtle1, turtle2)` uses a `turtle1` that is never declared (the field is called `turtle`); p. 342, `one (turtle).turn(90)` uses `one`, whereas the documented form is `oneOf`. The rest of the text is consistent.

### What it is for in the book's approach

It gives the mechanical vocabulary of the book's approach: a `Mockery` represents "its context—the neighboring objects it will communicate with" (p. 336), which matches the notion of context developed in the design chapters. The appendix converts the afterword's ideas into moves: count invocations, order, condition on state, describe arguments by constraints. It serves to read and reread jMock test code, and to check that an expectation really says what it claims to say — not to learn when to mock.

## Appendix B — Writing a Hamcrest Matcher (p. 343-345)

### What it covers

The starting point is a lack: Hamcrest 1.2's matcher library does not always allow expressing precisely what you want, and then you must write your own. The appendix defines the contract — `Matcher` extends `SelfDescribing`, with `matches()` and `describeMismatch()` — and states the two functions of a matcher: say whether the value satisfies the constraint, and produce a readable description for the failure message (p. 343).

The example is a `StringStartsWithMatcher`, usable as `assertThat(someString, startsWith("Cheese"))`, with the transparency argument: "there is no visible difference between built-in and third-party matchers at the point of use" (p. 343). The recipe boils down to four points. Extend `TypeSafeMatcher<String>` rather than implement the interface, to benefit from null checking, typing, and template methods [Gamma94] (p. 344, n. 1: the base class allows adding methods without breaking implementations). Implement `matchesSafely`, `describeTo`, and `describeMismatchSafely`. Follow the grammar common to JUnit and jMock messages: a description that completes the sentence "expected *description* but it *mismatch-description*" works in both, for example "expected a string starting with 'Cheese' but it started with 'Bananas'" (p. 345). Add a factory method (`aStringStartingWith`) so the test reads well (p. 345).

The most important constraint is stated without nuance: matchers must be stateless, because "jMock gives no guarantees of when and how many times it will call the matchers", including after an expectation has already been satisfied (p. 344). To maintain state in reaction to an invocation, you must write an `Action`, not a `Matcher`. It is a real trap, and the appendix clearly points it out.

### What it does not cover

A single type of matcher, on strings. Nothing on composite matchers, collections, arrays, generic types other than `String`. Nothing on how to test the matcher itself. Nothing on combination with `Sequence`/`States`, nor on performance, nor on where the code goes (which package, what visibility). Nothing on Hamcrest beyond 1.2: package and base class names may have changed, and the appendix must not be taken for an up-to-date reference. A drafting hesitation is also noted: the text announces a factory function `startsWith()` then names it `aStringStartingWith()` (p. 344-345).

### What it is for in the approach

It completes Appendix A at the exact point where expectations become unreadable: when an argument cannot be described by a value nor by a standard matcher. It also materializes a conviction of the book — a test must explain its failure — by showing that this requirement extends beyond the provided assertions. It is mechanics, but in the service of a design argument: a clear message is worth a debugging session.

## The bibliography as a map of influences (p. 347-348)

Thirty-four entries, without annotation or commentary: bibliographic references in the strict sense, with ISBN or URL, from [Abelson96] to [Yourdon79]. The reader must therefore reconstruct filiations from titles and references in the text. Three families take shape.

**Testing and agility.** Beck99 (*Extreme Programming Explained*) and Beck02 (*Test Driven Development: By Example*) for the foundation; Meszaros07 (*xUnit Test Patterns*) for the vocabulary of doubles and fixtures; Feathers04 for legacy code; the founding papers [Mackinnon00], [Freeman04], [Freeman06] for the history told in the afterword. On the process side: Cockburn04 (*Crystal Clear*), Cohn05, Schwaber01, Shore07, Hunt99.

**Object design.** Gamma94 for patterns, Martin02 and Meyer91 for principles, Wirfs-Brock03 for roles and responsibilities — the title closest to "Mock Roles not Objects" —, Evans03 for the domain model, Fowler99 and Kerievsky04 for refactoring, Woolf98 for Null Object, Lieberherr88 for the Law of Demeter, the theoretical background closest to "no getters".

**More distant sources.** Abelson96 and Graham93 for programming as expression, Kernighan76 for tooling, Kay98 (a message to the Squeak list) for object design as message exchange, Yourdon79 for structured design, Gall03 (*The Systems Bible*) for systemic humor, Magee06 for concurrency, Cockburn08 for hexagonal architecture, Demeyer03 for reengineering. Two technical testing entries complete it: Mugridge05 and [LIFT] for Fit, Schuh01 for the ObjectMother pattern. Finally [Begel08], a SIGCSE study on new graduates' difficulties, is the only empirical study in the academic sense on the list.

What this map says: the book sits at the crossroads of TDD, patterns, and responsibility-driven design, with a culture of languages (Lisp, Smalltalk, Eiffel) that explains the insistence on messages and expressiveness. What it does not say: no entry refers to a critique of mocks, nor to the "mockist" versus "classicist" debate, nor to jMock or Hamcrest documentation. The bibliography is therefore that of an agreement, not of a controversy.

## What the book asserts without proving

**Dating and authorship.** The narrative rests on a participant's memory: no archives, no emails, no dated versions of the Connextra code. "Late 1999" and the Archway roundabout are plausible landmarks, not evidence. Attributions are themselves partial: the name comes from Peter Marks, `ExpectationCounter` from Tung Mac, "Only mock types you own" from Joe Walnes, but the essentials are drowned in a collective "we". Note 6 on Java 1.1 contradicts the text's chronology, which confirms that dates are not reliable in detail.

**Reception.** "For some it was revolutionary, for others it was unnecessary overhead" (p. 331) is supported by no citation, no review, no measurement. The disagreement is mentioned then closed by a technical explanation (Java reflection), which is plausible but not demonstrated.

**Effect on quality.** That the technique "helped our junior developers write better object-oriented code" (p. 331) is an author's impression. No comparison, no indicator, no study. The afterword itself does not claim to measure, but it suggests causality: getters removed, therefore better design.

**Superiority of the approach.** Neither the afterword nor the appendices compare mocks to a seriously characterized alternative. "Unnecessary overhead" is mentioned as someone else's opinion, never discussed on the merits: neither the maintenance cost of expectations, nor the fragility of tests coupled to implementation, nor the debate on where to place the assertion is addressed in these pages. The afterword recounts an adoption, not a validation.

**Tool choice.** Appendix A states that jMock2 is the book's framework without justifying that choice against EasyMock, yet cited in a note (p. 331). It is an author's choice presented as obvious.

**The map of influences.** The bibliography is not annotated: asserting that such a work influenced such a chapter is the reader's inference. The presence of [Kay98] or [Lieberherr88] signals intellectual proximity, not demonstrated filiation.

**Universality of the heuristics.** "Only mock types you own" and "no getters" are practical rules, stated as principles. They work in a context — owned interfaces, dependency injection, Java — that the afterword does not discuss.

## What an agent can conclude, and what it cannot

**Can conclude.** That the distinction between the two uses of mocks is the most useful sorting point of these pages: speeding up a test (replacing a server, a database) is not the same as driving a design (choosing roles and interfaces). If, in a codebase, mocks only serve to avoid an external dependency and tests only assert return values, then it is the first use, and the book's design arguments do not apply. The afterword provides this diagnosis in one sentence: many saw there only "a technique for speeding up unit tests" (p. 332).

**Can conclude** that "only mock types you own" is a review rule immediately applicable: a mock on a third-party type signals a misplaced boundary, and the adapter is missing. **Can conclude** that an incomprehensible test failure message is a clue to too many responsibilities (p. 332), which is checked in review. **Can conclude**, for tooling: the semantics of `allowing`/`ignoring` as stubs, the homogeneity requirement values/matchers, the `Sequence` (order) vs `States` (condition) distinction, and the absolute statelessness constraint of jMock matchers (p. 344). **Can conclude** that a matcher must complete the sentence "expected … but it …" to work in JUnit as in jMock (p. 345). **Can situate** the book in a tradition — TDD, patterns, roles, messages — from the bibliography, provided this is presented as a declared neighborhood.

**Cannot conclude** that mocks produce better designs: no proof is provided, and the book itself does not produce any here. **Cannot** reconstruct exact authorship or dates: the narrative is a testimony, with at least one dating inconsistency. **Cannot** treat the afterword as a report on the debate: critiques are neither named nor cited, and the disagreement is closed too quickly. **Cannot** deduce from the bibliography that a work was read, used, or decisive — the absence of annotations forbids that step. **Cannot** use Appendix A as an API reference: it is partial, dated (JUnit 4.6, `Rule` announced as coming, p. 336), and contains at least two typos in its main example; jMock's current API may differ. **Cannot** use Appendix B as a modern Hamcrest guide: it documents Hamcrest 1.2, a single matcher type, and says nothing about later versions or current packages. **Cannot** claim that the examples compile.

**Finally, a caution rule for citation.** These pages are good to cite for history and for maxims ("No Getters! Period!", "Only mock types you own", "Mock Roles not Objects"), poorly for dates and figures. A report that repeats "late 1999" or "Java 1.1" without reservation turns a memory into a fact; it is better to write "according to Mackinnon's account" and refer to the page.
