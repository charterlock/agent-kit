# Catalog of TDD patterns

Section III of the book (p. 95-128). Beck presents it as a collection of **"greatest hits"**, not as an exhaustive catalog:

> "Some of the patterns are TDD tricks, some are design patterns, and some are refactorings." (p. 95)

Invariant format: **name**, a one-line definition posed as an answer to a question, then development. Patterns are classified here by **use**, not by the book's order.

**Fidelity warning.** Several manuscript entries have **no body text**: `Command`, `Template Method`, `Composite`, `Pluggable Object`, `Imposter` (p. 121-123), `Extract Method`, `Inline Method`, `Extract Interface`, `Move Method` (p. 126), and `Pluggable Selector` appears nowhere outside mentions in the xUnit chapter. These entries are marked `[illegible text]` and are **not** documented by extrapolation.

## Decision table — which pattern now?

| Situation | Pattern | File / section |
|---|---|---|
| I am starting a feature | **Test List**, then **Starter Test** | below |
| I don't know which test to take next | **One Step Test** | below |
| My test is too big and I am losing green | **Child Test** | below |
| I don't know how to implement | **Fake It** | below |
| The design is unclear, I need two examples | **Triangulate** | below |
| The implementation is obvious | **Obvious Implementation** | below |
| I must handle a collection | **One to Many** | below |
| I depend on a database, a service, a clock | **Mock Object** | below |
| I want to verify that an object **talks** to another | **Self Shunt** | below |
| I want to verify the **order** of calls | **Log String** | below |
| I must test a rare error path | **Crash Test Dummy** | below |
| A defect is reported | **Regression Test** | below |
| An idea distracts me | **Another Test** | below |
| I am stuck or tired | **Break**, then **Do Over** | below |
| My session ends | **Broken Test** (solo) / **Clean Check-in** (team) | below |
| Two pieces of code look alike | **Reconcile Differences** | below |
| I must change part of a method | **Isolate Change** | below |
| I am changing data representation | **Migrate Data** | below |
| A method has too many parameters and local variables | **Method Object** | below |
| A parameter crosses several methods | **Method Parameter to Constructor Parameter** | below |

---

# A. Test patterns

## Test (p. 96-97)

> "**How do you test your software? Write an automated test.**"

"No programmers release even the tiniest change without testing, except the very confident and the very sloppy." The distinction posed is between **testing a change** and **having tests**.

**Influence diagrams** (see `05-mastering-and-limits.md`): the vicious loop is Stress →(negative) Testing →(negative) Errors →(positive) Stress. Breaking out consists in replacing "testing" with "**automated testing**": Stress →(positive) Automated Testing →(negative) Errors.

> "The second picture isn't guaranteed. If the stress level rises high enough, it breaks down. However, with the automated tests you have a chance to choose your level of fear." (p. 97)

## Isolated Test (p. 97)

> "**How should the running of tests affect each other? Not at all.**"

Origin story: GUI tests by recording/replaying keystrokes, run at night, with "a neat stack of paper on my chair" in the morning. Good day: one sheet "nothing broke". Bad day: one sheet per broken test. "I began to dread days when I saw a pile of paper on my chair."

Two lessons:

1. Make tests **so fast** that you run them yourself, often.
2. A pile of paper did not mean many problems: **a single test broken early** left the system in an unpredictable state for the next one.

Workaround tried and **abandoned**: restarting the system between each test — too long.

> "tests should be able to ignore each other completely. If I had one test broken, I wanted one problem. If I had two tests broken, I wanted two problems." (p. 97)

**Consequences of isolation**:

- **Order independence**: any subset of tests can be taken.
- **Design effort**: "you have to work, sometimes work hard, to break your problem into little **orthogonal dimensions**, so setting up the environment for each test is easy and quick."
- **Design benefit**: "Isolating tests encourages you to compose solutions out of many highly cohesive, loosely coupled objects. I always heard this was a good idea… but I never knew exactly how to regularly achieve high cohesion and loose coupling until I started writing isolated tests." (p. 97)

## Test List (p. 97-98)

> "**What should you test? Before you begin, write a list of all the tests you know you will have to write.**"

Principle: "never take a step forward unless we know where our foot is going to land".

**Vicious memory loop**: keeping the list in one's head → more experience → more things to do → less attention → less accomplished → more things to do. "Just ignoring random items on the list and programming at whim did not appear to work to break this cycle."

**Actual practice**: a sheet next to the computer for the next few hours, a longer-term list pinned to the wall. Each new item is consciously arbitrated: list **now**, list **later**, or "doesn't really need to be done at all".

