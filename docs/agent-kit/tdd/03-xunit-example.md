# The xUnit example — writing the tool with itself

Second section of the book (p. 76-94). Beck implements a test framework in **Python**, driving it with tests — hence using the framework he is writing. The announced metaphor: "performing brain surgery on yourself"; "It will get weird from time to time" (p. 78).

**Fidelity warning.** Beck announces that he cuts out trial and error: "I'll skip all the backtracking and boo-boos" (p. 78). He nevertheless admits two of them further on: two restarts from scratch on the bootstrap (p. 81). The markers `WasRun WasRun`, `W WasRun asRun` are revision annotations, not code.

## 1. What a test must be (p. 76-77)

TDD "requires not just any tests, but a special kind of test". The eleven required properties, with their justification:

| Property | Justification in the text |
|---|---|
| **Easy to write for programmers** | "The basic value system of TDDs is that code is king." End-of-day question: how much functionality did you make work? |
| **Easy to read for programmers** | "Unsynchronized documentation is scarce." A readable test is a second perspective on the code. |
| **Quick to execute** | "if the tests don't run fast, they won't get written". Any tool that requires starting the application is "probably doomed before we start". |
| **Order independent** | One broken test must not drag the others. |
| **Deterministic** | A test that sometimes passes gives **negative information**. Consequence: TDD is not suited to multi-thread synchronization parts. |
| **Piecemeal** | Tests must be writable a few at a time. |
| **Composable** | Tests must be runnable in any combination. |
| **Versionable** | Test source coexists with code. |
| **A priori** | A test must be writable **before** it can run. |
| **Automatic** | Without human intervention. The killer loop: stress ↑ → errors ↑ → stress ↑. Automation breaks the loop. |
| **Helpful when thinking about design** | A tool that operates **inside** the system's concepts helps design; a black-box tool cannot help structure the inside. |

**Eliminations** (p. 77): GUI tools, scripting-language tools and source hacks are eliminated "on one or more counts". They have their place in the tester's toolkit, but **are not suitable for TDD**.

### JUnit's five design decisions

1. "Tests are expressed in ordinary source code"
2. "The execution of each test is centered on an instance of a TestCase object"
3. "Each TestCase, before it executes the test, has the opportunity to create an environment for the test, and to destroy that environment when the test finishes"
4. "Groups of tests can be collected together, and their results of running them all will be reported collectively"
5. "We use the language's exception handling mechanism to catch and report errors"

## 2. The bootstrap problem (p. 78)

We write test cases to test a framework that will serve to write test cases. Therefore:

> "we will have to verify the operation of the first tiny step **by hand**" (p. 78)

Target interface: `TestCase("testMethod").run()`.

### Step 0 — the manual proto-test

```python
test = WasRun("testMethod")
print test.wasRun
test.testMethod()
print test.wasRun
```

Expected: `None` then `1`. Fails: the class does not exist. Beck comments: "(test-first, test-first)".

### Step 1 — the empty class

```python
class WasRun:
    pass
```

### Step 2 — the attribute

```python
class WasRun:
    def __init__(self, name):
        self.wasRun = None
```

Run: `None`, then error "`testMethod` does not exist". Comment: "(wouldn't it be great if your IDE noticed this, provided you with a stub, and opened up an editor on it? Nah, too useful…)" (p. 79)

### Step 3 — the empty method

```python
def testMethod(self): pass
```

→ `None`, `None`.

### Step 4 — the body

```python
def testMethod(self): self.wasRun = 1
```

→ green. "Now we have a bunch of refactoring to do, but as long as we maintain the green bar, we know we have made progress." (p. 79)

### Step 5 — the real interface `run()`

```python
def run(self):
    self.testMethod()
```

> "Lots of refactoring has this feel—separating two parts so you can work on them separately. If they go back together when you are finished, fine, if not, you can leave them separate." (p. 79)

### Step 6 — dynamic invocation

```python
exec "self." + self.name + "()"
```

Pattern: **Pluggable Selector**, with an immediate warning: "should be used sparingly, and only if there are no reasonable alternatives" (p. 79).

Generalization formulated as a refactoring pattern:

> "take code that works in one instance and generalize it to work in many by replacing constants with variables. Here the constant was hardwired code, not a data value, but the principle is the same." (p. 79)

And the justification of test-first: "Test-first makes this work well by giving you running concrete examples from which to generalize, instead of having to generalize purely with reasoning."

### Step 7 — splitting into two responsibilities

