# The Money example — anatomy of a TDD session

The Money example occupies the first section of the book (p. 15-75). It is the pedagogical heart: Beck programs a multi-currency model inherited from Ward Cunningham, in Java, with JUnit, and **shows mistakes as much as successes**.

**Fidelity warning.** The manuscript is noisy: many tokens are duplicated (`public public`, `int int`, `Money Money`). Code excerpts in this file are reconstructed without that duplication, which is not Beck's text. The listings on p. 105 are corrupted to the point that the exact spelling is illegible. The final retrospective (p. 72) is truncated after the *Metaphor* section.

## 1. The problem and the Test List (p. 16)

A financial instruments report: stocks, prices, total. In single currency, everything adds up. In multi-currency:

```
IBM       1000 × 25 USD = 25 000 USD
Novartis   400 × 150 CHF = 60 000 CHF
total                    75 000 USD
```

Plus a rate table: CHF→USD = 1.5.

Beck's question is not "which object to create?" but:

> "what is the set of tests which, when passed, will demonstrate the presence of code we are confident will compute the report correctly?" (p. 16)

Two behaviors emerge: **adding** amounts in two currencies with conversion, and **multiplying** an amount by a number.

### The initial list

```
$5 + 10 CHF = $10 if CHF:USD is 2:1
$5 * 2 = $10
```

Role of the list: "to remind us what all we need to do, keep us focused, and tell us when we are finished" (p. 16).

### Choosing the first test

> "What object do we need first? Trick question. We don't start with objects, we start with tests (I keep having to remind myself of this, so I will pretend you are as dense as I am)." (p. 16)

The first item is too big. "Start small or not at all." We take multiplication.

**What this choice teaches**: the Test List is not an implementation plan, it is a queue of behaviors. You walk it until you find an item you are **sure** you can make pass.

## 2. The first test, and Fake It (p. 17-21)

### Writing the test as we would like the API to be

```java
public void testMultiplication() {
    Dollar five = new Dollar(5);
    five.times(2);
    assertEquals(10, five.amount);
}
```

> "When we write a test, we imagine the perfect interface for our operation. We are telling ourselves a story about how the operation will look from the outside. Our story won't always come true, but better to start from the best possible API and work backwards than to make things complicated, ugly, and 'realistic' from the get go." (p. 17)

Three smells are immediately noted instead of being fixed: public field, side effect, integer for an amount. They enter the list:

```
Make "amount" private
Dollar side-effects?
Money rounding?
```

**Method rule**: a smell noticed while writing a test is **noted**, not corrected on the spot. The list is the mechanism that keeps you from losing the thread.

### Making it compile with stubs

The test does not compile: four errors (class, constructor, method, field). Beck handles them one by one, "I always search for some numerical measure of progress", doing only the minimum:

```java
class Dollar
Dollar(int amount) { }
void times(int multiplier) { }
int amount;
```

### Red, then Fake It

Red bar: expected 10, got 0.

> "No, no. Failure is progress. Now we have a concrete measure of failure." (p. 18)

The problem is reformulated: no longer "give me multi-currency", but "make this test work, and then make the rest of the tests work". "Much simpler. Much smaller scope for fear."

Then the smallest possible implementation:

```java
int amount = 10;
```

> "the goal right now is not to get the perfect answer, the goal is to pass the test. We'll make our sacrifice at the altar of truth and beauty later." (p. 18)

### Why it is not finished

> "Oh joy, oh rapture! Not so fast, hacker boy (or girl). The cycle isn't complete. There are very few inputs in the world that will cause such a limited, such a smelly, such a naïve implementation to pass. We need to generalize before we move on." (p. 19)

### Where is the duplication?

It is between **the test data and the code data**: the `10` comes from a mental `5 * 2`.

> "That '10' had to come from somewhere." (p. 20)

No single step eliminates the 5 and the 2. Beck moves the assignment from the constructor to `times()`:

```java
int amount;
void times(int multiplier) { amount = 5 * 2; }
```

The test stays green. Then he recovers the 5 by storing it in the constructor (`this.amount = amount`), which allows `amount = amount * 2`, then replacing the constant with the parameter (`amount = amount * multiplier`), then `amount *= multiplier`.

**The lesson of the chapter is not "fake it"**: it is that Fake It is a **starting point for eliminating data duplication**, not an end. The complete sequence is: constant → named constant → variable → parameter.