**Content in three passes** (p. 98):

1. "examples of **every operation** that you know you need to implement";
2. "for those operations that don't already exist, put the **null version** of that operation";
3. "list all the **refactorings** that you think you will have to do to have clean code at the end of this session".

**Why not simply implement as you go**:

- each implemented test is "**a bit of inertia**" when refactoring;
- with ten broken tests, "you are a long way from the green bar".

**Decisive analogy**: careful climbers keep "three out of your four hands and feet attached at any one time". "The extreme form of TDD, where you are **never more than one change away from a green bar**, is like that three out of four rule."

**Life of the list**: implementation suggests new tests → note them. Same for refactorings: "'This is getting ugly.' '<sigh> Put it on the list. We'll get to it before we check in.'" At the end of the session, what remains must be handled.

> "I can't recall ever moving a test case to the 'later' list. If I can think of a test that might not work, nothing is more important than getting it to work." (p. 98)

## Test-First (p. 98-99)

> "**When should you write your tests? Before you write the code that is to be tested.**"

Abrupt assertion: "**You won't test after.**" Two undeveloped needs: "You need a way to think about design / You need a method for scope control".

"Usual" diagram: Stress →(negative) testing →(negative) Stress. "The more stress you feel, the less likely you are to test enough. When you know you haven't tested enough, you add to your stress. Positive feedback loop."

Reversal: with the "always test first" rule, the diagram becomes a **virtuous circle**. Honest reservation: "There are lots of other elements feeding into stress, however, so the tests must live in other virtuous cycles or they will be abandoned when stress increases enough." (p. 99)

## Assert First (p. 99-100)

> "**When should you write the asserts? Try writing them first.**"

Self-similarity at three levels:

- "Where should you start building a system? With the **stories** that you will be able to tell about the system when it is done."
- "Where should you start writing a bit of functionality? With the **tests** that will run when it is done."
- "Where should you start writing a test? With the **asserts** that will pass when it is done."

Origin: **Jim Newkirk**. Effect: "a powerful **simplifying** effect". A test solves several problems at once:

- Where does the functionality go?
- What names?
- How to verify the right answer?
- **What is the right answer?**
- What other tests does this test suggest?

The two **separable** problems are "what is the right answer?" and "how am I going to check?".

**Socket example** (p. 99-100), built bottom-up from the assertion:

```java
testCompleteTransaction() {
    ...
    assertTrue(reader.isClosed());
    assertEquals("abc", reply.contents());
}
```

Then `Buffer reply = reader.contents();`, then `Socket reader = Socket("localhost", defaultPort());`, then `Server writer = Server(defaultPort(), "abc");` at the top.

> "Now we may have to adjust the names based on actual usage, but we have created the outlines of the test in teensy tiny steps, informing each decision with feedback within seconds."

## Test Data (p. 100-101)

> "**What data do you use for test-first tests? Use data that makes the tests easy to read and follow.**"

> "You are writing tests to an audience. Don't scatter data values around just to be scattering data values around. If there is a difference in the data, it should be meaningful. If there isn't a conceptual difference between 1 and 2, use 1."

Guardrail: "Test Data isn't a license to stop short of full confidence. If your system has to handle multiple inputs, your tests should reflect multiple inputs."

**Alternative: Realistic Data**, useful in three cases:

- testing real-time systems from **external event traces**;
- comparison with a previous system (**Parallel Testing**);
- refactoring a **simulation** from which the same answers are expected, "particularly if floating point accuracy may be a problem".

## Evident Data (p. 101)

> "**How do you represent the intent of the data? Include expected and actual results in the test itself, and try to make their relationship apparent.**"

> "You are writing tests **for a reader, not just the computer**."

**Exchange example**: 1.5% commission, USD→GBP rate of 2:1, 100 USD → 49.25 GBP.

Opaque version:

```java
bank.addRate("USD", "GBP", STANDARD_RATE);
bank.commission(STANDARD_COMMISSION);
Money result = bank.convert(new Note(100, "USD"), "GBP");
assertEquals(new Note(49.25, "GBP"), result);
```

Evident version:

```java
bank.addRate("USD", "GBP", 2);
bank.commission(0.0015);
Money result = bank.convert(new Note(100, "USD"), "GBP");
assertEquals(new Note(100 / 2 * (1 - 0.0015), "GBP"), result);
```

> "**Draw lines from the source data to the assertion data.**" (p. 101)

**Beneficial side effect**: "it makes programming easier. Once we've written the expression in the assertion, **we know what we need to program**."

