# Chapters 11, 12 and 13 — Effects, interception points and characterization tests (p. 151-196)

Three chapters that answer a single question: **where to write the tests?** Chapter 11 gives the reasoning (effects), chapter 12 the shortcut (pinch points), chapter 13 the content (characterization tests). Together, they replace "I test the method I change" — insufficient in legacy — with a method.

## 1. Reasoning about effects (p. 151-157)

"For every functional change in software, there is some associated chain of effects" (p. 151). Changing a `3` to a `4` changes the method's result, then its callers' results, up to a system boundary. But **most code will not have a different behavior**, because it does not call the method, directly or indirectly.

### The basic exercise

On `CppClass` (p. 152), the question is: *what can change after an object is created and affect the return of its methods?* The answer comes in two points (p. 153):

1. Someone can **add elements** to the `declarations` list passed to the constructor — the list is held **by reference**.
2. Someone can **modify or replace** an element of that list.

And a counterexample that matters: `getName()` cannot change, because Java `String`s are **immutable** (p. 153). An effect analysis that does not know the language's invariants produces false positives.

### Reasoning backward or forward

The book distinguishes two directions (p. 157):

| Direction | Question | Use |
|---|---|---|
| **Reasoning backward** | why is this result what it is? | debugging |
| **Reasoning forward** | if I change this, what can change next? | **choosing test points** |

It is the second that serves here. On `InMemoryDirectory` (p. 157-163), Feathers starts from the **change points** (`generateIndex`, `addElement`), traces what they touch (`elements`), then what `elements` touches (`getElementCount`, `getElement`). The sketch shows that **all effects are observable through two methods**. That is where the tests are written.

### The three propagation paths (p. 165)

1. **Return value** used by a caller.
2. **Modification of an object passed as a parameter**, used later.
3. **Modification of a static or global datum**, used later.

The book adds a fourth path for languages that have it: **aspects** in AOP (p. 165). The lesson for an agent: a method that returns nothing is not without effect; it may have modified a parameter or a global.

### The six-step heuristic (p. 165)

1. Identify the method that will change.
2. If it returns a value, look at its callers.
3. If it modifies values, look at the methods that use them, then those that use those methods.
4. Check the **superclasses and subclasses** that could use those variables and methods.
5. Look at the **parameters**: themselves, and the objects their methods return.
6. Look for **globals and static data** modified in the identified methods.

Step 4 is the one people forget. The book insists: "make sure that you have found all of the clients of the class you are examining" (p. 161).

## 2. Language firewalls (p. 165-167)

"The most important tool that we have in our arsenal is knowledge of our programming language" (p. 165). Each language has **firewalls**: mechanisms that stop propagation. Knowing them is knowing where to stop the analysis.

The example is a `Coordinate` (p. 165-166):

| Version | Visibility of `x` and `y` | What must be analyzed |
|---|---|---|
| `private double x, y` | private | only `distance()` and its callers |
| `double x, y` (package) | package | the whole package can touch them; you must search |

And the C++ trap (p. 166-167): `const` after a method **does not guarantee** the absence of modification if a field is declared `mutable`:

```cpp
class Coordinate {
protected:
    mutable double first, second;
};
```

> "Taking const to mean const in C++ without really checking can be dangerous." (p. 167)

### The "but that would be stupid" rules

The best code is the code where you can say, faced with a possible propagation: "but no, that would be stupid". These rules are not style dogmas, they are **contextual** (p. 167):

- "the list passed to `CppClass` will not be modified afterward";
- "nobody calls `setSnapRegion` outside `snap()`".

A codebase where these rules exist and hold is much easier to analyze. A codebase where the rules have exceptions forces you to be paranoid (p. 167). For an agent, an unwritten rule is an assumption: it must be **verified** before being used to bound an analysis.

## 3. Simplifying an effect sketch (p. 168-171)

The chapter's counterintuitive result: **a small refactoring can reduce the number of test points**.

In the first version, `getInterface` reads `declarations` directly; in the second, it calls `getDeclaration(indices[n])` (p. 169). The sketch changes: `getInterface` now covers `getDeclaration` by construction. Testing `getInterface` exercises both.

> "When we remove tiny pieces of duplication, we often end up getting effect sketches with a smaller set of endpoints. This often translates into easier testing decisions." (p. 171)

The corollary is the **encapsulation bias**: the more private the data and the fewer methods provide access, the narrower the sketch. This is not only good design; it is what makes testing possible.

## 4. Interception points (p. 173-180)

### Definition

> "An interception point is simply a point in your program where you can detect the effects of a particular change." (p. 174)

It is a broader notion than the test point: any place where the effect is **detectable** is an interception point, but it is not necessarily the right one.

### The `Invoice` example (p. 174-178)

You must change the shipping charge calculation for New York, and you extract the logic into `ShippingPricer`. The change points are `getValue` and the constructor. The sketch shows a chain:

