# Chapter 6 and chapter 23 — Adding tested code, editing without breaking (p. 57-76, 309-318)

Two chapters that answer the same constraint from two ends: **chapter 6** says how to add a feature when you do not have time to put the existing code under test; **chapter 23** says how to edit when you have no test to prove you are breaking nothing. Together, they form the user manual for emergencies.

An upfront warning, valid for the whole file: these techniques **add tested code, they do not test its use**. "When you use them, you are adding tested code into your system, but unless you cover the code that calls it, you aren't testing its use. Use caution" (p. 59).

## 1. The honest calculation of time

The chapter opens with the most frequent objection: "I don't have time to write tests, I have to deliver". Feathers does not sweep it aside — he takes it seriously and puts numbers on it (p. 57).

Two hours to put a piece under test, fifteen minutes for the change: "was it worth it?" (p. 57). The answer depends on three things you do not know when deciding:

- the time the change would have taken without tests;
- the debugging time if an error had slipped in;
- the time you will spend **re-reading** that code later.

And a non-accounting argument: changes **cluster**. "Typically, changes cluster in systems. If you are changing it today, chances are, you'll have a change close by pretty soon" (p. 57-58).

### The one-iteration experiment

Feathers proposes an experiment to teams: for one iteration, **no change without a test that covers it**. If someone thinks they cannot write the test, they call a quick meeting to ask the group whether it is possible (p. 58).

The beginning is "terrible": the team feels it is not moving forward. Then it discovers that it revisits better code, that changes become easier, and it does not want to go back (p. 58).

> "Remember, code is your house, and you have to live in it." (p. 58)

### The decision remains mercenary

Once the experiment is done, a cold case-by-case decision remains: how long to add the feature? In legacy, estimates are particularly difficult (p. 58). The book does not claim to make them easy; it proposes to **reduce the unknown** by trying to instantiate the class in a harness before deciding (p. 59).

If instantiation is possible, you test. If it is not and you cannot afford breaking the dependency, you see whether the change can be written **as new code**. That is the whole point of the four techniques that follow.

## 2. Sprout Method — pushing a new method

**Definition**: "When you need to add a feature to a system and it can be formulated completely as new code, write the code in a new method. Call it from the places where the new functionality needs to be" (p. 59).

### The example

`TransactionGate.postEntries(List entries)` posts dates and adds the entries to the bundle (p. 59-60). The new rule: do not add an entry that is already present. The invasive version mixes two operations in the loop and adds a temporary:

```java
List entriesToAdd = new LinkedList();
for (Iterator it = entries.iterator(); it.hasNext(); ) {
  Entry entry = (Entry)it.next();
  if (!transactionBundle.getListManager().hasEntry(entry)) {
    entry.postDate();
    entriesToAdd.add(entry);
  }
}
transactionBundle.getListManager().add(entriesToAdd);
```

The Sprout version extracts a `uniqueEntries(List)` method developed in TDD, then calls it:

```java
public void postEntries(List entries) {
  List entriesToAdd = uniqueEntries(entries);
  for (Iterator it = entriesToAdd.iterator(); it.hasNext(); ) {
    ((Entry)it.next()).postDate();
  }
  transactionBundle.getListManager().add(entriesToAdd);
}
```

"We still have a new temporary variable here, but the code is much less cluttered" (p. 61).

### The six steps

1. Identify the place of change (p. 61).
2. If the change fits in a sequence of instructions in a single place, **write the call** to a new method and comment it out (p. 61).
3. Determine the local variables needed and pass them as arguments (p. 62).
4. Determine whether the method must return a value; if so, assign the call (p. 62).
5. Develop the method in TDD (p. 62).
6. Uncomment the call (p. 62).

### Static as a staging area

When the class is too dependent to be instantiated, you can make the sprouted method a **public static method** (p. 62). Feathers describes it as a "staging area": at first it is ugly, then several statics share variables, you discover a class, move them there, and one day put them back as instance methods when the class is under test (p. 62).

### Assessment