**Question left open**: "Evident Data seems to be an exception to the rule that you don't want magic numbers in your code. Why is this?" (p. 101)

---

# B. Implementation strategies

Framing: "TDD is **not** about blindly following a set of rules for how to program. It is about **intelligently choosing the size of your programming steps and the amount of feedback** depending on conditions. The patterns in this section are all ways of **taking small steps forwards**." (p. 102)

Warning: "programmers practicing TDD consistently report that they take smaller and smaller steps over time. Your brain is likely to suffer the same rot if you continue."

## Fake It ('Til You Make It) (p. 102-103)

> "**What is your first implementation once you have a broken test? Return a constant.** Once you have the test running, gradually transform the constant into an expression using variables."

xUnit sequence:

```java
return "1 run, 0 failed"
// →
return "%d run, 0 failed" % self.runCount
// →
return "%d run, %d failed" % (self.runCount, self.failureCount)
```

**Climbing metaphor**: "Fake It is a bit like **driving a piton above your head** when you are climbing a rock. You haven't really gotten there yet (the test is there but the code structure is wrong). However, when you do get there, you know you will be safe."

**Two effects**:

- **Psychological** — "Having a green bar is completely different than not having a green bar. When the bar is green, you know where you stand."
- **Scope control** — "Starting with one concrete example and generalizing from there prevents you from prematurely confusing yourself with extraneous concerns."

**Legitimacy**: "Does Fake It violate the rule that says you don't write any code that isn't needed? I don't think so, because in the refactoring step you are eliminating duplication of data between the test case and the code." (p. 102)

**`MyDate` example** (credited to Dierk König):

```java
assertEquals(new MyDate("28.2.02"), new MyDate("1.3.02").yesterday());
public MyDate yesterday() { return new MyDate("28.2.02"); }
```

Moving the duplication:

```java
return new MyDate(new MyDate("31.1.02").days() - 1);
return new MyDate(this.days() - 1);
```

> "**Not everyone is convinced by this bit of sophistry**, which is why you can Triangulate, at least until you are sick of it." (p. 103)

## Triangulate (p. 103-104)

> "**How do you most conservatively drive abstraction with tests? Only abstract when you have two or more examples.**"

```java
public void testSum() { assertEquals(4, plus(2, 2)); }
private int plus(int augend, int addend) { return 4; }
```

Then second example, with explicit care: "We were careful to give **the two parameters different values** in the second example, so we couldn't self-righteously claim we only needed one parameter."

```java
assertEquals(7, plus(3, 4));
private int plus(int augend, int addend) { return augend + addend; }
```

**Appeal and flaw**:

> "Triangulation is attractive because the rules for it seem so clear. The rules for Fake It… seem a bit vague and subject to interpretation." But: "While they seem simple, **the rules for triangulation create an infinite loop**. Once we have the two assertions and we have abstracted the correct implementation for plus, we can delete one of the assertions on the grounds that it is completely redundant with the other. If we do that, however, we can simplify the implementation of plus() to just return a constant, which requires us to add an assertion." (p. 104)

Actual usage: "I only use triangulation when I'm really, really unsure about the correct abstraction for the calculation. Otherwise I rely on either Obvious Implementation or Fake It."

## Obvious Implementation (p. 104)

> "**How do you implement simple operations? Just implement them.**"

> "Fake It and Triangulation are teensy-weensy tiny steps. Sometimes **you are sure** you know how to implement an operation. **Go ahead.**"

Guardrail: "**If I noticed I was getting surprised by red bars, I would go to smaller steps.**"

> "Keep track of how often you get surprised by red bars using Obvious Implementation. You want to maintain that red/green/refactor rhythm. Obvious Implementation is **second gear**. Be prepared to **downshift** if your brain starts writing checks your fingers can't cash."

## One to Many (p. 104)

> "**How do you implement an operation that works with collections of objects? Implement it without the collections first, then make it work with collections.**"

The development is **truncated** on p. 104: "We can start with one:" `[illegible text]`. The announced example (sum of an array) is not in this file.

---

# C. Process patterns

Header: "These patterns are about when you write a test, where you write tests, and when you stop." (p. 106)

## One Step Test (p. 106)

> "**Pick a test that will teach you something and that you are confident you can implement.**"

Each test represents **one** step. Example list: Plus, Minus, Times, Divide, Plus like, Equals, Equals null, Null exchange, Exchange one currency, Exchange two currencies, Cross rate.