### Dependency and Duplication (sidebar p. 19-20)

See `01-rules-and-rhythm.md` § 4. To retain here: the `amount = 10` implementation creates a **dependency** between test and code. The purpose of refactoring is to make it possible to write a **second** test without modifying the code.

## 3. Degenerate Objects — turning disgust into a test (p. 22-23)

Beck notices that `times()` modifies the `Dollar`. He wants to be able to write two successive multiplications on the same object. He does not fix the code: he **writes the test expressing the disgust**.

New test, with a new interface (`times()` returns an object):

```java
Dollar five = new Dollar(5);
Dollar product = five.times(2);
assertEquals(10, product.amount);
product = five.times(3);
assertEquals(15, product.amount);
```

> "Our guesses about the right interface are no more likely to be perfect than our guesses about the right implementation." (p. 22)

Then `return null;` — "Now the test compiles, but it doesn't run. Progress!" — then `return new Dollar(amount * multiplier);`.

### Moving to Obvious Implementation

Here Beck types directly what he believes right, "and prayed while the tests ran (short prayers, to be sure, because running the test takes a few milliseconds)" (p. 23).

### The underlying theme

> "The translation of a feeling (disgust at side effects) into a test (multiply the same Dollar twice) is a common theme of TDD." (p. 23)

The more you practice, the more you know how to translate aesthetic judgments into tests. Design discussion then becomes more precise: first *whether* the system should behave that way, then *how* to get there. "We can speculate about truth and beauty all we want over beers, but while we are programming we can leave airy-fairy discussions behind and talk cases."

## 4. Value Object, equality, triangulation (p. 24-26)

### The Value Object pattern

A `Dollar` must behave like a value: adding 1 to an integer does not change the original integer; every operation returns a new object.

> "the values of the instance variables of the object never change once they have been set in the constructor" (p. 24)

Benefit: no **aliasing**. "If I have $5, I am guaranteed that it will always and forever be $5. If someone wants $7, they have to make an entirely new object."

Two implications: every operation returns a new object; `equals()` must be implemented — "since one $5 is pretty much as good as another". `hashCode()` is noted in the list, "and get to it when it's a problem" (p. 24).

### The equality test, with Fake It

```java
public void testEquality() {
    assertTrue(new Dollar(5).equals(new Dollar(5)));
}
```

Fake implementation: `return true;`. Decisive comment:

> "You and I both know that 'true' is really '5 == 5' which is really 'amount == 5' which is really 'amount == dollar.amount'. If I went through these steps, though, I wouldn't be able to demonstrate the third and most conservative implementation strategy, triangulation." (p. 24)

### Triangulate

> "when we triangulate, we only generalize code when we have two more more examples [sic]. We briefly ignore the duplication between test and model code. When the second example demands a more general solution, then and only then do we generalize." (p. 25)

Second example: `assertFalse(new Dollar(5).equals(new Dollar(6)));` — then generalization:

```java
public boolean equals(Object object) {
    Dollar dollar = (Dollar) object;
    return amount == dollar.amount;
}
```

### The status of Triangulate

See `01` § 5. Two reservations to keep: Beck uses it **only** when the refactoring is not visible; and triangulation rules create an **infinite loop** (p. 104): once two assertions are written and the abstraction made, one assertion can be removed as redundant, which allows simplifying the implementation to a constant, which requires adding an assertion again.

## 5. Privacy — letting the test speak (p. 27-28)

The test must read as a statement, not as a sequence of operations. Beck replaces integer comparisons with `Dollar` comparisons, then **inlines** the temporary variable:

```java
public void testMultiplication() {
    Dollar five = new Dollar(5);
    assertEquals(new Dollar(10), five.times(2));
    assertEquals(new Dollar(15), five.times(3));
}
```

> "This test speaks to us more clearly, as if it were an assertion of truth, not a sequence of operations." (p. 27)

Consequence: `Dollar` is the only class using `amount` → `private int amount;`.

### The accepted risk

> "Notice that we have opened ourselves up to a risk. If the test for equality fails to accurately check that equality is working, the test for multiplication could also fail to accurately check that multiplication is working." (p. 28)

> "That is a risk you actively manage in TDD. We aren't striving for perfection. By saying everything two ways, as both code and tests, we hope to reduce our defects enough to move forward with confidence." (p. 28)