| Advantage | Cost |
|---|---|
| Clearly separates the new from the old (p. 62-63) | You "abandon" the source method and its class for now (p. 62) |
| You see all the variables assigned, so you judge the context better (p. 63) | The source method remains in a strange state, with a single recent piece (p. 62) |
| The new method is tested, hence reusable (p. 62) | The call itself is not tested until you have covered the source method (p. 59) |

## 3. Sprout Class — pushing a new class

**When**: when `Sprout Method` is not enough — too many creation dependencies, hidden dependencies, refactoring too invasive to compile the class in a harness (p. 63).

**Definition**: "you can create another class to hold your changes and use it from the source class" (p. 63).

### The example

`QuarterlyReportGenerator::generate()` produces HTML from database results (p. 63-64). The request: add a header row to the table. The class is huge, putting it under test would take a day.

You create `QuarterlyReportTableHeaderProducer` (then `…Generator`), developed in TDD, and call it:

```cpp
QuarterlyReportTableHeaderGenerator producer;
pageText += producer.generate();
```

Feathers anticipates the reader's reaction: "He can't be serious. It's ridiculous to create a class for this change!" (p. 64). His answer is that the class can become a **concept**: `QuarterlyReportTableHeaderGenerator` and `QuarterlyReportGenerator` share `generate()` and can implement an `HTMLGenerator` interface (p. 65). "Some sprouted classes never fold back into the main concepts in the application. Instead, they become new ones" (p. 65).

### The two cases that lead to Sprout Class

1. **New responsibility**: the date check in `TaxCalculator` is not tax calculation, it is a calendar rule (p. 66).
2. **Class impossible to instantiate**: the small piece of functionality cannot be tested in the existing class (p. 66).

The boundary between the two is not sharp, and it is a judgment: "Whether a piece of functionality is strong enough to be a new responsibility is a judgment call" (p. 66).

### The six steps

1. Identify the place of change (p. 66).
2. Name a class that would do the work; write the creation and the call, then comment them out (p. 66).
3. Determine the local variables needed and pass them to the constructor (p. 66).
4. Determine whether the class must return values; add a method and the corresponding call (p. 66).
5. Develop the class in TDD (p. 66).
6. Uncomment (p. 67).

### Assessment

| Advantage | Cost |
|---|---|
| Moves forward with more confidence than an invasive change (p. 67) | **Conceptual complexity**: the existing abstractions are hollowed out (p. 67) |
| In C++, no existing header to modify (p. 67) | Things that should have stayed in the class end up in sprouts (p. 67) |
| The new header lightens compilation of the source class (p. 67) | The class may remain an orphan concept (p. 65) |

## 4. Wrap Method — wrapping an existing method

**Problem**: add behavior to an existing method without mixing it with the existing logic. The book names the trap: "temporal coupling" — grouping two things **only** because they must execute at the same time (p. 67). Later, you will want one without the other, and they will have merged.

### Form 1 — keep the public name

You rename the original method (`pay()` → private `dispatchPayment()`) and create a new `pay()` that calls the new behavior then the old one (p. 68):

```java
public void pay() {
  logPayment();
  dispatchPayment();
}
```

"Clients who used to call `pay()` don't have to know or care about the change" (p. 68).

### Form 2 — add an explicit name

If logging should be optional, you add a method that nobody existing calls (p. 69):

```java
public void makeLoggedPayment() {
  logPayment();
  pay();
}
```

### The steps

**Form 1** (p. 70):

1. Identify the method to change.
2. If the change fits in a sequence, **rename** the method and create a new method with the same name and same signature — respecting `Preserve Signatures` (p. 312).
3. Place the call to the old method in the new one.
4. Develop the new feature in TDD and call it from the new method.

**Form 2** (p. 70): develop the new method in TDD, then create a method that calls the new and the old one.

### Assessment

| Advantage | Cost |
|---|---|
| Does not increase the size of existing methods (p. 70) | The new behavior cannot be **interleaved** with the old one: it goes before or after (p. 69) |
| Makes the independence of the two features explicit (p. 70) | Forces you to invent a new name for the old code — often a bad one (p. 70) |