> "There is no right answer." What is a step for Beck is "one tenth of a step" for an experienced reader. The criterion is idiosyncratic: Beck walks the list thinking "that's obvious, that's obvious, I have no idea, obvious, what was I thinking about with that one, ah, this one I can do" — and implements that one.

If no test represents a step, **add** tests that would progress toward the existing items.

**Consequence for metaphors** (p. 106-107): neither top-down nor bottom-up usefully describes the process. The retained formulation is **known-to-unknown**: you rely on knowledge and experience, and expect to learn along the way.

## Starter Test (p. 107)

> "**Start by testing a variant of an operation that doesn't do anything.**"

Reasoning: the first question about a new operation is "Where does it belong?". A "realistic" test makes you solve several problems at once:

- where the operation goes;
- which inputs are correct;
- which output corresponds to those inputs.

> "Answering these questions will leave you too long without feedback. Red/green/refactor, red/green/refactor. You want that loop to be minutes."

**Polygon reducer case**: input = mesh of polygons; output = mesh describing the same surface with fewer polygons. "How can I test-drive this problem since getting a test to work requires reading Ph.D. theses?" Answer:

- the output must be identical to the input (some configurations are already normalized);
- the input must be as small as possible: a single polygon, or even an empty list.

> "Bing! First test is running."

**Articulation with One Step Test**: choose an instructive Starter Test but one you are **certain** will pass quickly. If it is the Nth implementation of the same kind, take a test requiring "an operation or two". If it is the first time and it is "hairy and complicated", take "a little courage pill immediately" — a tiny step to get green right away.

## Explanation Test (p. 108)

> "**Ask for and give explanations in terms of tests.**"

Being alone doing TDD is frustrating; over time, fewer integration problems and defects in tested code, simpler designs.

> "Beware the enthusiasm of the newly converted. Nothing will stop the spread of TDD faster than pushing it in people's faces."

Two moves:

- **ask**: "Let me see if I understand what you're saying. For example, if I have a Foo like this and a Bar like that then the answer should be 76?"
- **give**: describe the existing system with one case, then the desired behavior with another.

Applicable at a higher level: converting a sequence diagram, with permission, into a test case containing all externally visible objects and messages.

## Another Test (p. 108)

> "**When a tangential idea arises, add a test to the list and go back to the topic.**"

Digression can be a discovery method, but most often it is an **escape**: "Retreating to hummingbird conversation is a way of avoiding work (and maybe the fear that goes along with it.)"

Rule: new ideas are welcomed "with respect, but not allowed to divert my attention"; you write them on the list and resume.

## Regression Test (p. 108-109)

> "**Write the smallest possible test that fails, and that once it runs, the defect will be repaired.**"

Regression tests are those that, "with perfect foreknowledge, you would have written when coding originally". With each regression test, ask how you could have known to write it from the start.

Two levels of value:

- at application level, the test gives users a way to talk concretely about what is wrong;
- at fine level, it improves **your** practice: the report speaks of a "bizarre large negative number" → the lesson is to think of integer overflow from the Test List on.

Cost: "You may have to refactor the system before you can easily isolate the defect." The defect is then a message from the system: "You aren't quite done designing me yet."

## Break (p. 109-110)

> "**Take a break.**"

> "Take a drink, take a walk, take a nap. Wash your hands clean of your emotional commitment to the decisions you just made and the characters you typed."

Often distance suffices: the idea arrives ("I haven't tried it with the parameters reversed!") — take the break anyway.

**Shower Methodology** (Dave Ungar): "If you know what to type, type. If you don't know what to type, take a shower." Beck: many teams would be "happier, more productive, and smell a whole lot better".

**Positive feedback loop**: "Fatigue negatively affects judgement which negatively affects fatigue." You break out through an external element, at four scales: water bottle (hours), evening commitments (day), weekend commitments (week), mandatory vacation (year). Beck cites the French example: two contiguous weeks are not enough; "three weeks, or better four, are necessary for you to be your most effective the rest of the year".

**Accepted reversal**: sometimes you must "press on, push through it". But macho culture makes the advice useless.

## Do Over (p. 110)

> "**Throw away the code and start over.**"

Signs: code that was fine an hour ago is a disaster, impossible to make the next test pass, twenty more tests identified.

> "The one time I pressed on regardless, I had to throw away 25 pages of manuscript because it was based on an obviously stupid programming decision."

Changing pair partner is a good trigger: the new partner, "completely uninvested in the mistakes you've made", can say "I'm terribly sorry for being so dense, but what if we started like this…".

## Cheap Desk, Nice Chair (p. 110-111)

> "**Get a really nice chair, skimping on the rest of the furniture if necessary.**"