`WasRun` does two jobs: remembering that a method was invoked, and invoking dynamically. The "mitosis" happens in four micro-steps:

1. `class TestCase: pass` ; `class WasRun(TestCase): …`
2. `name` moves up to `TestCase.__init__`; `WasRun.__init__` sets `wasRun` then calls `TestCase.__init__(self, name)`.
3. `run()` depends only on superclass attributes → it moves up to `TestCase`. "I'm always looking to put the operations near the data."
4. "(Between every one of these steps I run the tests to make sure I'm getting the same answer.)"

### Step 8 — automating verification

```python
class TestCaseTest(TestCase):
    def testRunning(self):
        test = WasRun("testMethod")
        assert(not test.wasRun)
        test.run()
        assert(test.wasRun)
TestCaseTest("testRunning").run()
```

Retrospective reading: "The body of the test is just the print statements turned into assertions, so you could just see what we have done as a complicated form of Extract Method." (p. 80-81)

### The central admission on step size

> "I'll let you in on a little secret. I look at the size of the steps in the development above and it looks ridiculous. On the other hand, I tried it with bigger steps, probably six hours in all (I had to spend a lot of time looking up Python stuff), starting from scratch twice, and both times I thought I had the code working when I didn't. This is about the worst possible case for TDD, because we are trying to get over the bootstrap step. However, the promise stands—you can work absolutely confidently in little tiny steps and go fast as a result." (p. 81)

Mastery nuance: "Once you've mastered TDD, you will be able to work in much bigger leaps of functionality between test cases. However, to master TDD you need to be able to work in such tiny steps when they are called for."

Four-bullet assessment (p. 81):

- "After a couple of **hubris-fueled false starts**, figured out how to begin with a tiny little step"
- "Implemented functionality **hardwired**, then made it more general by **replacing constants with variables**"
- "Used **Pluggable Adaptor**, which we promise not to use again for four months, minimum, because it makes code hard to statically analyze"
- "**Bootstrapped** our testing framework, all in tiny steps"

**Manuscript inconsistency**: the text says "Pluggable Adaptor" p. 81 whereas it says "Pluggable Selector" p. 79. The two terms are not equivalent; do not merge them.

## 3. Set the Table — fixture, setUp, tearDown (p. 82-86)

### The three-step pattern

> "1. Create some objects / 2. Stimulate them / 3. Check the results" (p. 82)

Example: two objects, expected sum 5, difference −1, product 6. Stimulation and expectations are unique; **"the 2 and the 3 don't change"**.

### The conflict of constraints

- **Performance**: create the objects (the **fixture**) once and chain many tests.
- **Isolation**: make a test's success or failure independent of the others.

### Test coupling — two effects

1. The obvious effect: breaking one test makes the next ten fail even though the code is correct.
2. The "subtle really nasty" effect: **order matters**. A before B → everything passes; B before A → A fails. Worse: the code exercised by B is wrong, but A run first **masks** the defect.

> "Test coupling—don't go there." (p. 82)

Working hypothesis: make object creation fast enough to **recreate the fixture for each test**.

### `testSetUp`

```python
def testSetUp(self):
    test = WasRun("testMethod")
    test.run()
    assert(test.wasSetUp)
```

`wasSetUp` does not exist → add it in `WasRun.setUp`, but nothing calls it: "Calling setUp is the job of the TestCase". Hence a no-op `setUp` in `TestCase` and its call at the top of `run()`.

Admission: "That's **two steps** to get a test case running, which is too many in such ticklish circumstances. Perhaps it will work. We'll see. Yes, it does pass." (p. 83) Then the challenge: "if you want to learn something, try to figure out how we could have gotten the test to pass by changing no more than one method at a time."

### Cascading simplifications

- `wasRun = None` moved into `WasRun.setUp`.
- `testRunning` lightened. Explicit price: "Are we willing to give up this much confidence in our code? Only if testSetUp is in place." → **rule**: "one test can be simple iff another test is in place and running correctly" (p. 83).
- The `WasRun` fixture moves up into `TestCaseTest.setUp`. Isolation guaranteed by the fact that "each test method is run in a clean instance of TestCaseTest".

### tearDown — the need recognized before the demonstration

Garbage collectors free objects, but a test allocating an **external resource** in `setUp()` must free it.

> "Am I violating the 'don't code it until you need it' rule? Yes, a little. However, symmetry also cries for a tearDown() to go with setUp(), and I have a cool testing idea in mind I want to show you, so away we go." (p. 84)

