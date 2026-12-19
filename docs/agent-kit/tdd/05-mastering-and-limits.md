# Mastering TDD — open questions, measured cost, limits

Last part of the book (p. 129-137). Beck announces a chapter of **questions**, not answers:

> "I hope to raise questions here for you to ponder as you integrate TDD into your own practice. Some of the questions are small, and some are large." (p. 129)

This is the most useful part for an agent: it states **what the method does not settle**. An agent claiming to apply TDD without uncertainty contradicts the book.

## 1. "How large should your steps be?" (p. 129)

Two distinct questions:

- how much ground does each test cover?
- how many intermediate steps in refactoring?

The extremes: tests encouraging only one line of logic and a few refactorings, or tests encouraging hundreds of lines and hours of refactoring.

> "Part of the answer is that you should be able to do either. The tendency of TDDers over time is clear, though—smaller steps."

**Manual refactoring**: start with very small steps. "Manual refactoring is prone to error, and the more errors you make and only catch later, the less likely you are to refactor." After doing a refactoring twenty times by hand, experiment by omitting some steps.

**Automated refactoring**: "An order of magnitude change in quantity generally constitute a change in quality, and this is true of automated refactoring." With a good tool, you become "much more aggressive", you try more experiments to see how the code wants to be structured. Smalltalk's Refactoring Browser is then "still the best refactoring tool available".

**What the agent must retain**: step size is a **setting**, not a constant. It depends on difficulty, confidence, tooling and available feedback.

## 2. "How much feedback do you need?" (p. 129-131)

### The triangle

Three integers = side lengths; return 1 if equilateral, 2 if isosceles, 3 if scalene, raise an exception if the triangle is malformed.

- Beck: **6 tests**.
- Bob Binder, in *Testing Object-Oriented Software*: **65** tests for the same problem.

> "You'll have to decide, from experience and reflection, about how many tests you want to write." (p. 129)

### The criterion: MTBF

**Mean Time Between Failure**. In Smalltalk, integers behave like integers, not like a 32-bit counter: testing `MAXINT` makes no sense. Write a test that fills memory with huge integers: what effect on MTBF?

> "If I'm never going to get anywhere close to that size of triangle, my program is not measurably more robust with such a test than without it." (p. 130)

The choice depends on the fineness of measurement: going from 10 years to 100 years for a pacemaker probably justifies it; for an internal tool, not.

### The general position

> "TDD's view of testing is pragmatic. The tests are a means to an end, the end being code in which we have great confidence. If our knowledge of the implementation gives us confidence in the absence of a test, we will not write that test." (p. 130)

### Black box

> "Black box testing, where we deliberately choose to ignore the implementation, has some advantages. By ignoring the code, it demonstrates a different value system—the tests are valuable alone. It's an appropriate attitude to take in some circumstances. However, it is different than TDD." (p. 131)

### Beck's six tests (p. 131)

| Test | Input | Expected |
|---|---|---|
| `testEquilateral` | 2, 2, 2 | 1 |
| `testIsoceles` | 1, 2, 2 | 2 |
| `testScalene` | 2, 3, 4 | 3 |
| `testIrrational` | 1, 2, 3 | exception |
| `testNegative` | −1, 2, 2 | exception |
| `testStrings` | 'a', 'b', 'c' | exception |

Implementation `evaluate:side:side:`: sort the sides into a `SortedCollection`, fail if the smallest ≤ 0 or if the sum of the two smallest ≤ the largest, then return `sides asSet size`.

**Observation**: these six tests cover the domain's equivalence classes, not the machine's boundary values. It is an explicit choice, justified by MTBF.

## 3. "When should you delete tests?" (p. 131)

> "More tests is better, but if two tests are redundant with respect to each other, should you keep them both around?"

**Question posed, without answer in this file.** The practice observable in the Money example gives two criteria:

- the **confidence** that would be lost by deleting the test (p. 38);
- the fact that the test protects a **structure that no longer exists** (p. 49).

An agent must therefore not delete a test on the sole criterion "it is redundant". It must name the lost confidence.

## 4. "How does the programming language and environment influence TDD?" (p. 132)

Invitation: try TDD in Smalltalk with the Refactoring Browser, then in C++ with `vi`, and compare.