> "You can't program well if your back hurts."

Criticism of organizations that spend $100,000 a month on a team and not $10,000 on chairs. For pair programming: clear the desk, each partner comfortably seated when driving. Manfred Lange: "cheap/slow/old" machines for email, "the hottest possible machines for shared development".

---

# D. Test techniques

## Child Test (p. 111)

> "**Write a smaller test case that represents the broken part of the bigger test case. Get the smaller test case running. Reintroduce the larger test case.**"

> "The red/green/refactor rhythm is so important for continuous success that when you are at risk of losing it, it is worth extra effort to maintain it. Even ten minutes with a red bar gives me the willies."

Procedure: learn the lesson ("Why was it too big? What could I have done differently that would have made it smaller? How am I feeling right now."), then delete the faulty test and start again.

**Admission**: "Sometimes I don't even bother to delete the offending test. Shhhhh… Do as I say, not as I do." Beck lives with two broken tests for a few minutes; he concedes it may be "a holdover from my bad old test-last-if-ever days".

## Mock Object (p. 111-112)

> "**Create a fake version of the resource that answers constants.**"

> "There is at least a book's worth of material in Mock Object, but this will serve as an introduction."

Canonical example: the database — slow to start, hard to keep clean, dependent on a network location if remote, "a fertile source of error in development".

Form: `MockDatabase` with `expectQuery(...)` and `returnResult(new String[] {"Order 2", "Order 3"})`. If the expected query does not arrive, exception; otherwise, returns a fake result built on constants.

**When**: costly, slow, non-deterministic or distant dependency.

**Benefits**: performance, reliability, **readability**. "You can read the test above from one end to another." Counter-example: a test database full of realistic data where "when you see that a query should have resulted in 14 replies, you have no idea why 14 is the right answer".

**Cost 1**: "One of the costs of using mocks is you can't easily store expensive resources in global variables (even if they masquerade as singletons)." The resource must be passed as a parameter everywhere. Story: with Massimo Arnoldi, exchange rates in a global variable; decision one morning to pass the `Exchange` object everywhere; "we added a parameter to ten or fifteen methods, and cleaned up other aspects of the design along the way".

**Claimed side effect**: "Mocks will encourage you down the path of carefully considering the visibility of every object, reducing the coupling in your designs."

**Cost 2 (risk)**: "what if the mock doesn't behave like the real object?" Mitigation: a test suite for the mock, reapplied to the real object when available.

## Self Shunt (p. 112-113)

> "**Have the object under test communicate with the test case instead of with the object it expects.**"

Context: dynamic update of the green bar; an object plugged into the `TestResult` would be notified (test started, failure, suite start/end).

First version: a `ResultListener` class with a counter, then a test that creates the listener, attaches it, runs a test and checks `1 == listener.count`.

Self Shunt version: the test case **is** the listener (`result.addListener(self)`, `self.count`, plus a `startTest` method on the test class).

**Benefit**: readability and **symmetry**. "The count was 0, and then it was 1. How did it get to be 1? Someone must have called startTest()." In the first version, the 0 is set in one class and the 1 expected in another.

**Cost / condition**: "Self Shunt may require that you use Extract Interface to get an interface to implement." Observation: "interfaces extracted for shunts tend to get their third and subsequent implementations soon thereafter".

**Static typing cost**: in Java, you must implement **all** operations of the interface, even empty ones, hence the value of narrow interfaces; in optimistic typing, only the operations used are needed.

## Log String (p. 114)

> "**Keep a log in a string, and append to the string when a message is called.**"

Beck relativizes: "This is just a handy little trick, hardly worth a pattern of its own, but I like it when the alternative is a bunch of flags getting set."

xUnit example: `WasRun` logs into `self.log`; the assertion compares `"setUp testMethod tearDown " == test.log`.

**When**: implementing Observer with ordered notifications. If order does not matter, keep a **set** of strings and compare sets.

**Combination**: works well with Self Shunt.

## Crash Test Dummy (p. 114-115)

> "**Invoke it anyway with a special object that throws an exception instead of doing real work.**"

Premise: "Code that isn't tested doesn't work. This seems to be the safe assumption." Should error conditions be tested? "Only if you want them to work."

Example: disk full. Rather than filling the file system, simulate. "'Fake it' doesn't sound dignified, does it? We'll simulate it."

Implementation: `FullFile extends File` whose `createNewFile()` throws `IOException`. Test: `saveAs(f)` in a `try`, `fail()` afterward, `catch (IOException e) {}`.

