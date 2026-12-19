# TDD — rules and rhythm

This file contains the book's operational core: why tiny steps, which rules exactly, how to chain them, and how to tune step size. Quotations are from the manuscript; pagination refers to this file (see `00-index.md`).

## 1. The problem TDD addresses: fear

> "Test-driven development (TDD) is a way of managing fear during programming." (p. 10)

Beck is not talking about ridiculed fear, but legitimate fear: "this-is-a-hard-problem-and-I-can't-see-the-end-from-the-beginning" (p. 10). "If pain is nature's way of saying 'Stop!', fear is nature's way of saying 'Be careful.'"

Fear makes you hesitant, gloomy, less communicative, and drives feedback away. Countermeasures are: learn concretely as fast as possible, communicate more clearly, seek concrete and useful feedback (p. 10).

### The ratchet

> "The tests in test-driven development are the teeth of the ratchet. Once you get one test working, you know it is working, now and forever." (p. 10)

The ratchet prevents going back down: each green test is an acquired notch. Hence the granularity rule, **proportional to difficulty**:

> "the tougher the programming problem, the less ground should be covered by each test" (p. 10)

### The definition, more useful than the slogan

> "TDD is an awareness of the gap between decision and feedback during programming, and control over that gap." (p. 10)

Consequence: TDD is not an absolute. It can be practiced with application-level tests and a gap of several days, "but for extremely skilled programmers that might be enough feedback" (p. 10). The 4x4 metaphor: "4WD Low" when it snows, normal gears when the road clears.

### What TDD is not

- **TDD is not XP.** "TDD isn't an absolute like Extreme Programming" (p. 10).
- **TDD is not certainty.** "We aren't striving for perfection. By saying everything two ways, as both code and tests, we hope to reduce our defects enough to move forward with confidence" (p. 28).
- **TDD does not make you a Genius.** "If you are a genius, you don't need these rules. If you are a dolt, the rules won't help. For the vast majority of us in between, though, following these two simple rules can lead us to work much closer to our potential" (p. 14).

## 2. The two rules

Preface wording (p. 9), repeated p. 14:

> • "Don't write a line of new code unless you first have a failing automated test."
> • "Eliminate duplication."

Variant on p. 14:

> • "Always write a failing automated test before you write any code"
> • "Always remove duplication"

"Two simple rules, but they generate complex individual and group behavior" (p. 9).

### What the first rule exactly forbids

- Writing **model code** without a test: "we can't change model code without a test" (p. 46).
- Generalizing without a test requiring it: "the tests don't demand it. So, we write another test" (p. 88).
- Anticipating a class one "knows" will be needed: Beck does it once and flagellates himself — "shame, shame on me" (p. 57).

### The exceptions Beck allows himself, and their price

| Exception | Context | Justification given |
|---|---|---|
| `toString()` without a test (p. 46) | Debugging a red bar | The result will display; risk is low; **you do not want to write a test on a red bar**. "Exception noted." |
| Code written before its test (`tearDown`, p. 84) | Symmetry with `setUp`, demonstration idea | Beck admits it: "Am I violating the 'don't code it until you need it' rule? Yes, a little." |
| Untested private helper methods (p. 62) | `equals()`/`hashCode()` of a `Pair` class created **during a refactoring** | The whole refactoring exercises them. "If I was programming with someone who didn't see exactly where we were going with this, or if the logic became the least bit complex, I would begin writing separate tests." |

**Reading rule for an agent**: these exceptions are **documented, local and reversible**. They do not found a general practice of "I'll test later".

### Writing the tests you should have had

When refactoring poorly tested code:

> "When you don't have enough tests, you are bound to come across refactorings that aren't supported by tests. […] **write the tests you wish you had**." (p. 33)

And the practical consequence: "retroactively test before refactoring" (p. 33). Otherwise: you break things, you come to dislike refactoring, you do less of it, design degrades.

## 3. Red / Green / Refactor

### The preface triptych (p. 9)

