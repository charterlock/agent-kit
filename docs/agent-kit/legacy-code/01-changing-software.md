# Chapters 1 and 2 — Changing software, working with feedback (p. 3-20)

Two framing chapters. The first answers "what is a change, and why is it risky?"; the second answers "how do you know you're not breaking anything?". The second chapter's answer fits in one word — tests — but the book takes eighteen pages to show why the usual version (the end-of-cycle system test) is not enough.

## 1. Four reasons to change, and one thing that matters

Feathers reduces all changes to four (p. 4):

1. **Adding a feature**
2. **Fixing a bug**
3. **Improving the design**
4. **Optimizing resource usage**

The distinction between feature and bug is an **accounting** distinction, not a technical one: it serves billing and quality indicators (p. 4). Technically, the only distinction that matters is this: **are you adding behavior, or changing it?** (p. 4).

### What changes, what is preserved

Feathers crosses the four reasons with three dimensions — structure, functionality, resource usage — and gets a table worth remembering (p. 6):

| Change | Structure | Functionality | Resource usage |
|---|---|---|---|
| Add a feature | changes | changes (new) | — |
| Fix a bug | changes | changes (small) | — |
| Refactor | changes | **invariant** | — |
| Optimize | — | **invariant** | changes |

The useful reading is vertical: **refactoring and optimizing are the only two changes that keep functionality invariant**. They differ only in what they vary — structure for one, a resource for the other (p. 6). Everything else is a behavior change, even a small one.

A corollary often forgotten: **adding a method does not change behavior as long as nobody calls it** (p. 5). Behavior changes when a caller, an interface or a configuration comes into play. That is why "I only added code" is not proof of harmlessness.

### The definition of refactoring, and how it differs from cleanup

"The act of improving design without changing its behavior is called refactoring" (p. 5). What distinguishes refactoring from mere cleanup is the **rhythm and the proof**: a series of small structural modifications, supported by tests, not a massive reformatting or a rewrite of pieces (p. 5).

Optimization follows the same logic, with another goal: keep functionality exactly identical and change the time or memory consumed (p. 6). The two operations are therefore closer to each other than they are to adding a feature — which explains why they require the same net.

### The box to remember

> "Behavior is the most important thing about software. It is what users depend on. Users like it when we add behavior (provided it is what they really wanted), but if we change or remove behavior they depend on (introduce bugs), they stop trusting us." (p. 4)

## 2. The real problem: preserving what you do not change

"Preserving existing behavior is one of the largest challenges in software development" (p. 7). The volume of behavior to preserve is enormous, but that is not the worst part. The worst part is that **you do not know which part of that behavior is at stake** when you touch the code (p. 7).

Hence the three questions that structure the whole book (p. 8):

1. **What changes do we have to make?**
2. **How will we know that we made them correctly?**
3. **How will we know that we didn't break anything else?**

An agent that answers only the first question is not doing legacy code: it is betting.

### The conservative strategy is a trap

A team's spontaneous reaction is to **minimize the number of changes**: "if it's not broke, don't fix it", or more insidiously, "I'll put the lines here rather than creating a method, that's less editing, it's safer" (p. 8).

Feathers turns the argument around: by avoiding creating classes and methods, **existing ones grow and become harder to understand** (p. 8). And avoidance has three chain consequences:

- you **rust**: slicing a big class becomes a feat if you never do it;
- you **lose your calm**: in a good system, after learning the area, you are confident; in a bad one, moving to edit feels like "jumping off a cliff to avoid a tiger" (p. 8);
- you install **fear**, which worsens every day and whose extent the team only measures once it has better techniques (p. 8).

"Try harder" is not an alternative: more time and more inspection still do not say whether the result is correct (p. 8).

## 3. Edit and Pray versus Cover and Modify

Two ways to change a system (p. 9).

**Edit and Pray** — the standard practice, says Feathers. You plan carefully, understand the code, edit, then run the system and "poke around" to see if anything broke (p. 9). Poking around is essential: that is where you hope to catch the damage.

The problem is not care, it is the **tool**. "I don't think any of us would choose a surgeon who operated with a butter knife just because he worked with care" (p. 9). Safety is not a function of care; it is a function of tool and technique.

**Cover and Modify** — you work with a net. "Covering software means covering it with tests" (p. 9). With a good set of tests around a piece of code, you discover very quickly whether an effect is good or bad. Care remains, but it is **informed**.

### Testing to show correctness, or testing to detect change

The book distinguishes two uses of tests (p. 10):

- **testing to attempt to show correctness**: check that the software meets a specification. This is the traditional use, with a long loop — weeks or months before feedback.
- **testing to detect change**: check that the known behavior has not moved. This is *regression testing*, and it is the one that serves changing.

The book's image is that of a **vise**: "When we have tests that detect change, it is like having a vise around our code" (p. 10). Behavior is held fixed; you change only one piece at a time.

### The problem with system tests: they arrive too late

The book contrasts two scenarios (p. 10-11).

*Scenario A* — the modification is made, regression tests run overnight, a call the next day informs that `AE1021` and `AE1029` failed. Impossible to know whether it was us or a colleague.

*Scenario B* — twenty unit tests exist, they pass in a few seconds. You refactor, break a condition, **a test fails and you recover in a minute**. You add tests for the new behavior.

The deciding question: "Do you want your feedback in a minute or overnight?" (p. 11).

Regression testing is not bad — it is **in the wrong place**. "It pays to do it at a finer-grained level" (p. 11). It is the local level that gives usable feedback while you edit.

## 4. What a unit test is — and what it is not