## 6. Franc-ly Speaking — accepted copy-paste (p. 29-31)

The first item (`$5 + 10 CHF = $10`) remains too big. Smaller prerequisite: `5 CHF * 2 = 10 CHF`. Test copied-edited, then **model code copied-edited**:

> "Stop. Hold on. I can hear the aesthetically inclined among you sneering and spitting. Copy and paste reuse? The death of abstraction? The killer of clean design?" (p. 29)

The four phases and their aesthetics (p. 29-30) are stated here. The rule that saves the chapter:

> "Now I'm sure you won't show anyone except your partner your code until you've removed the duplication." (p. 30)

To-do added: `Dollar/Franc duplication`, `Common equals`.

## 7. Equality for All, Redux — migrating to a superclass (p. 32-34)

Quote from Stegner (*Crossing to Safety*): a perfectly tidy workshop where the character has never made anything. "Preparing has been his life's work. He prepares, then he cleans up." The link: "We have avoided this trap in the last chapter. We actually got a new test case working. However, we sinned mightily so we could do it quickly. Now it is time to clean up." (p. 32)

### Migration in micro-steps

1. Create an empty class `class Money` → green tests.
2. `class Dollar extends Money` → green tests.
3. Push up the field: `protected int amount;` in `Money`, remove from `Dollar`.
4. Prepare `equals()` for transfer in three micro-steps, each validated: change the temporary variable's **type**, then the **cast**, then the **name** ("To be communicative").
5. Move `equals()` to `Money`.

Each step is a change **that cannot break**: "If Dollar extends Money, that can't possibly break anything. […] Can it? No, the tests still all run" (p. 32).

### Missing tests

Equality tests do not cover Franc/Franc.

> "Our sins in copying code are catching up with us. Before we change the code, we'll write the tests that should have been there in the first place." (p. 33)

Then the general rule: "write the tests you wish you had" / "retroactively test before refactoring" (p. 33).

### Reconciliation

`Franc extends Money`, remove the field, then **reconcile** `equals()`: type, cast, name. The two implementations being identical, the one in `Franc` is removed.

## 8. Apples and Oranges — the accepted smell (p. 35-36)

```java
assertFalse(new Franc(5).equals(new Dollar(5)));
```

The test fails: "Dollars are Francs. Before you Swiss shoppers get all excited, let's try to fix the code." Fix:

```java
public boolean equals(Object object) {
    Money money = (Money) object;
    return amount == money.amount && getClass().equals(money.getClass());
}
```

> "Using classes like this in model code is a bit smelly. We would like to use a criteria that made sense in the domain of finance, not the domain of Java objects. However, we don't currently have anything like a currency, and this doesn't seem like sufficient reason to introduce one, so this will have to do for the moment." (p. 35)

To-do added: `Common times`, `Francs != Dollars`, `Currency?`.

**Lesson**: an imperfect solution but **motivated by a test** is preferable to premature design. The `Currency?` item keeps the debt visible.

## 9. Makin' Objects — factory methods (p. 37-39)

The two `times()` are nearly identical; the subclasses "aren't doing enough work to justify their existence". But:

> "we can't do it with one big step, because that wouldn't make a very effective demonstration of TDD" (p. 37)
> "The next step forward is not obvious." (p. 37)

### The steps

1. **Reconcile signatures**: both `times()` return `Money`.
2. **Factory Method**: `Money.dollar(int)`.
3. **Follow the compiler**: `times()` is not defined on `Money` → make `Money` abstract.
4. **Generalize the factory in tests**: no client knows `Dollar` anymore.
5. **The suspicious test**: `testFrancMultiplication` tests nothing that the Dollar test does not already test. "If we delete the test, will we lose any confidence in the code? Still a little, so we leave it there. But it's suspicious." (p. 38)
6. **`Money.franc`** symmetrically.

**Criterion for deleting a test, formulated here**: the confidence you would lose by deleting it. Not coverage, not the number of assertions.

## 10. Times We're Livin' In — vocabulary and currency (p. 40-44)

### The vocabulary slip

Beck first writes "How do we want to implement currencies at the moment?" then corrects himself:

> "I blew it, again. Before the ruler comes out, I'll rephrase. How do we want to **test** for currencies at the moment?" (p. 40)