**Difference from Mock Object**: "A Crash Test Dummy is like a Mock Object, except you don't need to Mock up the whole object."

## Broken Test (p. 115)

> "**Leave the last test broken.**"

Source: Richard Gabriel and the trick of ending a writing session **mid-sentence**. Application: finish by writing a test case and running it to be sure it **fails**. On return: obvious starting point, concrete bookmark, and making that test pass is quick.

> "It doesn't [bother me], I think because I know that the program isn't finished. A broken test doesn't make the program any less finished, it just makes the status of the program manifest."

## Clean Check-in (p. 116)

> "**Leave all the tests running.**"

Epigraph: "'Do I contradict myself? Tough.' –Bubba Whitman, Walt's stevedore brother" — accepted contradiction with Broken Test.

In a team, you do not know what happened to the code since last time; you must start again "from a place of confidence and certainty".

> "**Therefore**, always make sure all the tests are running before you check in your code."

The announced Ant script is **absent** from the file, replaced by "Help!!!". `[illegible text]`

What to do if a test in the integration suite is broken at check-in?

- "The simplest rule is to just throw away your work and start over." The broken test proves you did not know enough to program what you just programmed. Side effect: you check in more often.
- "Slightly more libertine" variant: leave a chance to fix, give up after a few minutes.
- Forbidden: "commenting out tests to make the suite pass is strictly verboten, and grounds for some serious beer purchasing at that Friday late afternoon's offsite planning meeting."

---

# E. Using xUnit

## Assertion (p. 116-117)

> "**Write boolean expressions that automate your judgment about whether the code worked.**"

> "If we are going to make the tests fully automated, every bit of human judgment has to be taken out of the evaluation of the results."

> "**Be specific**—assertNotNull(result) can be satisfied by almost any code."

**Black box**: example of a `Contract` whose `Status` is `Offered` or `Running`. Testing `assert(contract.status.class = Running)` tests the current implementation; if the status became a boolean, the test would break. Alternative: ask for the actual start date, which throws an exception if the status is `Offered`.

Accepted position: "I'm aware that I am swimming against the tide in insisting that all tests be written using only unprotected protocol."

> "**Wishing for white box testing is not a testing problem, it is a design problem.** Any time I want to use a variable as a way of checking to see whether code ran correctly or not, I have an opportunity to improve the design."

Reversal: "if the design idea doesn't come, it doesn't come. I'll check the variable, shed a tear, make a note to come back on one of my smarter days, and move on."

**Failure messages**: in JUnit, the message is an optional **first** parameter. "I know, optional parameters are supposed to come at the end, but we tried it that way and it didn't work." Some teams require a message on every assertion; "Try it both ways".

## Fixture (p. 117-118)

> "**Convert the local variables in the tests into instance variables. Override setUp() and initialize those variables.**"

**Explicit trade-off**, written as a revision note: "Talk about the tradeoff, where you have a bunch of implicit state, so you can't just read the tests in isolation any more. Writing tests is faster, but reading them requires establishing context first."

**Point "one of the most confusing parts of xUnit"**: the relationship between `TestCase` classes and instances. Each new fixture type = a new `TestCase` subclass. Each instance is created, used once, then discarded. Consequence: "there is no simple relationship between test classes and model classes". In practice, roughly as many test classes as model classes, "but not because for each and every model class you write one and only one test class".

## External Fixture (p. 118-119)

> "**Override tearDown() and release the resources.**"

Goal: "the goal of each test is to leave the world in exactly the same state as before it ran".

Naive version with `try/finally` in each test, then in the fixture. Three reproaches:

1. "that pesky duplication of the finally clause telling us that we are missing something in the design";
2. error-prone method — easy to forget;
3. "three lines of noise in the test".

Solution: xUnit guarantees `tearDown()` is called after the test method, **except** if `setUp()` fails, in which case `tearDown()` is not called. Hence `setUp` opens, `tearDown` closes.

## Test Method (p. 119)

> "**As a method (whose name begins with 'test' by convention.)**"

## Exception Test (p. 119)

> "**Catch expected exceptions and ignore them, failing only if the exception isn't thrown.**"

```java
try { findRate("USD", "GBP"); fail(); }
catch (IllegalArgumentException expected) {}
```

> "Notice that we are careful only to catch the particular exception we expect, so if the wrong kind of exception is thrown, we will also be notified."

## AllTests (p. 119-120)

> "**Make a suite of all the suites, one for each package and one aggregating the package tests for the whole application.**"

> "This is really a JUnit idiom, and one that is only necessary because the version of JUnit (3.7 at the time of this writing) doesn't support collecting bunches of tests automatically."

