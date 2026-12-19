# The first example — the video store, step by step

Source: chapter 1 (p. 13-45). This is the pedagogical heart of the book: a short program, a real change objective, and sixteen small steps. The listings in the file are degraded by OCR; the code below is reconstructed from the prose and the mechanics, not copied.

---

## 1. Why start with an example (p. 13)

"It is with examples that I can see what is going on. With principles it is too easy to make generalizations, too hard to figure out how to apply things" (p. 13).

Acknowledged dilemma: a large program would make the description unreadable ("even a slightly complicated example runs to more than a hundred pages"); a small one gives the impression that refactoring is not worth the effort. Hence the request to the reader to imagine the code as a fragment of a larger system: "Frankly it is not worth the effort to do the refactoring that I'm going to show you on a small program like the one I'm going to use. But if the code I'm showing you is part of a larger system, then the refactoring soon becomes important" (p. 13).

---

## 2. The starting point (p. 13-16)

Program: compute and print a statement of charges for a video store customer, with frequent renter points. Three movie types: `REGULAR`, `CHILDRENS`, `NEW_RELEASE`.

| Class | Role | Fields / methods |
|---|---|---|
| `Movie` | "just a simple data class" (p. 13) | `_title`, `_priceCode`; `getPriceCode()`, `setPriceCode(int)`, `getTitle()` |
| `Rental` | a rental | `_movie`, `_daysRented`; `getDaysRented()`, `getMovie()` |
| `Customer` | the customer | `_name`, `_rentals` (`Vector`); `addRental`, `getName`, `statement()` |

`statement()` does everything in a single loop: computing the amount per rental (`switch` on the price code), computing the points, accumulating the total, building the string.

Pricing rules:

- `REGULAR`: 2, then 1.5 per day beyond 2;
- `NEW_RELEASE`: 3 per day;
- `CHILDRENS`: 1.5, then 1.5 per day beyond 3.

Points: 1 per rental, +1 if a new release is rented for more than one day.

### The diagnosis (p. 16-17)

"I would describe it as not well designed and certainly not object oriented" (p. 16). Immediate nuance: for such a simple program, it does not matter — "There's nothing wrong with a quick and dirty simple program". But as a fragment of a complex system, the problem is real: the long routine does too much, and much of what it does should be done by the other classes.

Answer to the aesthetic objection: "The compiler doesn't care whether the code is ugly or clean. But when we change the system, there is a human involved, and humans do care" (p. 16).

### The two changes that motivate everything

1. **An HTML statement.** Impossible to reuse `statement`: you would have to write a new method duplicating its core. When the rules change, you would have to fix both consistently. "If you are writing a program that you don't expect to change, then cut and paste is fine. If the program is long lived and likely to change, then cut and paste is a menace" (p. 17).
2. **A reclassification of movies.** Users have not decided yet, but the change will affect pricing and points. "As an experienced developer you are sure that whatever scheme users come up with, the only guarantee you're going to have is that they will change it again within six months" (p. 17).

The program "may not be broken, but it does hurt" (p. 17).

> **Tip (p. 17)** — "When you find you have to add a feature to a program, and the program's code is not structured in a convenient way to add the feature, first refactor the program to make it easy to add the feature, then add the feature."

---

## 3. The first step is always the same: tests (p. 17-18)

"Whenever I do refactoring, the first step is always the same. I need to build a solid set of tests for that section of code" (p. 17). Justification: refactorings avoid most occasions for bugs, but "I'm still human and still make mistakes".

Tests built: a few customers, rentals of various types, generation of the strings, and comparison with reference strings checked by hand. Run with a single command, a few seconds, often.

Methodological point: the tests must be **self-checking** — either "OK" or the list of lines that differ. "It is vital to make tests self-checking. If you don't, you end up spending time hand checking some numbers from the test against some numbers of a desk pad, and that slows you down" (p. 17).