- Where cycles (test/compile/run/refactor) are **rare**, the temptation is to take bigger steps: cover more ground per test, refactor with fewer steps. "Does this make you go faster or slower."
- Where cycles are **abundant**, the temptation is to multiply experiments: "Does this help you go faster or reach better solutions, or would you be better off institutionalizing some kind of time for pure reflection (reviews or literate programs)?"

**Consequence for an agent**: language and tooling change the **economically viable step size**. A language with slow compilation or heavy typing pushes toward bigger steps; a REPL and automatic refactoring push toward finer steps.

## 5. "How can you use TDD to teach programming, design, and/or testing?" (p. 132)

Series of questions, without answers:

- should CS1 be taught through TDD?
- how do experienced practitioners use it to learn a language or an environment?
- how to modify TDD to preserve the current pedagogical separation between programming, testing and design — or how to modify that separation to take advantage of TDD?
- what happens to TDD in pair programming depending on whether both are beginners, one beginner and one experienced, both experienced, or experienced in different domains?

## 6. "Can you test-drive enormous systems?" (p. 132)

> "Does TDD scale to extremely large systems? What new tests would you have to write? What new kinds of refactorings would you need?"

**No answer in this file.** The book only addresses programmer tests, at the scale of a class or a small group of classes.

## 7. "Can you drive development with application-level tests?" (p. 133)

### The problem of small-scale tests

Beck calls his tests "unit tests", but acknowledges they "don't match the accepted definition of unit tests very well". Risk: implementing what we **believe** the user wants. Writing tests at application level would let users (assisted) write themselves what they want.

### Three difficulties

1. **Technical — fixturing**: how to write and run a test for a feature that does not yet exist? "There always seems to be some way out of this problem, typically by introducing an interpreter which gracefully signals an error when it comes across a test that it doesn't know how to interpret yet."
2. **Social**: writing tests is a new responsibility for users, at a new point in the cycle — before implementation. "Organizations resist this kind of shift of responsibility." It will take "concerted effort".
3. **Cycle length**: if a customer writes a test that only works ten days later, "you would be staring at a red bar most of the time".

### The sequencing warning — to retain for any agent that "introduces TDD"

> "TDD as described in this book is a technique that is entirely under your control. You can pick it up and start using it today if you so choose. Mixing up the rhythm of red/green/refactor, the technical issues of application fixturing, and the organizational change issues surrounding user-written tests is unlikely to be successful. **The One Step Test rule applies.** Get red/green/refactor going in your own practice, then spread the message." (p. 133)

Beck would continue TDD at programmer level for two reasons: "I got immediate green bars" and "I simplified the internal design".

## 8. "Is TDD sensitive to initial conditions?" (p. 133)

Some test orders seem self-evident; the same set in another order does not allow progressing in small steps.

Questions:

- is one sequence really an order of magnitude faster or easier?
- does this come from an inadequate implementation technique?
- do the tests indicate an order by themselves?
- if TDD is sensitive to initial conditions at fine level, is it predictable at global level?

Analogy: "little eddies in the Mississippi are unpredictable, but you can count on 2,000,000 cfs. more or less at the river mouth".

**Practical consequence**: the choice of the **first** test matters more than the following ones. This is the meaning of Starter Test (p. 107).

## 9. "Why does TDD work?" (p. 134)

> "I saved the weirdest for last."

Working hypothesis: TDD helps build loosely coupled, highly cohesive systems with a low defect rate and low maintenance cost — "(I'm claiming no such thing in general, just for myself, but I trust you to imagine impossible things.)"

Answer quoted, from **Phlip**:

> "Adopt programming practices that 'attract' correct code as a limit function, not as an absolute value. If you write UnitTests for every feature, and if you Refactor to simplify code between each step, and if you add features one at a time and only after all the UnitTests pass, you will create what mathematicians call an 'iterative dynamic attractor'. This is a point in a state space that all flows converge on. Code is more likely to change for the better over time instead of for the worse; the attractor approaches correctness as a limit function."

Beck's comment: this is the "correctness" most programmers settle for, except for medical or aerospace software. "But it's better to explicitly understand the attractor concept than deny it or disregard its importance."

**What this forbids**: presenting TDD as a guarantee of correctness. It is a practice that **approaches** correctness without reaching it.

## 10. Cost, measured

| Measure | Value | Page |
|---|---|---|
| "Run" presses during the Money example | 125 | 73 |
| Run frequency during programming phases | ≈ 1 per minute | 73 |
| Surprises (unexpected failure or success) | 1, due to a refactoring done in haste | 73 |
| Test lines / model lines | ≈ 1 | 73-74 |
| Cyclomatic complexity of tests | 1 | 73-74 |
| Changes per refactoring | "fat tail" distribution | 75 |