The book accepts the bad name: `dispatchPayment()` also computes pay. With tests, you would extract `calculatePay()` and `dispatchPayment(amount)` separately (p. 69-70). Without tests, you accept the provisional name.

## 5. Wrap Class — wrapping a class

**Definition**: the class counterpart of `Wrap Method`. You create a class that accepts the original in its constructor, does the new work, then delegates (p. 71).

### Two forms

**Decorator** — the wrapper class implements the same interface as the original, so clients see no difference (p. 71-72). The book details the pattern on `ToolController`: `raise`, `lower`, `step`, `on`, `off`, and stackable decorators (`StepNotifyingController`, `AlarmingController`, `ACMEController`) (p. 72-73).

**Non-decorator wrapper** — a class that accepts the object, does the work, then calls the original, used only where the behavior is wanted (p. 73-74).

### When to choose Wrap Class rather than Wrap Method

Two cases, stated unambiguously (p. 75):

1. **The added behavior is completely independent**, and you do not want to pollute the existing class with low-level or unrelated behavior.
2. **The class has become too big**: you wrap to "plant a stake" and provide a roadmap for future changes.

The second case is hard to get accepted: "if you can't present a compelling case to your coworkers, you might get beat up in the parking lot" (p. 75). Feathers's argument is that the biggest obstacle to improving a large codebase is **what the existing code makes you believe**: if you work every day in ugly code, you believe it will stay that way and that small gestures are pointless (p. 75). Yet, accumulated, they change the system in a few months (p. 75-76).

### The steps

1. Identify the method to change (p. 74).
2. Create a class that accepts the class to wrap as a constructor argument. If instantiating the wrapper is difficult, use `Extract Implementer` (p. 356) or `Extract Interface` (p. 362) on the wrapped class (p. 74).
3. Create in TDD a method that does the new work, then a method that calls the new and the old one (p. 74).
4. Instantiate the wrapper where the behavior is wanted (p. 74).

## 6. Sprout or Wrap? The choice rule

The book reduces the difference to one sentence (p. 74-75):

| Technique | What you do | When |
|---|---|---|
| **Sprout Method** | new method, called from the existing one | when the existing method **communicates a clear algorithm** to the reader (p. 75) |
| **Wrap Method** | you rename the existing one and replace it with a new one that does the new work then calls the old one | when the new feature is **just as important** as the old one (p. 75) |

After a Wrap, you often get a new high-level algorithm (p. 75):

```java
public void pay() {
  logPayment();
  Money amount = calculatePay();
  dispatchPayment(amount);
}
```

And for the class level:

| Technique | When |
|---|---|
| **Sprout Class** | the source class is impossible to instantiate, or the responsibility is new (p. 63, 66) |
| **Wrap Class** | the behavior is independent and you do not want to pollute, or the class is too big (p. 75) |

## 7. Chapter 23 — Editing without a net

The chapter starts from an observation that should stop any agent: **code does not break by itself**. "If you leave it alone, it never breaks. Short of the stray cosmic ray flipping a bit on your storage media, the only way it gets a fault is for someone to edit it" (p. 309).

So the only source of defect is editing. And the book proposes four disciplines to reduce that risk.

### 7.1 Hyperaware editing

Every keystroke changes behavior or does not change it (p. 310). Typing in a comment: no. Typing in a string literal: yes, if the code is called. Changing a numeric literal: yes, that is a functional change, not a refactoring (p. 310).

"This is the meat of programming, knowing exactly what each of our keystrokes does" (p. 310). The target state is not exhaustion, it is **flow**: "a state in which you can just shut out the world and work sensitively with the code" (p. 310).

What makes this state possible: feedback in less than a second. TDD and pair programming promote it (p. 310).

### 7.2 Single-goal editing

The description of disaster is tasty: you start a modification, you see a cleanup to do, you jump into another method, you discover it must change too, and "the last three quarters of it involve fixing all of the code they broke in the previous quarter" (p. 311). Sometimes it is fun. It is not efficient.