> **Tip (p. 18)** — "Before you start refactoring, check that you have a solid suite of tests. These tests must be self-checking."

---

## 4. Phase 1 — breaking up and redistributing `statement` (p. 18-35)

Goal: break up `statement` and move the pieces to better classes, so as to write `htmlStatement` with much less duplication. Presentation convention: code before on the left, code after on the right, with extracted or non-obviously modified code in bold (p. 18).

### Step 1 — `Extract Method` on the `switch` (p. 18-21)

First move: find a "logical clump". The `switch` is the obvious candidate.

Safety method: before refactoring, identify what can go wrong. List the local variables and parameters of the fragment:

- `each`: not modified → passed as a parameter;
- `thisAmount`: modified → if only one variable is modified, it can be **returned**.

Here `thisAmount` is initialized to 0 on each iteration and is not modified after the `switch`: the result of the call can be assigned to it.

Result: `statement()` calls `thisAmount = amountFor(each);`, and `private double amountFor(Rental each)` contains the `switch`.

**What the test reveals (p. 20-21).** "I didn't get off to a very good start—the tests blew up. A couple of the test figures gave me the wrong answer." Cause: the return type had been written `int` instead of `double`. "Foolishly I'd made the return type amountFor int instead of double." Java converts `double` to `int` without complaining, by rounding.

Lesson: "Here is the essence of the refactoring process illustrated by accident. Because each change is so small, any errors are very easy to find. You don't spend a long time debugging, even if you are as careless as I am" (p. 21).

> **Tip (p. 21)** — "Refactoring changes the programs in small steps. If you make a mistake, it is easy to find the bug."

Comparison with tooling: in Smalltalk, the Refactoring Browser does the extraction by highlighting the code and choosing "Extract Method" from a menu; "the tool doesn't make silly mistakes like mine. I'm looking forward to a Java version!" (p. 21).

### Step 2 — rename (p. 21-22)

`each` → `aRental`, `thisAmount` → `result`. Compile and test.

"Good code should communicate what it is doing clearly, and variable names are a key to clear code. Never be afraid to change the names of things to improve clarity" (p. 22).

> **Tip (p. 22)** — "Any fool can write code that a computer can understand. Good programmers write code that humans can understand."

Side practice: "I often refactor just when I'm reading some code. That way as I gain understanding about the program, I embed that understanding into the code for later so I don't forget what I learned" (p. 22).

### Step 3 — `Move Method` to `Rental` (p. 22-23)

Triggering observation: `amountFor` uses data from the rental but no data from the customer. "This immediately raises my suspicions that the method is on the wrong object. In most cases a method should be on the object whose data it uses, thus the method should be moved to the rental" (p. 23).

Application: first copy the code into `Rental`, adapt it to its new home (remove the parameter, call `getMovie()` and `getDaysRented()` directly), compile. The method is renamed `getCharge()` at the time of the move.

### Step 4 — delegate, replace references, delete (p. 23-25)

1. `Customer.amountFor` becomes `return aRental.getCharge();` — compile and test.
2. Find all references to the old method and replace them: `thisAmount = each.getCharge();`. Easy here because the method has just been created and has only one call site; in general, you have to search in every class likely to use it.
3. Delete the old method; "The compiler should tell me whether I missed anything"; test.

Acknowledged hesitation: "Sometimes I leave the old method to delegate to the new method. This is useful if it is a public method and I don't want to change the interface of the other class" (p. 25).

Deliberate deferral: "There is certainly some more I would like to do to Rental.getCharge but I will leave it for the moment and return to Customer.statement" (p. 25).

### Step 5 — `Replace Temp with Query` on `thisAmount` (p. 26-27)

`thisAmount` has become redundant: assigned the result of `each.getCharge()`, never modified afterwards. Replace its uses with `each.getCharge()`, compile, test.