```
getValue → BillingStatement.makeStatement
constructor → shippingPricer → getValue
```

Three possible interception points:

| Point | Accessible? | Covers what? |
|---|---|---|
| `shippingPricer` | no, private | creation in the constructor only |
| `BillingStatement.makeStatement` | yes | all effects, but indirectly |
| `Invoice.getValue` | yes | the effects of `getValue`, directly |

The choice is `getValue`: **closer to the change point, less work**.

### Why prefer a nearby point

Two reasons (p. 178):

- **Soundness of the argument**: each step between the change and the test point is a step of reasoning. The more there are, the easier it is to be wrong.
- **Setup cost**: a distant point often requires "playing computer" to know whether the test really covers the code.

The verification test, when in doubt: write the test at the interception point, then **slightly modify the code at the change point** and see if the test fails (p. 178). If the test does not flinch, the argument is wrong.

### The higher-level interception point

When several classes change together, it can be more effective to test **one notch above** (p. 178-180). On the extended billing system (`Invoice`, `Item`, `BillingStatement`), the `BillingStatement.makeStatement` test covers changes in all three classes:

```java
void testSimpleStatement() {
    Invoice invoice = new Invoice();
    invoice.addItem(new Item(0, new Money(10)));
    BillingStatement statement = new BillingStatement();
    statement.addInvoice(invoice);
    assertEquals("", statement.makeStatement());
}
```

Two benefits: **less dependency breaking**, and **a bigger piece in the vise** — you can then refactor `Invoice` and `Item` under the invariant of the `BillingStatement` test (p. 179).

But the warning is clear: high-level tests are a **first step**, not a substitute for unit tests (p. 174).

## 5. The pinch point (p. 180-184)

### Definition

> "A pinch point is a narrowing in an effect sketch, a place where tests against a couple of methods can detect changes in many methods." (p. 180)

`BillingStatement.makeStatement` is a pinch point: a single point detects the effects of a cluster of changes.

### The crucial point: they depend on change points

"The key thing to remember about pinch points is that they are determined by change points" (p. 180). The same `Item` has a `needsReorder` method called by `InventoryControl`; since the change (adding a `shippingCarrier` field) does not affect it, `BillingStatement` **remains** a pinch point (p. 180).

But if the change concerns the supplier (`getSupplier`/`setSupplier`), used by `InventoryControl` **and** `BillingStatement`, there is no longer **one** single point: the pinch point is the **pair** `InventoryControl.run` + `BillingStatement.makeStatement` (p. 180-181). Two methods instead of eight change points: still an acceptable narrowing.

### When there is none

Three outcomes, in order (p. 181):

1. **Revisit the change points**: perhaps you are trying to do too much at once.
2. **Look for a pinch point for one or two changes** only.
3. **Test each change as close as possible**.

### The pinch point as a design tool

"A pinch point is a natural encapsulation boundary" (p. 182). A point where all the effects of a big piece pass is also the point where you do not need to know the internals to call, and where you do not need to look at the externals to understand. That is the definition of encapsulation.

Practical consequence: looking for pinch points makes **poorly distributed responsibilities appear** (p. 182). A pinch point is therefore both a test point and a slicing clue.

### The trap

"But be careful — it could be a trap" (p. 183). A pinch point gives an oasis: you have invested to make a cluster instantiable together, written the characterization tests, and you change "with impunity". The trap is to believe that the oasis is the system. The pinch point covers **the changes you have identified**, not the next ones.

## 6. Characterization tests (p. 185-189)

### What they are not

The chapter starts by disarming an expectation: **finding bugs is not the goal** (p. 185). Automated tests serve to specify a goal or to preserve a behavior. Bugs are found **later**, when a test fails on an unexpected change.

In legacy, if the goal becomes "find and fix all bugs", "we'll never finish" (p. 186).

### Definition

> "A characterization test is a test that characterizes the actual behavior of a piece of code." (p. 186)

No "it should do", no "I think it does". The test **documents what the system actually does**.

### The five-step algorithm (p. 186)

1. Put the code in a test harness.
2. Write an assertion **you know will fail**.
3. Let the failure say what the behavior is.
4. Change the test to expect the observed behavior.
5. Repeat.

The example is minimal (p. 186-187):

```java
void testGenerator() {
    PageGenerator generator = new PageGenerator();
    assertEquals("fred", generator.generate());  // fails
}
```

The failure says `expected:<fred> but was:<>`. You replace `"fred"` with `""`. Then you add an input and start again: the failure says `"<node><carry>1.1 vectrai</carry></node>"`, which becomes the expected value.

### "No moral authority"

This is the formula that lifts the objection "but if the code has a bug, I'm writing the bug into the test" (p. 188):

> "They don't have any moral authority; they just sit there documenting what pieces of the system really do."

A characterization test is not a gold standard. It is a **difference detector**. If the behavior is clearly wrong, you mark it as suspect and escalate (p. 188) — but you do not erase it from the test.

### How to characterize a class