The book's definition is operational, not taxonomic. Two qualities suffice (p. 13):

1. **It runs fast.**
2. **It helps locate the problem.**

Hence the formula: "A unit test that takes 1/10th of a second to run is a slow unit test" (p. 13). The calculation is explicit: 3,000 classes × 10 tests × 0.1 s ≈ one hour of waiting; at 0.01 s, five to ten minutes, which becomes bearable every two hours (p. 13-14).

And the negative list, which is the most useful in review (p. 14):

> A test is not a unit test if:
> 1. It talks to a database.
> 2. It communicates across a network.
> 3. It touches the file system.
> 4. You have to do special things to your environment (such as editing configuration files) to run it.

These tests are not bad — they are often necessary. But you must be able to **separate** them from true unit tests to keep a fast suite (p. 14).

Higher-level tests have their place: they fix the behavior of a set of classes and often make unit tests easier to write afterward (p. 14). The hierarchy is not a substitution.

### Why big tests are not enough

Three flaws, stated in chapter 2 (p. 12-13):

| Flaw | Consequence |
|---|---|
| **Error localization** | the farther the test is from what it tests, the more work it takes to find where it broke |
| **Execution time** | big tests are slow, so you end up no longer running them |
| **Coverage** | the link between a piece of code and the values that exercise it is hard to see; adding code takes a lot of work to cover |

The unit test fills the gaps: you test pieces independently, group tests, locate quickly (p. 13).

## 5. The legacy code dilemma

This is the sentence that gives the book's central problem its name (p. 16):

> **The Legacy Code Dilemma** — When we change code, we should have tests in place. To put tests in place, we often have to change code.

The circle is real. You cannot test without having broken the dependency; you cannot break the dependency without having a test. The book does not resolve it with a principle: it resolves it with **conservative techniques**, done without tests, whose risk is bounded (p. 17).

The example from chapter 2 is instructive. `InvoiceUpdateResponder` takes a real `DBConnection` and an `InvoiceUpdateServlet` in its constructor (p. 15). To test it, you must:

- replace the servlet with the only information the responder needs — the list of invoice IDs (`Primitivize Parameter`, p. 385);
- replace `DBConnection` with an `IDBConnection` interface (`Extract Interface`, p. 362).

These two refactorings are done **without tests**, hence "very conservatively" (p. 17). They sometimes leave a scar: a parameter unused in production, an oddly split class (p. 17). That is acceptable if the risk is low, and the risk is low because the step is small.

> "Dependency is one of the most critical problems in software development. Much legacy code work involves breaking dependencies so that change can be easier." (p. 16)

## 6. The legacy code change algorithm

The operational heart of the book fits in five steps (p. 18):

1. **Identify change points.** Where does the code need to be modified?
2. **Find test points.** Where can the effect of the modification be detected?
3. **Break dependencies.** What must be broken to be able to test?
4. **Write tests.** Which tests characterize the current behavior?
5. **Make changes and refactor.** Change, then clean up under the protection of the tests.

This is not a linear recipe: it is an **order of priority**. You do not start by writing tests "in general"; you start from the change point, look for where the effect is visible, and break only what blocks.

### The day-to-day goal

> "The day-to-day goal in legacy code is to make changes, but not just any changes. We want to make functional changes that deliver value while bringing more of the system under test." (p. 18)

Every programming episode must leave **two things**: the functionality and its tests. Not one or the other.

The image that follows is that of islands: tested areas emerge like islands, work there becomes easier, the islands become continents (p. 18). It is a metaphor of progress, not of overall coverage.

### What each step asks

| Step | Question | Where to go |
|---|---|---|
| 1. Change points | Is my design understood well enough that I know where to change? | ch. 16-17 (not distilled) |
| 2. Test points | Where is the effect detectable? | `05` (effects, interception points, pinch points) |
| 3. Break dependencies | How do I instantiate or execute this code? | `04` (cases) and `06` (catalog) |
| 4. Write tests | Which behavior to characterize? | `05` (characterization tests) |
| 5. Change and refactor | How do I add tested code? | `03` (Sprout, Wrap, safe editing) |

### The scar

The medical image returns, and it is important for an agent hesitant to break a dependency "cleanly" (p. 18):

> "When you break dependencies in legacy code, you often have to suspend your sense of aesthetics a bit. Some dependencies break cleanly; others end up looking less than ideal from a design point of view. They are like the incision points in surgery: There might be a scar left in your code after your work, but everything beneath it can get better."

The rule that follows: **the first step can be ugly, it must not be wrong**. Cleanliness comes later, when tests make refactoring possible.

## 7. The three mistakes this chapter forbids

| Mistake | Why it is rejected | Page |
|---|---|---|
| "I minimize changes to reduce risk" | Existing classes grow, become incomprehensible, and the team rusts | 8 |
| "I added a method, so I changed nothing" | Behavior changes only if someone calls it — but the call, the interface or the config counts too | 5 |
| "Regression tests will run tonight, we'll see" | Feedback arrives too late to localize; you need local tests that run in seconds | 10-11 |

## 8. Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| You cannot name what is preserved | You cannot prove preservation; that is the maximum risk | 7 |
| The only test is a system test | Feedback in hours or days, localization impossible | 10-11 |
| A unit test touches the database, network or disk | It is not a unit test; it must be separated | 14 |
| A test takes 1/10 s | It is a slow test; the book's calculation shows it | 13 |
| "We'll see about tests after delivery" | The return does not happen; it is a morale problem as much as a technical one | 58-59 |
| The diff adds a method and modifies a caller | Two changes: structure and behavior. Separate them | 5 |