General motivation: temporaries "cause a lot of parameters to be passed around when they don't have to be", they are lost from sight, and they are "particularly insidious in long methods" (p. 27).

Acknowledged cost: "Of course there is a performance price to pay; here the charge is now calculated twice. But it is easy to optimize that in the rental class, and you can optimize much more effectively when the code is properly factored" (p. 27).

### Step 6 — extract then move the frequent renter points (p. 27-28)

Same pattern: the responsibility is judged better placed on the rental ("It seems reasonable to put the responsibility on the rental", p. 27).

Variable analysis: `each` can be passed as a parameter; `frequentRenterPoints` already has a value before, but the extracted body does not **read** it — no need to pass it, provided you use a compound assignment (`+=`) at the call site.

Sequence: extraction, compilation, test; then move, compile, test — "With refactoring, small steps are the best; that way less tends to go wrong" (p. 28).

Result: `frequentRenterPoints += each.getFrequentRenterPoints();` and, in `Rental`:

```java
int getFrequentRenterPoints() {
  if (getMovie().getPriceCode() == Movie.NEW_RELEASE && getDaysRented() > 1)
    return 2;
  else
    return 1;
}
```

### Step 7 — remove the two totals (p. 30-34)

Reasoning: temporaries make sense only within their routine and therefore encourage long routines; the two totals (`totalAmount`, `frequentRenterPoints`) are needed for both the ASCII and HTML versions. Fowler applies `Replace Temp with Query` to both, because the queries are accessible to every method of the class and "thus encourage a cleaner design without long, complex methods" (p. 30).

1. `totalAmount` → `Customer.getTotalCharge()`.
   Difficulty: "This isn't the simplest case of Replace Temp with Query; totalAmount was assigned to within the loop, so I have to copy the loop into the query method" (p. 31).
2. Compile and test, then the same treatment for `frequentRenterPoints` → `Customer.getTotalFrequentRenterPoints()`.

**Critical assessment (p. 34).**

- Most refactorings reduce code; this one **increases** it, because Java 1.1 requires many statements for a summation loop ("Even a simple summing loop with one line of code per element needs six lines of support around it").
- Performance: the old code ran the loop once, the new one three times; an expensive loop "might impair performance". "Many programmers would not do this refactoring simply for this reason. But note the words if and might" (p. 34). Without profiling, it is impossible to know. "Don't worry about this while refactoring": optimization comes later, with more options.

Benefit: the queries are available to any code in `Customer`, and can be exposed in the interface if the rest of the system needs them.

### Step 8 — `htmlStatement`: changing hats (p. 34-35)

"I am now at the point where I take off my refactoring hat and put on my adding function hat" (p. 34).

`htmlStatement()` is written by reusing `each.getCharge()`, `getTotalCharge()`, and `getTotalFrequentRenterPoints()`; tests are added.

Benefit: no copy-paste, so a single place to change if the rules change; any other type of statement becomes quick to produce. "The refactoring did not take long. I spent most of the time figuring out what the code did, and I would have had to do that anyway" (p. 35).

Remaining duplication acknowledged: some code is still copied from the ASCII version, especially the loop setup. Other refactorings could clean it up, for example extracting the header, footer, and detail line — as in `Form Template Method`. That work is **not** done here (p. 35).

---

## 5. Phase 2 — replacing the price conditional with polymorphism (p. 35-44)

Trigger: users are about to change the classification of movies. Changing it today requires going into `getCharge` and `getFrequentRenterPoints` and touching the conditional code.

Opening diagnosis: "It is a bad idea to do a switch based on an attribute of another object. If you must use a switch statement, it should be on your own data, not on someone else's" (p. 35).

### Step 9 — `Move Method` of `getCharge` to `Movie` (p. 35-36)

The `switch` is on `getMovie().getPriceCode()`: it implies that `getCharge` should go to `Movie`. The method becomes `double getCharge(int daysRented)`: the duration, which is rental data, must be passed in.