**Manuscript warning**: the table on p. 73-74 carries the note "Replace these with the real numbers". Absolute values are not reliable; the **ratios** and **orders of magnitude** are more so.

**Beck's economic calculation**:

> "For TDD to make economic sense, either you will have to be able to write twice as many lines per day as before, or write half as many lines for the same functionality." (p. 68)

And the methodological warning: "Be sure to factor debugging, integrating, and explaining time into your metrics."

## 11. Influence diagrams (p. 136-137)

Source: Gerald Weinberg, *Quality Software Management*, in particular volume 1 *Systems Thinking* (Dorset House, 1992).

> "The purpose of an influence diagram is to see how the elements of a system affect each other."

**Three elements**:

- **activities**, denoted by a word or short phrase;
- **positive connections**, directed arrow: more of the source tends to produce more of the destination;
- **negative connections**, arrow topped by a circle: more of the source tends to produce less of the destination.

Epistemic reservation: "Influence diagrams are models to help you understand some aspect of the system, not understand and control it perfectly."

**Feedback**: "Influence doesn't just work one way. Often the effects of an activity come back around to change the activity itself, either positively or negatively."

**Parity criterion**:

- **positive** feedback: an **even** number of negative connections in the cycle;
- **negative** feedback: an **odd** number of negative connections.

**Three keys of system design**:

- create **virtuous circles**;
- avoid **death spirals**;
- create **negative feedback cycles** to prevent abuse of good activities.

**Book example — the system that produces too few tests**:

```
Time pressure →(negative) Testing →(negative) Errors →(positive) Time pressure
```

"Eventually some outside activity (like 'Cash Flow Panic') steps in to ship the software regardless."

**Three options facing a malfunctioning system** (list perhaps interrupted):

- "Drive a positive feedback loop the other directions." Example: the tests ↔ confidence loop.
- "Introduce a negative feedback loop to control an activity which has grown too large."
- "Create or break connections to eliminate loops that are not helping."

The file stops on this third bullet. `[illegible text]`

**Use for an agent**: an influence diagram is a **team diagnosis** tool, not a code tool. It serves to explain why a practice does not hold (pressure → fewer tests → more errors → more pressure) before proposing a technical change.

## 12. The glossary (p. 135) — missing content

Beck announces: "I tend to use technical terms without defining them. […] here are the terms reviewers have huh'd."

Terms listed: **SBPP**, **value object**, **hashCode**, **inline**, **model code**, **method signature**.

**No definition appears in this file.** The page stops at the list. `[illegible text]`

## 13. The limits, gathered

| Limit | Wording | Page |
|---|---|---|
| Security and concurrency | "two topics where TDD has no obvious application" | 11 |
| Prerequisite | "The ability to write concrete, deterministic, automated tests is a prerequisite" | 11 |
| Design insight | "there is no formula for flashes of design insight" | 52 |
| Perfect design | "there is no such thing as perfect understanding. We still have to ship." | 70 |
| Application tests | three difficulties without a general solution | 133 |
| Large systems | question posed, without answer | 132 |
| Deleting tests | question posed, without answer | 131 |
| Number of tests | depends on MTBF and domain | 129-131 |
| Step size | "There is no right step size, now and forever" | 43 |
| Cost | as many test lines as model lines | 68 |
| Correctness | an "attractor", not a guarantee | 134 |

## 14. What an agent must refuse to do in TDD's name

1. **Claim that TDD covers concurrency.** It does not (p. 11). A non-deterministic test is an anti-pattern (p. 76).
2. **Write a test that cannot fail.** A test that always passes tests nothing; "assertNotNull" is the example given (p. 116).
3. **Delete a test without naming the lost confidence.** The book poses the question without giving a general rule (p. 131); the practice of the Money example gives criteria, not an absolute right.
4. **Comment out a test to make the suite pass.** Explicitly forbidden (p. 116).
5. **Present green as an end.** The cycle is complete only after eliminating duplication (p. 30, p. 55).
6. **Apply TDD to a problem whose test cannot be written.** The book says it: it is a prerequisite (p. 11).
7. **Impose TDD on a team.** "Nothing will stop the spread of TDD faster than pushing it in people's faces" (p. 108); start with one's own practice (p. 133).