### From flags to a log

"All those flags are starting to bug me, and they are missing an important aspect of the methods—setUp() is called before the test method is run, and tearDown() afterwards" (p. 84).

New strategy: a **Log String**, concatenated in call order.

- `setUp` sets `self.log = "setUp "`.
- `testSetUp` checks `assert("setUp " == self.test.log)`.
- `testMethod` adds `"testMethod "` → the test breaks; fix **the expectation**, not the code.
- `testSetUp` now covers both tests → `testRunning` deleted, `testSetUp` renamed **`testTemplateMethod`**.
- `TestCaseTest.setUp` now serves only one test → **undo the hack**.

Accepted doctrine:

> "Doing a refactoring based on a couple of early uses, then having to undo it soon after is fairly common. Some folks wait until they have three or four uses before refactoring because they don't like undoing work. I prefer to spend my thinking cycles on design, so I just reflexively do the refactorings without worrying about whether I will have to undo them immediately." (p. 85)

### tearDown, test-first

> "Now we are ready to implement tearDown(). **Got you!** We are ready to **test for** tearDown." (p. 85)

The assertion becomes `assert("setUp testMethod tearDown " == test.log)`. It fails; then the code comes: `TestCase.run()` chains `result.testStarted()`, `setUp()`, dynamic execution, `tearDown()`.

**Revealing mistake** (p. 86): the error occurs not in `WasRun` but in `TestCaseTest`, for lack of a no-op `tearDown()` in `TestCase`. "This time we got value out of using the same testing framework we are developing."

## 4. Counting — `TestResult` (p. 87-89)

### The documented dead end

Beck wanted to guarantee `tearDown()` is called even in case of exception:

> "if we make a mistake implementing this, we won't be able to see it because we have to catch Exceptions to make the test work (I know, I just tried it, and backed it out.)" (p. 87)

### The test-order rule

> "In general, the order of implementing the tests is important. The best general advice I can give on picking the next test is to find a test that will teach you something but which you have confidence you can make work. If you get that test working but get stuck on the next one, consider backing up two steps." (p. 87)

Tooling wish: snapshots of the state of the world at each green suite, to move forward or backward in time.

### `testResult`

```python
def testResult(self):
    test = WasRun("testMethod")
    result = test.run()
    assert("1 run, 0 failed" == result.summary())
```

First implementation: `return "1 run, 0 failed"` — pure **Fake It**.

Progressive realization:

1. The string constant becomes a **symbolic constant**: `self.runCount = 1`, then `"%d run, 0 failed" % self.runCount`.
2. `runCount` must be **counted**: initialized to 0, incremented by `testStarted()`, called by `TestCase.run()`.

### Refusal to anticipate

> "We could turn the constant string '0' for the number of failed tests into a variable in the same way… However, **the tests don't demand it**. So, we write another test." (p. 88)

### `testFailedResult` — accepted failure

```python
def testFailedResult(self):
    test = WasRun("testBrokenMethod")
    result = test.run()
    assert("1 run, 1 failed", result.summary)   # comma: tuple; summary without ()
```

`WasRun.testBrokenMethod` raises an exception. It is not caught.

> "We'll put this test on the shelf for the moment." (p. 88)

### `testFailedResultFormatting` — slicing the problem

```python
def testFailedResultFormatting(self):
    result = TestResult()
    result.testStarted()
    result.testFailed()
    assert("1 run, 1 failed" == result.summary())
```

Reasoning:

> "These are the messages we expect to send to the result. If we can get the summary correct, then our problem is reduced to how to get these messages sent. Once they are sent, we expect the whole thing to work." (p. 89)

Shortcut admitted: "With the count correct (which I suppose we could have tested for, if we were taking teensy, weensy, tiny steps, but I won't bother, the coffee has kicked in now)". The text then names the attribute `failureCount` whereas it was created under the name `errorCount`: manuscript inconsistency.

### The `try/except` and what remains open

`result.testFailed()` is called in the `except` around dynamic execution. Subtlety **explicitly left open**:

> "if a disaster happens during setUp(), the exception won't be caught. That can't be what we mean—we want our tests to run independently of each other. However, we need another test before we can change the code." (p. 89)

Test and implementation "left as an exercise for the reader". Anecdote: his eldest daughter, trained in TDD as her first style, "thinks the browser won't work for new code unless there is a test broken".