Justification of the direction of the move, a decisive passage:

> "The method effectively uses two pieces of data, the length of the rental and the type of the movie. Why do I prefer to pass the length of rental to the movie rather than the movie type to the rental? It's because the proposed changes are all about adding new types. Type information generally tends to be more volatile. If I change the movie type, I want the least ripple effect, so I prefer to calculate the charge within the movie" (p. 36).

`Rental.getCharge()` becomes `return _movie.getCharge(_daysRented);`.

### Step 10 — same move for the points (p. 37)

`Rental.getFrequentRenterPoints()` delegates to `_movie.getFrequentRenterPoints(_daysRented)`, and `Movie` holds the test on `NEW_RELEASE`. Reason: "That keeps both things that vary with the type together on the class that has the type" (p. 37).

### The inheritance dead end (p. 37-39)

"At last … Inheritance": several movie types answer the same question differently, which suggests subclasses of `Movie` (`RegularPrice`, `ChildrensPrice`, `NewReleasePrice`), each with its own version of `charge`.

Explicit failure:

> "This allows me to replace the switch statement by using polymorphism. Sadly it has one slight flaw—it doesn't work. A movie can change its classification during its lifetime. An object cannot change its class during its lifetime" (p. 38).

Chosen solution: the **STATE** pattern (Gang of Four) — subclass the object that carries the price code, which makes it possible to change the price when needed.

STATE vs STRATEGY hesitation, left open: "Is this a state, or is it a strategy?" Does the price class represent a calculation algorithm (`Pricer`, `PricingStrategy`) or a state of the movie (`Star Trek X` is a new release)?

> "At this stage the choice of pattern (and name) reflects how you want to think about the structure. At the moment I'm thinking about this as a state of movie. If I later decide a strategy communicates my intention better, I will refactor to do this by changing the names" (p. 38-39).

Plan announced in three refactorings: `Replace Type Code with State/Strategy`, `Move Method` to bring the `switch` into the price class, `Replace Conditional with Polymorphism` to eliminate the `switch` (p. 39).

### Step 11 — `Self Encapsulate Field` on the type (p. 39)

Goal: ensure that every use of the price code goes through the accessors. Most methods already did (the code came from other classes), except the constructor: `_priceCode = priceCode;` becomes `setPriceCode(priceCode);`. Compile and test.

### Step 12 — the price classes (p. 39)

```java
abstract class Price {
  abstract int getPriceCode();
}
```

Three subclasses returning `Movie.CHILDRENS`, `Movie.NEW_RELEASE`, and `Movie.REGULAR` respectively. Compilation is possible at this stage.

### Step 13 — replace `_priceCode` with `_price` (p. 40)

`getPriceCode()` returns `_price.getPriceCode()`. `setPriceCode(int arg)` becomes a `switch` that instantiates `RegularPrice`, `ChildrensPrice`, or `NewReleasePrice`, with `default: throw new IllegalArgumentException("Incorrect Price Code")`. The field becomes `private Price _price;`.

Compile and test: "the more complex methods don't realize the world has changed" (p. 40) — that is the benefit of indirection.

### Step 14 — `Move Method` of `getCharge` to `Price` (p. 40-41)

`Movie.getCharge(int daysRented)` becomes `return _price.getCharge(daysRented);` and the full `switch` is transplanted into `Price.getCharge(int daysRented)`.

### Step 15 — `Replace Conditional with Polymorphism` (p. 41-42)

"I do this by taking one leg of the case statement at a time and creating an overriding method" (p. 42).

Order: `RegularPrice` first (the parent `switch` stays in place), compile and test; then `ChildrensPrice`; then `NewReleasePrice`; compile and test at each branch.

Verification trick: "To make sure I'm executing the subclass code, I like to throw in a deliberate bug and run it to ensure the tests blow up. Not that I'm paranoid or anything" (p. 42).