**Rule**: you do not ask yourself *how to implement*, you ask yourself *how to test*.

### The minimal representation

Sophisticated currency objects with flyweight factories are mentioned, then set aside: "However, for the moment Strings will do."

```java
public void testCurrency() {
    assertEquals("USD", Money.dollar(1).currency());
    assertEquals("CHF", Money.franc(1).currency());
}
```

### Refactoring in small steps

Store currency in a field → push up to `Money` → move constants to factories → fix the direct call to `Franc.times()` to use the factory.

### The rule on interruptions

> "The dogmatic answer is that we'll wait, not interrupting what we're doing. The answer in my practice is that I will entertain a brief interruption, but only a brief one, and I will never interrupt an interruption (rule thanks to Jim Coplien)." (p. 42)

### Step size, again

> "What I actually did just now was I worked in larger steps and made a stupid mistake half way through. I unwound a minute's worth of changes, shifted to a lower gear, and did it over with little steps." (p. 42)

> "TDD is a steering process—a little this way, a little that way." (p. 43)

## 11. The Root of all Evil — going backwards to move forward (p. 45-50)

Goal: a single `Money` class.

### The deliberate regression maneuver

The two `times()` cannot be made identical directly.

> "Sometimes you have to go backwards to go forwards, a little like a Rubik's Cube." (p. 45)

Beck **inlines** the factory methods he has just introduced ("I know, I know, we just called the factory method for the first time just one chapter ago. Frustrating, isn't it?"), then replaces constants with variables. Both bodies become identical.

**Lesson**: a refactoring can undo a previous refactoring. It is not a trajectory error, it is the trajectory.

### Experiment rather than reasoning

> "We could carefully reason about this given our knowledge of the system. However, we have clean code and we have tests that give us confidence. Rather than apply minutes of suspect reasoning, we can just ask the computer by making the change and running the tests. In teaching TDD I see this situation all the time—excellent programmers spending 5-10 minutes reasoning about a question that can be answered by the computer in 15 seconds." (p. 45)

> "Sometimes you should just ask the computer." (p. 46)

### `toString()` without a test

To read the failure message, Beck adds `toString()` without a test:

> "Whoa! Code without a test? Can you do that? We could certainly have written a test for toString() before we coded it. However: • We are about to see the results on the screen • Since toString() is only used for debug output, the risk of it failing is low • We already have a red bar, and we'd prefer not to write a test when we have a red bar. Exception noted." (p. 46)

### The unexpected red bar and the return to green

The message `expected:<10 CHF> but was:<10 CHF>` reveals that `equals()` compares **classes** instead of **currencies**.

> "we can't change model code without a test. The conservative course is to back out the change that caused the red bar so we're back to green. Then we can change the test for equals(), fix the implementation, and re-try the original change." (p. 46)

Actual sequence:

1. **Back out** → green.
2. **New test** `testDifferentClassEquality` → red.
3. **Fix**: `equals()` compares `currency()`.
4. **Resume the experiment** → green.
5. **Push up** `times()`.
6. **Remove subclasses**.
7. **Remove tests that have become structurally obsolete**: `testDifferentClassEquality` ("a test to ensure that the system works if there is a Franc class is a burden, not a help", p. 49), `testFrancMultiplication`, two assertions of `testEquality`.

**Review lesson**: a test can become harmful when the structure it protects no longer exists. Deleting it is an act of design, not a loss of coverage.

## 12. Addition, Finally — the metaphors (p. 51-54)

### The small test first

The full scenario is too big; Beck writes `$5 + $5 = $10`:

```java
public void testSimpleAddition() {
    Money sum = Money.dollar(5).plus(Money.dollar(5));
    assertEquals(Money.dollar(10), sum);
}
```

### Speed up, then deliberately slow down

> "We could fake the implementation by just return 'Money.dollar(10)', but the implementation seems obvious." (p. 51)

Then, on the **test** this time:

> "Having said that I was going to go much faster, I will immediately go much slower, not in getting the tests working, but in writing the test itself. There are times and tests that call for careful thought." (p. 51)

### Design reasoning

Dominant constraint: "the most difficult design constraint is that we would like most of the code in the system to be unaware that it is (potentially) dealing with multiple currencies" (p. 51).