Each package declares an `AllTests` class with a static `suite()` method returning a `TestSuite`, plus a `main()`.

---

# F. Design patterns

Beck warns: this section is not a course in design patterns.

## Null Object (p. 120-121)

> "**Create an object representing the special case. Give it the same protocol as the regular objects.**"

`java.io.File.setReadOnly()` example: `SecurityManager security = System.getSecurityManager(); if (security != null) { security.checkWrite(path); }`. Beck notes **18** places in `java.io.File` where the same test appears. "While I appreciate their diligence in making files safe for the world, I'm also a bit nervous. Are they careful to always check for a null?"

Solution: a `LaxSecurity` class whose `checkWrite(String path)` does nothing. `getSecurityManager()` returns `security != null ? security : new LaxSecurity()`. Client code gets simpler.

**Cost, quantified by Erich Gamma**: during an OOPSLA debate on JHotDraw, Beck "was ahead on points" until Gamma objected that Null Object cost "around 10 lines of code, for which we would get to eliminate 1 conditional". "I hate those late round TKOs."

## Collecting Parameter (p. 121)

> "**Add a parameter to the operation in which the results will be collected.**"

Example: `java.io.Externalizable`, whose `void writeExternal(ObjectOutput out)` writes an object **and all objects it references**. The `ObjectOutput` parameter serves as collector.

## Value Object (p. 122-123)

> "**Set their state when they are created and never change it. Operations on the object always return a new object.**"

Context: "Objects are wonderful. I can say that here, can't I?" But the **aliasing** problem: I compute the area of a `Rectangle`, lend the rectangle, it is modified behind my back, my area is stale.

Two outcomes set aside with their cost:

1. always copy — "can get expensive in time and space", and ignores cases where you **want** to share changes;
2. Observer — "can make control flows difficult to follow, and the logic for setting up and removing the dependencies gets ugly".

Third outcome: remove "change over time". "There can be no hidden changes to a shared object if there are no changes."

**Smalltalk illustration**: `a := 2. b := a. a := a bitAt: 2 put: 1.` gives `a => 6`, `b => 2`. "Because Integers are really values masquerading as objects."

**Cost**: "every operation has to return a fresh object, leaving the original unchanged. Users have to be aware they are using a Value Object and store the result." Allocations can cause performance problems, to be handled "like all performance problems, when you have realistic data sets, realistic usage patterns, profiling data, and complaints about performance".

**When**: "whenever I have a situation that looks like algebra—geometric shapes being intersected and unioned, unit values where units are carried around with a number, symbolic arithmetic". And: "Any time Value Object makes the least sense I try it, because it makes reading and debugging so much easier."

**Constraint**: "All Value Objects have to implement equality (and in many languages by implication they have to implement hashing.)"

## Entries without body text (p. 121-123)

`Command`, `Template Method`, `Composite`, `Pluggable Object`, `Imposter`: **titles only**, content absent. `[illegible text]`

`Pluggable Selector` is mentioned in the xUnit chapter (p. 79) but has **no entry** in this section.

---

# G. Refactorings

Header: "There is a brief description of how to accomplish each refactoring in small steps. More importantly, each refactoring discusses why you might want to use it." (p. 123)

## Redefining refactoring in TDD (p. 123)

> "In TDD we use 'refactoring' in an interesting way. Usually, a refactoring cannot change the semantics of the program under any circumstances. In TDD, the circumstances we care about are the tests that are already passing."

Consequence: replacing constants with variables can be called a refactoring, because it does not change **the set of passing tests**.

> "The only circumstance under which semantics are preserved may actually be our one test case. Any other test case that was passing would fail. However, we don't have those tests yet, so we don't worry about them."

**Counterpart (duty)**: "This kind of weird 'refactoring with respect to tests' places a burden on you to have enough tests that as far as you know, a refactoring with respect to the tests is the same as a refactoring with respect to all possible tests, at least by the time you're done."

**Explicit prohibition**: "It's no excuse to say, 'I knew there was a problem, but the tests all passed so I checked the code in.' **Write more tests.**"

## Reconcile Differences (p. 123-124)

> "**Gradually bring them closer. Unify them only when they are absolutely identical.**"

Differentiation of refactorings: easy ones are "obvious"; others force examining control flow and values: "A long chain of reasoning leads you to believe that the change you are about to make won't change any answers. Those are the refactorings that enhance your hairline."

> "Such a leap of faith refactoring is exactly what we're trying to avoid with our strategy of small steps and concrete feedback."