When all branches are covered, `Price.getCharge` is declared abstract: `abstract double getCharge(int daysRented);`.

### Step 16 — same treatment for the points (p. 42-43)

The `switch` becomes a simple `if` in `Price`; the method is moved from `Rental`/`Movie` to `Price` (`Movie` delegates to `_price`).

Acknowledged difference: "In this case, however, I don't make the superclass method abstract. Instead I create an overriding method for new releases and leave a defined method (as the default) on the superclass" (p. 43).

Result: `NewReleasePrice` returns `(daysRented > 1) ? 2 : 1`, `Price` returns `1` by default.

### Verdict on STATE (p. 43)

"Putting in the state pattern was quite an effort. Was it worth it?"

Gain: any change in pricing behavior, adding a price or price-dependent behavior, becomes much easier; the rest of the application is unaware of the pattern's use. For the little behavior there is today, the stakes are low; "In a more complex system with a dozen or so price-dependent methods, this would make a big difference" (p. 43).

Method cost and benefit: "All these changes were small steps. It seems slow to write it this way, but not once did I have to open the debugger, so the process actually flowed quite quickly. It took me much longer to write this section of the book than it did to change the code" (p. 43).

---

## 6. What to remember from the chapter (p. 44-45)

"This is a simple example, yet I hope it gives you the feeling of what refactoring is like" (p. 44).

Refactorings used, explicitly cited: `Extract Method`, `Move Method`, `Replace Conditional with Polymorphism`. They all lead to a better distribution of responsibilities and to code that is easier to maintain. The result "does look rather different from procedural style code, and that takes some getting used to. But once you are used to it, it is hard to go back to procedural programs" (p. 44).

> "The most important lesson from this example is the rhythm of refactoring: test, small change, test, small change, test, small change. It is that rhythm that allows refactoring to move quickly and safely" (p. 45).

### List of errors, dead ends, and acknowledged costs

| Page | Item |
|---|---|
| p. 20-21 | Genuine bug: `int` instead of `double`, silent to the compiler, caught by the tests. |
| p. 38 | Design dead end: one `Movie` hierarchy per type does not work, an object does not change class; detour through STATE. |
| p. 34 | Refactoring that **increases** code (`Replace Temp with Query` on the totals), because of Java 1.1 verbosity. |
| p. 34 | Performance cost accepted without measurement: loop run three times instead of once. Fowler refuses to conclude without profiling. |
| p. 35 | Residual duplication in `htmlStatement`; cleanup possible but not done. |
| p. 38-39 | STATE vs STRATEGY choice undecided, settled provisionally by vocabulary, revisable by renaming. |
| p. 13 | The example does not justify refactoring in itself: it must be imagined within a larger system. |
| p. 31 | `Replace Temp with Query` on `totalAmount` is not the simple case: assignment inside a loop, so the loop must be copied. |

---

## 7. The elementary moves visible in the example

| Move | Where | What it shows |
|---|---|---|
| `Extract Method` | p. 18, 27 | Isolate a "logical clump", name by intention |
| `Move Method` | p. 22-23, 35-37, 40-41 | Put the method on the object whose data it uses |
| Temporary delegation | p. 23-25 | Let the old method call the new one, then delete it |
| `Replace Temp with Query` | p. 26, 30-32 | Make the information accessible to the whole class |
| `Self Encapsulate Field` | p. 39 | Force all access through accessors before changing the representation |
| `Replace Type Code with State/Strategy` | p. 39-40 | Replace a code with an object when the code can change |
| `Replace Conditional with Polymorphism` | p. 41-42 | Move one branch at a time into a subclass |
| Deliberate bug | p. 42 | Prove that the test really exercises the new branch |
| Changing hats | p. 34 | Refactor first, add the feature next |

**What the example does not show**: concurrency, distributed systems, inner classes, reflection, threads (p. 10); nor the cases where refactoring fails for lack of tests.