Rejected strategy: convert everything immediately into a reference currency — "this doesn't allow exchange rates to vary easily".

Retained strategy: represent several rates, while letting arithmetic look like arithmetic.

> "When the object you have doesn't behave like you want, make another object with the same external protocol (an Imposter), but a different implementation." (p. 51)

On the origin of the idea:

> "How do you know to think of creating an imposter here? I won't kid you—there is no formula for flashes of design insight. Ward came up with the 'trick' a decade ago and I haven't seen it independently duplicated yet, so it must be a pretty tricky trick. TDD can't guarantee that you will have flashes of insight at the right moment. However, confidence-giving tests and carefully factored code give you preparation for insight, and preparation for applying that insight when it comes." (p. 52)

### The two metaphors

- **Wallet**: several banknotes of different values and currencies in the same wallet.
- **Expression**: `($2 + 3 CHF) * 5`. `Money` is the atomic form, operations produce `Expression`s (including `Sum`), and the result can be **reduced** to a single currency via rates.

"What in the real world applies exchange rates? A bank." → `Bank`.

Beck notes the literary inconsistency: "It's a little weird to be mixing the 'bank' metaphor and the 'expression' metaphor. We'll get the whole story told, and then we'll see what we can do about literary value." (p. 52)

### The test built line by line

```java
public void testSimpleAddition() {
    Money five = Money.dollar(5);
    Expression sum = five.plus(five);
    Bank bank = new Bank();
    Money reduced = bank.reduce(sum, "USD");
    assertEquals(Money.dollar(10), reduced);
}
```

Each concept is added because the test needs it: `Expression`, `Money.plus()`, `Bank`, `Bank.reduce()` stub.

## 13. Make It — working forward (p. 55-59)

### We do not check off until duplication is eliminated

> "We can't mark our test for $5 + $5 done until we've removed all the duplication. We don't have code duplication, but we do have data duplication." (p. 55)

The `10` hard-coded in the bank is the same data as the `5 + 5` in the test.

### Working forward

> "Before when we've had a fake implementation, it's been obvious how to work backwards to the real implementation. It's just been a matter of replacing constants with variables. This time, though, it's not obvious to me how to work backwards. So, even though it feels a little speculative, we'll work forwards." (p. 55)

### The accepted implementation test

`testPlusReturnsSum` checks that `five.plus(five)` returns a `Sum` whose `augend` and `addend` are `five`.

> "The test above is not one I would expect to live a long time. It is deeply concerned with the implementation of our operation, not its externally visible behavior. However, if we make it work, we expect we've moved one step closer to our goal." (p. 55)

**Rule**: an implementation test is a **stepping stone**, not a contract. It must be removed or replaced as soon as the external behavior is testable.

### Parameters chosen to break the fake

`testReduceSum` uses `3 + 4 = 7`.

> "I carefully chose parameters that would break the existing test." (p. 56)

**Rule**: a new test must make the old fake **impossible**, otherwise it forces no generalization.

### Temporary ugliness, then polymorphism

```java
if (source instanceof Money) return (Money) source;
```

> "Ugly, ugly, ugly. However, we now have a green bar, and refactoring is possible. Any time you are checking classes explicitly, you should be using polymorphism instead." (p. 58)

The refactoring: `reduce(String)` on `Sum`, then on `Money` (`return this;`), then in the `Expression` interface. `Bank.reduce` becomes `return source.reduce(to);`.

### The naming debt

`Bank.reduce` and `Expression.reduce` share the same name with different parameters. Beck has no satisfying solution in positional Java. The item stays in the list (p. 59).

## 14. Change — exchange rates (p. 60-63)

### The conversion test

```java
public void testReduceMoneyDifferentCurrency() {
    Bank bank = new Bank();
    bank.addRate("CHF", "USD", 2);
    Money result = bank.reduce(Money.franc(2), "USD");
    assertEquals(Money.dollar(1), result);
}
```

### Ugliness, then moving responsibility

First implementation: `Money.reduce` knows the rate.

> "Now, suddenly, Money knows about exchange rates. Yuck. The Bank should be the only place we care about exchange rates." (p. 60)

Fix: pass `Bank` as parameter. Order of changes: the caller, then the interface, then the implementations. "The methods have to be public because methods in interfaces have to be public (for some excellent reason, I'm sure.)"

### Eliminating the duplicated `2`