The discipline is a mantra: "**Programming is the art of doing one thing at a time**" (p. 312). In a pair, the ritual question is "What are you doing?" — if the answer contains more than one thing, you pick one (p. 312).

The concrete device: a **sheet of paper** next to the screen to note the method to handle next, and you finish the current edit (p. 312).

### 7.3 Preserve Signatures

Dependency-breaking refactorings are "particularly error-prone": they copy, move, create classes and methods (p. 312). And they are done **without tests**. Hence the rule: **do not change signatures**.

The example is a confession: Feathers wanted to "improve the design" while breaking a dependency, creating `OrderBatch` and `CompensationTarget` along the way, and introduced errors found much later (p. 313). The safe version keeps the parameters as they are:

```java
public void process(List orders, int dailyTarget,
                    double interestRate, int compensationPercent) {
  processOrders(orders, dailyTarget, interestRate, compensationPercent);
}

private static void processOrders(List orders, int dailyTarget,
                                  double interestRate, int compensationPercent) {
  ...
}
```

The mechanics are a copy-paste of the argument list, in six moves (p. 314):

1. Copy the whole argument list to the clipboard.
2. Type the declaration of the new method with `()`.
3. Paste the list between the parentheses.
4. Type the call with `()`.
5. Paste the list into the call.
6. Remove the types, keep only the names.

"When you do these moves over and over again, they become automatic and you can feel more confidence in your changes" (p. 314).

### 7.4 Lean on the Compiler

In a statically typed language, you can **provoke** compilation errors to find all the places to change. Two steps (p. 316):

1. Alter a declaration to cause errors.
2. Navigate to the errors and fix them.

The example: two global variables `domestic_exchange_rate` and `foreign_exchange_rate`. You create an `Exchange` class that contains them, then compile; each error indicates a use to rewrite as `exchange.domestic_exchange_rate` (p. 315).

**The limit is dangerous**: inheritance. If you comment out a method `getX()` in a class, the compiler may say nothing because a `getX()` method exists in the superclass (p. 316). You believe you found all uses, and you found nothing.

> "Lean on the Compiler is a powerful technique, but you have to know what its limits are; if you don't, you can end up making some serious mistakes." (p. 316)

### 7.5 Pairing is not an option

"I insist that you pair when you use the dependency-breaking techniques I've described in this book" (p. 317). The reason is simple: "working in legacy code is surgery, and doctors never operate alone" (p. 317).

## 8. What these chapters forbid

| Mistake | Why it is rejected | Page |
|---|---|---|
| "I added the tested method, so the feature is tested" | The call is not covered until the source method is | 59 |
| "I make the change inline, it's faster" | Mixes two operations, attracts the following code into the same method | 60 |
| "I rename and change behavior in the same step" | Two hats; if something goes wrong, you don't know which is to blame | 312 |
| "I take advantage of the dependency break to improve the design" | That is exactly the mistake told on p. 313: errors found late, without tests | 313 |
| "The compiler found everything" | False in the presence of inheritance: a same-named method in the superclass masks the omission | 316 |
| "I'll go around the other methods afterward" | Single-goal editing: note it, finish, then go | 312 |
| "Pairing slows us down" | It is required for the techniques without tests; it is the only second pair of eyes | 317 |

## 9. Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| A method contains a new block in the middle of an old one | Sprout Method or Wrap Method, not inline insertion | 60, 67 |
| A class with 15 responsibilities receives "just a small method" | Wrap Class, case 2: plant a stake | 75 |
| A diff renames, moves and adds | Three things; single-goal editing forbids it | 312 |
| A refactoring without tests changes a signature | Preserve Signatures: copy-paste the argument list | 312-314 |
| An `#ifdef` or a macro appears in production code | Preprocessing seam: maintenance cost, last resort | 34 |
| Nobody re-reads the edit | Hyperaware editing assumes feedback in seconds or a second pair of eyes | 310, 317 |