> • "Red—write a little test that doesn't work, perhaps doesn't even compile at first"
> • "Green—make the test work quickly, committing whatever sins necessary in the process"
> • "Refactor—eliminate all the duplication created in just getting the test to work"

> "Red/green/refactor. The TDDs mantra."

### The long cycle in five steps (p. 15, repeated p. 19)

1. "Quickly add a test"
2. "Run all tests and see the new one fail"
3. "Make a little change"
4. "Run all tests and see them all succeed"
5. "Refactor to remove duplication"

### The short cycle in four phases (p. 29-30)

1. "Write a test"
2. "Make it compile"
3. "Make it run"
4. "Remove duplication"

> "The different phases have different purposes. They call for different styles of solution, different aesthetic viewpoints. The first three phases need to go by quickly, so we get to a known state with the new functionality. You can commit any number of sins to get there, because speed trumps design, just for that brief moment." (p. 29-30)

Beck's immediate correction, not to be cut from the quotation:

> "Halt. The cycle is not complete. A three legged horse can't gallop. The first three steps of the cycle won't work without the fourth. Good design at good times. Make it run, make it right." (p. 30)

### Aesthetics change at each phase (p. 3)

> "Write a test—what should the API be? Make it compile—do as little as possible to satisfy the compiler. Make it run—get back to green so you have confidence. Refactor—remove duplication to prepare for the next test."

This is the book's most misunderstood point: **the ugliness of phases 2 and 3 is a temporary budget, not a permission**. Beck explicitly announces penance: "penance for our sin will occupy the next several chapters" (p. 30).

### What "green" allows

- An `instanceof` and casts: "Ugly, ugly, ugly. However, we now have a green bar, and refactoring is possible" (p. 58).
- A `hashCode()` returning `0`: "'0' is a terrible hash value, but it has the advantage that it's easy to implement and it will get us running quickly" (p. 62).
- A hard-coded constant: "the goal right now is not to get the perfect answer, the goal is to pass the test" (p. 18).

What "green" does **not** allow: changing model code without a test (p. 46). If an experiment produces an unexpected red bar, the procedure is to **get back to green first**, then write the missing test, then redo the experiment.

### Do not comment out a test to make the suite pass

> "commenting out tests to make the suite pass is strictly verboten" (p. 116)

## 4. Dependency and Duplication — the theoretical core

Contribution attributed to Steve Freeman (p. 19-20). The problem is not primarily duplication, but **dependency between code and test**: you cannot change one without changing the other. The goal is to be able to write another meaningful test **without** touching the code.

> "Dependency is the key problem in software development at all scales." (p. 20)

> "If dependency is the problem, duplication is the symptom." (p. 20)

Duplication most often takes the form of **duplicate logic** (same conditional expression repeated). It also appears in **data**: a `10` in the code that comes from a mental `5 * 2` is a data duplication between test and code (p. 20-21, p. 55).

An argumentative reversal to keep:

> "Unlike most problems in life, where eliminating the symptoms only makes the problem pop up elsewhere in worse form, eliminating duplication in programs eliminates dependency. That's why the second rule appears in TDD." (p. 20)

Purpose:

> "By eliminating duplication before we go on to the next test, we maximize our chance of being able to get the next test running with one and only one change." (p. 20)

## 5. The three implementation strategies

Book definitions (p. 23, p. 25):