A rate table is needed, hence a currency pair key. Beck first tests whether a Java array can serve as key:

```java
public void testArrayEquals() {
    assertEquals(new Object[] {"abc"}, new Object[] {"abc"});
}
```

> "Nope. The test fails, so we have to create a real object for the key." (p. 61)

→ private class `Pair` with `equals()` and `hashCode()`, **without dedicated tests**, because written during a refactoring. `hashCode()` returns `0`: "'0' is a terrible hash value, but it has the advantage that it's easy to implement and it will get us running quickly" (p. 62).

### The unexpected red bar

The USD→USD rate should be 1, but the table does not contain it.

> "Since this was a surprise, let's write a test to communicate what we discovered." (p. 63)

```java
public void testIdentityRate() { assertEquals(1, new Bank().rate("USD", "USD")); }
```

> "Now we have three errors, but we expect them all to be fixed with one change." (p. 63)

**Rule**: a discovery made along the way turns into a test, even if the fix is one line. The test documents the assumption.

## 15. Mixed Currencies — the cascade (p. 64-67)

### The desired test first

```java
Expression fiveBucks = Money.dollar(5);
Expression tenFrancs = Money.franc(10);
Bank bank = new Bank();
bank.addRate("CHF", "USD", 2);
Money result = bank.reduce(fiveBucks.plus(tenFrancs), "USD");
assertEquals(Money.dollar(10), result);
```

> "This is what we'd like to write. Unfortunately, there are a host of compile errors. When we were generalizing from Money to Expression, we left a lot of loose ends laying around. I was worried about them, but I didn't want to disturb you. It's disturbing time, now." (p. 64)

### The two paths

"We can make it work quickly by writing a more specific test and then generalizing, or we can trust our compiler not to let us make mistakes." Beck chooses the specific version first.

It fails functionally: **15 USD instead of 10**. `Sum.reduce` adds the raw `amount`s.

```java
int amount = augend.reduce(bank, to).amount + addend.reduce(bank, to).amount;
```

### Generalizing from leaves to root

> "To avoid the ripple effect, we'll start at the edges and work our way back to the test case." (p. 65)

1. `Sum.augend` / `Sum.addend` become `Expression`.
2. `Money.plus(Expression)` and `Money.times()` return `Expression`.
3. `Expression` must include `plus()` and `times()`.
4. The test passes `tenFrancs` as `Expression` → it still works.
5. The test passes `fiveBucks` as `Expression` → cascading errors.
6. "Fortunately we have the compiler's to-do list to keep us focused." (p. 66)

The compiler becomes the Test List: each error indicates the next stub or declaration to add.

## 16. Abstraction, Finally — what we ship (p. 68-70)

### `Sum.plus`

```java
Expression sum = new Sum(fiveBucks, tenFrancs).plus(fiveBucks);
```

> "You are writing these tests not just to make your experience of programming more fun and rewarding, but also as a Rosetta Stone for future generations to appreciate your genius. Think, oh, think, of your readers." (p. 68)

### The cost of TDD

See `01` § 7. This is where Beck states it.

### `Sum.times`

```java
Expression times(int multiplier) {
    return new Sum(augend.times(multiplier), addend.times(multiplier));
}
```

Since `augend`/`addend` are `Expression`s, `times()` must be declared in the interface **before** it compiles, which forces `public` visibility on `Sum.times()` and `Money.times()`.

### The final experiment, and its failure

```java
public void testPlusSameCurrencyReturnsMoney() {
    Expression sum = Money.dollar(1).plus(Money.dollar(1));
    assertTrue(sum instanceof Money);
}
```

> "This test is a little ugly, because it is testing the guts of the implementation, not the externally visible behavior of the objects. However, it will drive us to make the changes we need to make, and this is only an experiment, after all." (p. 70)

Verdict: "There is no obvious, clean way […] to check the currency of the argument if and only if it is a Money. The experiment fails, we delete the test (which we didn't like much anyway), and away we go." (p. 70)

### The imperfect design we ship

> "Our design can only reflect our understanding. Less than perfect understanding implies a less than perfect design, and there is no such thing as perfect understanding. We still have to ship." (p. 70)

## 17. The retrospective (p. 72) — truncated

The announced plan: *Metaphor*, *JUnit Usage*, *Code Metrics*, *Process*, *Test Quality*. Only the *Metaphor* section appears in the file, and it breaks off.