## 5. How Suite It Is — `TestSuite` (p. 90-93)

### The motivation

Four repetitive lines of `print …run().summary()`.

> "Duplication is always a bad thing, unless you look at it as motivation to find the missing design element." (p. 90)

Two reasons to implement `TestSuite`: composing and running together; obtaining "a **pure example of Composite**—we want to be able to treat single tests and groups of tests exactly the same from a programmatic perspective".

### The test

```python
def testSuite(self):
    suite = TestSuite()
    suite.add(WasRun("testMethod"))
    suite.add(WasRun("testBrokenMethod"))
    result = suite.run()
    assert("2 run, 1 failed" == result.summary())
```

Problem: **a single `TestResult` must be shared** by all tests run.

### The Composite constraint

> "the collection has to respond to the same messages as the individual items" (p. 90)

Adding a parameter to `TestCase.run()` forces adding it to `TestSuite.run()`. Three alternatives:

| Alternative | Verdict |
|---|---|
| Python default parameter | Rejected: "the default value is evaluated at compile time, not run time, and we don't want to be reusing the same TestResult" |
| Split the method in two | Rejected for lack of names: "I can't think of good names for the two parts of the method" |
| Allocate the `TestResult` at the caller | Retained. "This pattern is called **Collecting Parameter**." |

Consequence: `run()` no longer has an explicit return, neither in `TestSuite` nor in `TestCase`.

### Cleanup and expected red

A single suite aggregates the five tests, then one `print result.summary()`.

> "There is substantial duplication here, which we could eliminate if we had a way of constructing a suite automatically given a test class. However, first we have to fix the 4 failing tests (they use the old no-argument run interface)." (p. 91-92)

The four tests are rewritten with a local `result = TestResult()` and `test.run(result)`; the faulty assertion in `testFailedResult` is fixed to `result.summary()`.

### Factoring the fixture

"Notice that now each test allocates a result, exactly the problem solved by setUp()" (p. 92). The `TestResult` moves up into `setUp`, at the accepted price of **slightly lower readability**. The five tests become homogeneous (`self.result`).

Language note: explicit `self.` is "a bit ugly, but that's Python"; in a real object language, `self` would be implicit.

## 6. The xUnit retrospective (p. 94)

> "If the time comes for you to implement your own testing framework, the above sequence can serve as your guide. **The details of the implementation are not nearly as important as the test cases.** If you can support a set of test cases like the ones above, you can write tests that are **isolated and composeable**, and you will be on your way to being able to develop test-first."

xUnit is ported to **more than 30 languages**. Two reasons to reimplement it:

- **Mastery** — "The spirit of xUnit is simplicity." Quote from Martin Fowler: "Never in the annals of software engineering was so much owed by so many to so little code."
- **Exploration** — facing a new language, "by the time you have implemented the first 8-10 test cases, you will have explored many of the facilities you will be using in daily programming".

### Failure vs error

**Failures** are assertion failures; **errors** are exceptions. "assertion failures consistently take much longer to debug"; most GUIs present them differently, "often with the errors on top" (p. 94).

### JUnit's `Test` interface

```java
public interface Test {
  public abstract int countTestCases();
  public abstract void run(TestResult result);
}
```

`TestCase` and `TestSuite` implement it. In optimistic typing, there is no need to declare allegiance to an interface: implementing the operations is enough. A `Script` can implement `countTestCases()` returning 1 and `run` notifying the `TestResult` on failure, and coexist with ordinary `TestCase`s.

## 7. What the xUnit example adds to the method

1. **The qualities of a test are design constraints**: fast, isolated, deterministic, automatic, readable. A tool that sacrifices one is disqualified (p. 76-77).
2. **You can verify yourself by hand at the very beginning**, provided you know it and say so (p. 78).
3. **Hardwired is legitimate**: write the functionality hard-coded, then generalize by replacing constants with variables (p. 79).
4. **A fixture is a trade-off**: performance against readability; isolation is not negotiable (p. 82).
5. **A test can be simple if another test carries the guarantee** (p. 83).
6. **A refactoring can be done then undone** without being a failure (p. 85).
7. **The failure message is part of the test**: splitting it into two halves (formatting on one side, sending messages on the other) reduces the problem (p. 89).
8. **Composite is recognized by the element and the collection responding to the same messages** (p. 90).
9. **The Collecting Parameter** avoids duplicating result allocation (p. 91).
10. **A framework's implementation details matter less than the test cases it allows writing** (p. 94).