**General principle**: "if you want to make a big change, think about how the last step of the change could be trivial, then work backwards."

Example: to remove several subclasses, the trivial last step is that a subclass be **empty**; then it is replaceable by the superclass. "One by one, empty out the subclasses and, when they are empty, replace references to them by references to the superclass."

**Manuscript note**: the code example is replaced by "I'm having trouble finding an example". `[illegible text]`

## Isolate Change (p. 124)

> "**First, isolate the part that has to change.**"

> "If you want to be absolutely sure you aren't changing anything accidentally (not that you'll be right always), before you change it, make a place for it."

Money example: `return new Note(source.amount / rate, currency)` becomes `return new Note(source.amount / findRate(), currency)` with `private int findRate() { return rate; }`.

**Surgical metaphor**: "all of the patient except the part to be operated on is draped". Beck concedes the analogy is debatable, but at operation time he is glad the surgeon can focus.

**Reversibility**: if the result is trivial, consider inlining and removing. "Don't make these changes automatically, however. Balance the cost of an additional method with the value of having an additional concept explicit in the code."

**Means**: "Extract Method (the most common), Extract Object, and Method Object."

## Migrate Data (p. 125-126)

> "**Temporarily duplicate the data.**"

**Internal → external version**:

1. add an instance variable in the new format;
2. assign it everywhere the old format is assigned;
3. use the new variable everywhere the old one is used;
4. remove the old format;
5. change the external interface to reflect the new format.

**API-first version**:

1. add a parameter in the new format;
2. translate from the new parameter to the old internal representation;
3. remove the old parameter;
4. replace uses of the old format with the new one;
5. remove the old format.

**Why**: "One to Many creates a data migration problem every time." Example: implementing `TestSuite` in One to Many. You start from a single `self.test`. Then: initialize `self.tests = []`; in `add`, do both `self.test = test` and `self.tests.append(test)`; loop `run` over `self.tests`. "For purposes of the current test cases this is a refactoring (it preserves semantics) because there is only ever one element in the collection." Finally remove `self.test`.

**Manuscript note**: "You can also use stepwise data migration when moving between equivalent formats with different protocols […] Would this make a better example, since the above example is duplicated elsewhere in the text?" — question left open.

## Method Object (p. 126-127)

> "**Make an object out of the method.**"

**How**:

1. create an object with the same parameters as the method;
2. turn local variables into instance variables;
3. create a `run()` method whose body is that of the original method;
4. in the original method, create the object and invoke `run()`.

**Why**:

- prepare for adding a **new type of logic**: first extract a Method Object from the first calculation style, write the new style with its own smaller-scale tests, then wire it in — "a single step";
- simplify code that does not yield to Extract Method: too many temporary variables and parameters, a signature so long that the extracted method "doesn't look any better than the original code". Method Object gives "a new namespace in which you can extract methods without having to pass anything".

## Add Parameter (p. 127)

> "**Adding a parameter to a method.**"

**How**:

1. if the method is in an interface, add the parameter to the interface first;
2. "Use the compiler errors to tell you what other code you need to change."

**Why**: it is often an **extension step** — the first test case passed without the parameter, but the new circumstance requires more information. It can also be part of a representation migration.

## Method Parameter to Constructor Parameter (p. 127-128)

> "**Move a parameter or parameters from a method to the constructor.**"

**How**:

1. add a parameter to the constructor;
2. add an instance variable of the same name;
3. assign it in the constructor;
4. convert references to the parameter to `this.parameter` one by one;
5. when no reference remains, remove the parameter from the method and all callers;
6. remove the now-superfluous `this.`;
7. rename properly.

**Why**: if the same parameter is passed to several methods of the same object, "you can simplify the API by passing the parameter once (eliminating duplication)". Reversible if the instance variable is used in only one method.

## Entries without body text (p. 126)

`Extract Method`, `Inline Method`, `Extract Interface`, `Move Method`: **titles only**. `[illegible text]`

`Extract Interface` is documented here only by reference from Self Shunt (p. 113).

---

# H. What the catalog does not say

- **No definitive rule for choosing between Fake It, Triangulate and Obvious Implementation.** Beck gives signals: frequent surprise by reds → downshift a gear; invisible refactoring → Fake It; uncertain abstraction → Triangulate.
- **No test pattern for integration, contract, property, or end-to-end testing.** The book stops at programmer tests.
- **No treatment of concurrency.** See `05-mastering-and-limits.md`.
- **No complete definition of the design patterns cited**: Null Object, Collecting Parameter and Value Object are covered; the others are referred to the literature.