> "Then, while I was writing this, I thought of using Expression as the metaphor and the design went in a completely different direction than it has gone before." (p. 72)

> "I really didn't expect the metaphor to be so powerful. A metaphor should just be a source of names, shouldn't it? Apparently not." (p. 72)

Genealogy: **vector** (Ward), **MoneySum**, **MoneyBag**, **Wallet**, then **Expression**. The first four metaphors imply a **flat** collection of `Money`; `Expression` frees itself from merging duplicated currencies. "The code came out cleaner and clearer than I've ever seen it before. I'm concerned about the performance of Expressions, but I'm happy to wait until I see some usage statistics before I start optimizing."

Final questions, without answers: "What if I got to rewrite everything I ever wrote 20 times? Would I keep finding insight and surprise every time? Is there some way to be more mindful as I program so I can squeeze all the insight out of the first three times? The first time?"

## 18. Design trajectory, in one table

| Step | Page | What is introduced | What is removed |
|---|---|---|---|
| Multiplication | 17-21 | `Dollar`, `times()` | the constant `10` |
| Degenerate objects | 22-23 | `times()` returns an object | in-place mutation |
| Equality | 24-26 | `equals()` | reference identity |
| Privacy | 27-28 | assertion by objects | public fields |
| Franc | 29-31 | `Franc` | — |
| Superclass | 32-34 | `Money` | `Dollar.equals`, `Franc.equals` |
| Currency | 35-36 | `getClass()` (provisional) | — |
| Factory | 37-39 | `Money.dollar`, `Money.franc` | `new` in tests |
| Currency field | 40-44 | `currency`, common constructor | constants in subclasses |
| Single class | 45-50 | concrete `Money` | `Dollar`, `Franc` |
| Expression | 51-54 | `Expression`, `Bank`, `Sum` | scalar computation |
| Polymorphism | 55-59 | `reduce` on `Expression` | `instanceof`, casts |
| Rates | 60-63 | `Pair`, rate table | rate coded in `Money` |
| Multi-currency | 64-67 | `Expression` everywhere | hard-typed `Money`s |
| Delivery | 68-70 | `Sum.plus`, `Sum.times` | the failed experiment |

## 19. Dead ends and accepted mistakes

| Page | Mistake | Handling |
|---|---|---|
| 2 | "Deadend in Money. Where, oh where?" | Announced, not reached in this file |
| 3 | Two USD→USD and USD→GBP tests that would have derailed it | Question left open: when to add an assertion to an existing test? |
| 30-31 | Copy-paste of model code | Accepted, with promise of immediate cleanup |
| 33 | Missing Franc/Franc tests | Written retroactively before refactoring |
| 35 | `getClass()` in the model | Recognized smell, extra design refused for lack of motivation |
| 42 | Steps too big, mistake halfway | Unwound, redone in smaller steps |
| 46 | `toString()` without a test | Documented exception |
| 46-47 | Experiment started on a red bar | Back out, missing test, resume |
| 57 | `Bank` parameter added in anticipation | "shame, shame on me" |
| 58-63 | Ugly code (`instanceof`, casts, `hashCode` = 0) | Tolerated on a green bar, with note |
| 63 | Unexpected red bar (USD→USD) | Isolation test |
| 70 | Experiment `testPlusSameCurrencyReturnsMoney` | Deleted with the test |
| 70 | Naming item `Reduce(Bank, String)` vs `reduce(...)` | Never resolved |

## 20. What the example teaches, in ten rules

1. **Start with the smallest test that represents progress**, not the full scenario (p. 16).
2. **Write the test as you would like the API to be** (p. 17).
3. **Note smells, do not fix them on the spot** (p. 17).
4. **Make it compile with stubs**, then only make it fail for the right reason (p. 17-18).
5. **Fake It is a beginning, not an end**: the constant must become an expression (p. 18-21).
6. **A new test must invalidate the previous fake** (p. 56).
7. **A test can be an implementation stepping stone** if it is recognized as such and removed afterward (p. 55).
8. **Data duplication between test and code is duplication** (p. 20, p. 55).
9. **An unexpected red bar is handled by returning to green, then writing the missing test** (p. 46).
10. **A test protecting a vanished structure is a burden, not a help** (p. 49).