Four heuristics (p. 189):

1. **Look for tangled logic areas**; introduce a *sensing variable* to verify that you really execute the area.
2. **List what can go wrong** as you discover responsibilities, and write the tests that trigger it.
3. **Test extreme values** of inputs.
4. **Test invariants** — the conditions that must be true throughout the object's life; you often have to refactor to discover them, and that refactoring teaches you the design.

And the writing rule: put yourself in the reader's shoes. Start with the simple cases that show the intent, then move to idiosyncrasies (p. 190). The order of the tests is documentation.

### The Method Use Rule (p. 189)

> Before you use a method in a legacy system, check to see if there are tests for it. If there aren't, write them.

It is a rule of **communication** as much as safety: the tests say what you can expect from a method. And making a class testable already improves its quality.

## 7. Targeted testing (p. 190-195)

Writing tests to understand is not enough. You must verify that they **cover the change**.

### The `FuelShare` example

You want to extract an `if` to `ZonedHawthorneLease.computeValue` (p. 190-191). What does not change: the `gallons < Lease.CORP_MIN` branch. What changes: the `else` branch, where `priceForGallons(gallons)` becomes `totalPrice` (p. 191-192).

The conclusion is a targeting principle: **you do not need to test what does not move; you need to exercise what moves**. A "sunny day" test that goes through the wrong branch proves nothing.

### The saving question: could the test pass another way?

> "When you write a test for a branch, ask yourself whether there is any other way that the test could pass, aside from executing that branch." (p. 192)

The counterexample is a conversion trap (p. 193). If `cost` is a `double` and you extract a method that returns a `long`, the runtime **silently truncates**. The following test passes anyway:

```java
share.addReading(1, new Date());
assertEquals(12, share.getCost());
```

Because `1 < 10`, `12.0` is added to `0`: no rounding is exercised. The test does not prove that the conversion is correct.

Four safeguards (p. 194):

1. Compute the expected values **by hand**, checking each conversion.
2. Use a debugger to see the conversions triggered.
3. Use a **sensing variable** to prove that the path is covered.
4. **Characterize a smaller piece**: extract methods and test the pieces.

### The final heuristic (p. 195)

1. Write tests on the **area** you are going to change, as many as needed to understand the behavior.
2. Then look at **what you are going to change precisely** and write the corresponding tests.
3. If you extract or move functionality, verify **case by case** that the behavior exists and is **wired correctly** — and exercise the conversions.

> "The most valuable characterization tests exercise a specific path and exercise each conversion along the path." (p. 194)

## 8. The practitioner's dashboard

| Question | Answer | Page |
|---|---|---|
| Where do I start an effect analysis? | the change points, then forward | 157 |
| How many propagation paths? | three (return, parameter, global), plus aspects | 165 |
| When to stop the analysis? | at the language firewalls (private, immutable, verified `const`) | 165-167 |
| Where to write the test? | at the interception point closest to the change | 178 |
| Several classes change? | look for a higher-level interception point | 178-180 |
| A single point covers everything? | it is a pinch point — but it depends on the changes | 180 |
| No pinch point? | reduce the batch of changes, or test as close as possible | 181 |
| What does the test contain? | the **actual** behavior, not the desired behavior | 186 |
| Does the test cover the branch? | ask whether it could pass another way | 192 |
| What to do with a bug found? | mark it suspect, escalate, do not erase it | 188, 190 |

## 9. What these chapters forbid

| Mistake | Why it is rejected | Page |
|---|---|---|
| "I test the method I change, that's enough" | A change can affect things far away; you must trace the effects | 151 |
| "A method that returns nothing has no effect" | It may modify a parameter or a global | 165 |
| "`const` guarantees that nothing changes" | False with `mutable` in C++ | 167 |
| "I write the tests from the specs" | In legacy, what the system **does** takes precedence over what it **should** do | 186 |
| "This test is wrong, I fix it" | A characterization test has no moral authority: it documents | 188 |
| "The test passes, so the branch is covered" | It may pass by another path | 192 |
| "I test the whole system, it will be safer" | A distant point costs a lot and the argument is fragile | 178 |
| "I found the pinch point, I'm safe" | It only covers the identified changes | 183 |

## 10. Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| You do not know which methods can change | Make an effect sketch from the change points | 157 |
| The effect analysis never stops | Know the language firewalls | 165 |
| A test depends on an unwritten rule | "But that would be stupid" is an assumption to verify | 167 |
| The test point is five classes away from the change | The argument is fragile and the setup costly | 178 |
| A single test covers eight change points | It is a pinch point, not proof of coverage | 180 |
| The test expects the value produced by the code, without understanding it | Acceptable for characterizing, to be marked if suspect | 188 |
| A branch test passes without executing the branch | Look for another path to success | 192 |
| A `double` → `int` conversion is never exercised | Choose inputs that force truncation | 193 |
| Tests are written without ever seeing them fail | You do not know whether they test anything | 186 |