| Strategy | Definition | When |
|---|---|---|
| **Fake It ('Til You Make It)** | "return a constant and gradually replace constants with variables until you have the real code" | Unclear design, doubt, need for immediate green |
| **Obvious Implementation** | "type in the real implementation" | Implementation is sure and simple |
| **Triangulate** | "we only generalize code when we have two or more examples" | Uncertain abstractions; you do not know what to factor out |

### Actual steering

> "When I use TDD in practice, I commonly shift between these two modes of implementation." (p. 23)

When all goes well: chain Obvious Implementations while running tests constantly, "to ensure that what's obvious to me is still obvious to the computer". As soon as an unexpected red bar appears: "I back up, shift to faking implementations, and refactor to the right code. When my confidence is back, I go back to obvious implementations" (p. 23).

### Triangulate's personal status

> "Triangulation feels funny to me. I only use it when I am completely unsure of how to refactor. If I can see how to eliminate duplication between code and tests and create the general solution, I just do it. Why would I need to write another test to give me permission to write what I probably could have written the first time?" (p. 25)

But: "when the design thoughts just aren't coming, triangulation gives you a chance to think about the problem from a slightly different direction" (p. 25).

### The guardrail of Obvious Implementation

> "Keep track of how often you get surprised by red bars using Obvious Implementation. You want to maintain that red/green/refactor rhythm. Obvious Implementation is second gear. Be prepared to downshift if your brain starts writing checks your fingers can't cash." (p. 104)

## 6. Step size

This is the question the book refuses to settle with a number.

### "Am I recommending that you actually work this way? No."

> "**Am I recommending that you actually work this way? No. I'm recommending that you be able to work this way.** What I actually did just now was I worked in larger steps and made a stupid mistake half way through. I unwound a minute's worth of changes, shifted to a lower gear, and did it over with little steps." (p. 42)

> "This is the kind of tuning you will be doing constantly with TDD. Are the teeny-tiny steps feeling restrictive? Take bigger steps. Are you feeling a little unsure? Take smaller steps. **TDD is a steering process—a little this way, a little that way. There is not right step size, now and forever.**" (p. 43; the typo "There is not right step size" is in the text)

### The "one gear above" rule

> "Do these steps seem too small to you? Remember, TDD is not about taking teensy tiny steps, it's about being able to take teensy tiny steps. Would I code day-to-day with steps this small? No. But when things get the least bit weird, I'm glad I can." (p. 20)

### The criterion for choosing the next test

> "find a test that will teach you something but which you have confidence you can make work" (p. 87)

If that test passes but the next one blocks: "consider backing up two steps" (p. 87).

### The signal of too big a step

The **Child Test** (p. 111): when a test turns out too big, write a smaller test representing the broken part, make it pass, then reintroduce the big test. Justification: "The red/green/refactor rhythm is so important for continuous success that when you are at risk of losing it, it is worth extra effort to maintain it. Even ten minutes with a red bar gives me the willies."

## 7. Cost, stated plainly

> "You will likely end up with about the same number of lines of test code as model code when TDDing. For TDD to make economic sense, either you will have to be able to write twice as many lines per day as before, or write half as many lines for the same functionality. You'll have to measure and see what effect TDD has on your own practice. Be sure to factor debugging, integrating, and explaining time into your metrics, though." (p. 68)

Book measurements (p. 73-75):

- **125 presses of "Run"** while writing the Money example; about **one run per minute** during programming phases.
- **A single surprise** over the whole period, and it was "a refactoring done in haste".
- Ratio test lines / model lines ≈ **1** (table p. 73-74, with the note "Replace these with the real numbers": absolute values are not reliable, ratios are instructive).
- Cyclomatic complexity of tests = **1**: "there are no branches or loops in test code".
- The number of changes per refactoring has a **"fat tail"**: a few refactorings require many more steps than the median.

## 8. The hard rules, gathered

1. No production code without a prior failing test (p. 9, p. 14).
2. Eliminate duplication before moving to the next test (p. 20, p. 55).
3. Do not change model code on a red bar; get back to green, write the missing test, redo (p. 46-47).
4. A test must be **concrete, deterministic, automated**; otherwise TDD does not apply (p. 11, p. 76).
5. Do not generalize without a test requiring it (p. 88).
6. Do not comment out or disable a test to make the suite pass (p. 116).
7. A test that sometimes passes is worse than no test: it gives negative information (p. 76).
8. Solo, you can leave the last test broken to pick up the thread; in a team, only check in with all tests green (p. 115-116).
9. If a test becomes a burden because the structure it checks no longer exists, delete it (p. 49) — but only after observing that you lose no confidence (p. 38).
10. The compiler is a to-do list: follow its errors to propagate a change (p. 66, p. 127).
