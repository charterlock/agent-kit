# Chapters 6 to 8 — Objects, errors and boundaries (p. 93-120)

These three chapters answer the same question from three angles: **where to place a boundary, and what is allowed to filter through it?** Chapter 6 (Robert C. Martin) decides between object and data structure, and shows that the choice is not aesthetic but determined by the future axis of change. Chapter 7 (Michael Feathers) moves the boundary outside the business code: errors must be a separate channel, not a tangle of `if`s and return codes. Chapter 8 (James Grenning) deals with the most concrete boundary, that of code we do not control — third-party libraries, APIs not yet designed — and proposes to absorb it behind a narrow, tested interface. The common thesis: **a badly placed boundary is not visible on reading, it is paid for on change**; a well-placed boundary makes change local and testing possible. The three chapters are also texts of method: they reason by cost of modification, not by purity of style.

## How to read this document

- **Source**: PDF of *Clean Code*, printed pages 93-120 (chapters 6, 7 and 8). All references `(p. N)` refer to the **printed page**, never to the PDF. Page 102 is blank ("This page intentionally left blank"): chapter 6 actually ends on p. 101, the bibliography occupying the end of that page.
- Chapters 7 and 8 are signed: Michael Feathers and James Grenning. Chapter 6 is by Robert C. Martin. These are not interchangeable voices; see § tensions.
- The listings are **degraded by extraction** (missing braces, truncated getters). They are not copyable as is; the reasoning, however, is intact. The precise damage is flagged along the text.
- Figures 8-1 and 8-2 are treated separately: the first is reproduced as a list of methods in the file, the second is a **missing diagram**.

**Page landmarks** (printed pagination):

| Pages | Content |
|---|---|
| 93-95 | Opening (private variables, reflex accessors); listings 6-1 to 6-4 (Point, Vehicle); access policy; anti-symmetry; start of 6-5 |
| 96-97 | End of 6-5; polymorphism (6-6); note on VISITOR; dichotomy and complement; myth of the universal object; start of Demeter |
| 98-99 | Demeter whitelist; train wreck; objects vs structures; direct access; beans; hybrids; hiding structure; levels of detail |
| 100-102 | `createScratchFileStream`; DTO; beans and listing 6-7 (`address.java`); Active Record; conclusion; bibliography; blank page |
| 103-105 | Opening of Feathers; listing 7-1 (return codes); 7-2 (exceptions); separation of concerns; `try` as transaction; start of TDD |
| 106-107 | `retrieveSection` and tightening the `catch`; unchecked; cost of checked (Open/Closed); context; exception classes |
| 108-110 | `ACMEPort`, three `catch`es, `LocalPort` wrapper; granularity; `MealExpenses`, `PerDiemMealExpenses`, Special Case; `registerItem` |
| 111-112 | `Collections.emptyList()`; do not pass `null`; `xProjection`, `InvalidArgumentException`, `assert`; conclusion |
| 113-115 | Opening of Grenning; vendor/user tension; figure 8-1 (`Map` methods); casts, generics, Java 5; `Sensors` class |
| 116-118 | Learning tests (Newkirk); three log4j loops; listing 8-1; zero cost and ROI; start of nonexistent code |
| 119-120 | `Transmitter`; figure 8-2 (missing diagram); `Adapter`, seam, `FakeTransmitter`; Clean Boundaries; bibliography |

## Chapter 6 — Objects and Data Structures (p. 93-101)

### The problem stated at the outset

The chapter opens on a practical contradiction: variables are declared `private` so that nobody depends on them, then a getter and a setter are mechanically added to each, which amounts to making them public with two function calls in between. The stated motivation is explicit: "We want to keep the freedom to change their type or implementation on a whim or an impulse." (p. 93). If the accessor exposes the representation, freedom is lost and `private` is only decoration.

This is the red thread of the chapter: **encapsulation is not a matter of visibility, it is a matter of choice of abstraction**. A getter that returns `double x` is as talkative as a public field; it only adds indirection.

### Data Abstraction (p. 93-95)

Two representations of a point in the plane are compared.

- **Listing 6-1, "Concrete Point"** (p. 94): two public fields `double x; double y;`. The Cartesian representation is the contract itself.
- **Listing 6-2, "Abstract Point"** (p. 94): an interface with `getX()`, `getY()`, `getR()`, `getTheta()`, and only two setters — `setCartesian(double x, double y)` and `setPolar(double r, double theta)`.

The reasoning is twofold, and that is what gives the example its value.

1. **Undecidability of the representation.** On reading the interface, one cannot tell whether the implementation is Cartesian, polar, or neither. The interface therefore exposes the essence (a point in the plane) without exposing the storage.
2. **Access policy.** Coordinates are read separately but written only in pairs, atomically: "The methods enforce an access policy." (p. 94). The point cannot exist in an inconsistent intermediate state between two setters. It is a free invariant, carried by the signature.

The second point is most often forgotten. An abstraction does not only summarize data: it can **forbid sequences of calls**. Two independent setters `setX` / `setY` allow a transient state; a single setter does not. The choice of interface is therefore a choice of safety, not of vocabulary. The methodological conclusion is clear: hiding the implementation is not reduced to interposing a layer of functions (p. 94); that layer hides nothing if the functions are mirrors of the fields. The chapter goes so far as to write that "Hiding implementation is about abstractions!" (p. 94).

The same reasoning is replayed with a vehicle (p. 94-95):

| Listing | Interface | What it betrays |
|---|---|---|
| 6-3, "Concrete Vehicle" | `getFuelTankCapacityInGallons()`, `getGallonsOfGasoline()` | Two concrete units, hence a tank gauged in gallons and probably raw storage |
| 6-4, "Abstract Vehicle" | `getPercentFuelRemaining()` | Nothing about the form of storage; a percentage is a presentation choice |

The text adds that in the first case one almost certainly guesses variable accessors, whereas in the second the form of the data remains entirely unknown (p. 94). The formula to remember closes the section: "The worst option is to blithely add getters and setters." (p. 95). "Blithely" — without thinking — is the important word: the chapter does not condemn accessors, it condemns their automaticity.

### Data/Object Anti-Symmetry (p. 95-97)

The section states the most quoted definition of the chapter, in two parts:

- **Object**: hides its data behind abstractions and exposes functions that operate on that data.
- **Data structure**: exposes its data and has no meaningful functions.

The text insists: these definitions are opposed term for term (p. 95) — complementary, not hierarchical. Everything else in the chapter follows from this anti-symmetry, summarized in the table below.

| Criterion | Object | Data structure |
|---|---|---|
| What is exposed | Functions (behaviors), named in the language of the domain | Fields (or accessors that copy them) |
| What is hidden | The representation, the storage, often the very existence of fields | Nothing: the form of the data *is* the contract |
| What adding a **type** costs | Nothing to existing functions: a new class implements the interface | Everything: every function that processes the data must be reworked |
| What adding a **function** costs | Everything: every class must be modified | Nothing to the data: one more function, the structures are intact |
| What this allows | Adding types without touching behaviors | Adding behaviors without touching data |
| Quick recognition | Interface without field, methods that tell intentions | Public fields or beans, behavior elsewhere (procedure class) |
| Typical risk | Over-abstracted objects or rigid hierarchies; scattered behaviors | Tentacular procedural code, chained `instanceof` |
| Canonical forms | Class with invariants, entity, value object | DTO, Active Record, `struct`, tuple, bean |

#### The Shape example (listings 6-5 and 6-6, p. 95-97)

**Procedural version (6-5).** `Square`, `Rectangle` and `Circle` are three structures without behavior (`topLeft`, `side`, `height`, `width`, `center`, `radius`). A `Geometry` class carries an `area(Object shape)` that tests `instanceof` in a cascade and throws `NoSuchShapeException` if no case matches. The style makes object programmers frown, and the text concedes that it is procedural — but it contests the disdain.

The reasoning is one of **compared cost**: adding `perimeter()` to `Geometry` touches no shape class, nor the classes that depend on it; adding a `Triangle` shape forces modification of **all** the functions of `Geometry`, and the final `throw` ceases to be an impossible case.

**Polymorphic version (6-6).** Each shape implements `Shape` and carries its `area()`. No `Geometry` class. The costs invert exactly: adding a shape touches no existing function; adding a function forces modification of all shapes.

The text emphasizes that these two conditions are exactly opposite (p. 96) — it is a toggle, not an improvement. The conclusion is formulated as a law: procedural code makes adding functions easy without touching structures; OO code makes adding classes easy without touching existing functions.

> Procedural code (code using data structures) makes it easy to add new functions without changing the existing data structures. (p. 97)

The complement is just as important: procedural code makes adding structures **difficult**, OO code makes adding functions **difficult** (p. 97). Footnote 1 (p. 96) is decisive and often omitted: `VISITOR` or double dispatch make it possible to get around the difficulty, but these techniques have their own cost and generally bring the structure back to that of a procedural program. In other words, the anti-symmetry is not removed; the cost is moved, as complexity, into the mechanism.

The practical consequence is a design criterion, not a preference: in a complex system, one **sometimes adds types** (then objects), **sometimes adds functions** (then structures + procedures). Choose by area of the system, not by team dogma. Hence the most useful sentence of the chapter: "Mature programmers know that the idea that everything is an object is a myth." (p. 97).

### The Law of Demeter (p. 97-100)

The law is presented as a heuristic: a module must not know the innards of the objects it manipulates. Its operational formulation is a **whitelist of recipients**. A method `f` of class `C` may call only the methods:

- of `C`;
- of an object **created** by `f`;
- of an object **passed as an argument** to `f`;
- of an object **held in an instance variable** of `C`.

And above all: the rule forbids calling methods on objects **returned** by one of these authorized functions (p. 98). The mnemonic formula — "talk to friends, not to strangers" (p. 98) — is shorter than the rule and about as precise: a returned object is a stranger, even if it was obtained through an authorized call.

#### Train Wrecks (p. 98)

The textbook case, which the footnote attributes to the Apache framework:

```java
final String outputDir = ctxt.getOptions().getScratchDir().getAbsolutePath();
```

The metaphor is that of coupled wagons. The text recommends splitting into intermediate variables (`Options opts = ...`, `File scratchDir = ...`), but it specifies at once that **splitting resolves nothing**: the function still knows the chain `ctxt → options → scratchDir → absolutePath`. The problem is not the length of the line, it is the amount of structure known by a single piece of code.

Then comes the central analytical move of the section: **the violation depends on the nature of the objects traversed**.

- If `ctxt`, `Options` and `ScratchDir` are **objects**, their internal structure must be hidden, and the navigation is a clear violation.
- If they are **data structures** without behavior, they naturally expose their content, and the Law of Demeter does not apply (p. 98).

That is why the chapter asserts that **accessors blur the question**: the same chain written as direct field access (`ctxt.options.scratchDir.absolutePath`) would trigger no suspicion. The problem is therefore not navigation in itself, but navigation in objects that claim to hide their data. The chapter notes that frameworks and standards ("beans") impose accessors even on trivial structures, which keeps the confusion alive (p. 98-99).

#### Hybrids (p. 99)

A hybrid is half object, half structure: it has functions that do real work **and** public variables (or accessors equivalent to public variables). Consequence: it is difficult to add functions to it *and* difficult to add structures to it. The verdict is final: it is the worst of both worlds (p. 99).

The diagnosis proposed is more interesting than the prohibition: a hybrid signals an author who **does not know what they want to be protected from** — functions or types. Footnote 4 (p. 99) links this defect to Fowler's *Feature Envy*: a method of one object envies another's data and goes to manipulate it there. A hybrid is therefore less a style error than a symptom of indecision about the boundary.

#### Hiding Structure (p. 99-100)

A legitimate question: if `ctxt` is a real object, how to obtain the absolute path of the scratch directory without violating the law? Two answers are examined and **both rejected**:

1. `ctxt.getAbsolutePathOfScratchDirectoryOption()` — leads to an explosion of methods in `ctxt`, one per need of each caller.
2. `ctx.getScratchDirectoryOption().getAbsolutePath()` — assumes the first call returns a data structure, which contradicts the hypothesis "`ctxt` is an object". The text judges both options unsatisfactory (p. 99).

The way out is a change of question, and this is the methodological lesson of the chapter: **do not ask for the information, ask for the action**. The code a little further down in the same module reveals the real intention — build a stream to a class file whose name is derived from the class name (p. 99). The right request therefore becomes:

```java
BufferedOutputStream bos = ctxt.createScratchFileStream(classFileName);
```

The chapter takes the opportunity to point out, in passing, a mixture of levels of detail (dots, slashes, extensions, `File` objects) that makes the code unreadable even once the law is respected (p. 99, references [G34] and [G6]). It is a useful reminder: respecting Demeter does not excuse writing unclean code.

The operational rule that emerges is therefore not "one dot maximum per line" — the chapter never says that — but: **if you must traverse an object, it is because the operation you were about to do belongs to that object**.

### Data Transfer Objects (p. 100-101)

The DTO is the canonical form of the data structure: public fields, no functions. Typical uses: communicating with a database, parsing messages on a socket; the DTO is often the **first stage** of a translation chain between raw data and application objects (p. 100).

The chapter then deals with the **bean** case (listing 6-7, `address.java`, p. 100-101): private fields manipulated by accessors. Its judgment is measured and a little ironic: the "quasi-encapsulation" of beans reassures object purists but generally brings no other benefit (p. 100). In other words, it is a DTO with ceremony.

**State of the listing**: `address.java` is heavily degraded by extraction — the constructor is truncated, several closing braces are missing, the getters follow one another without clear separation. The content (five fields, five-parameter constructor, five getters, no setters) can be reconstructed, but the code is not compilable as is. Do not use it as a style model.

### Active Record (p. 101)

An Active Record is a DTO augmented with navigation methods (`save`, `find`), generally the direct translation of a table. The danger is named bluntly: business rules are put there, which produces exactly the hybrid condemned above (p. 101).

The recommended solution is architectural and worth noting: treat the Active Record **as a data structure**, and place business rules in separate objects that hide their data — these objects probably containing instances of the Active Record (p. 101). It is the first appearance in these chapters of a clean separation between persistence and business, which prefigures layered architectures.

### Conclusion of chapter 6 (p. 101)

The summary is a pair of symmetrical sentences: objects facilitate adding types and hinder adding behaviors; structures facilitate adding behaviors and hinder adding structures. The prescription is not to choose a camp but to **choose by area**: objects where new types are expected, structures + procedures where new functions are expected. And the quality expected is explicitly an absence of prejudice: good developers understand these questions without parti pris (p. 101).

## Chapter 7 — Error Handling (p. 103-112)

### The framing: when error handling becomes the problem

Feathers starts with a concession: a chapter on errors in a book on clean code may surprise. Then he states the diagnosis that justifies the chapter: in many codebases, error handling **dominates** to the point that one no longer sees what the code does. The key sentence: "Error handling is important, but if it obscures logic, it's wrong." (p. 103). The criterion is therefore not robustness alone, but the **readability of the algorithm once errors are removed**. The following sections are so many ways to make errors invisible in the main flow, without removing them.

### Use Exceptions Rather Than Return Codes (p. 104-105)

**Listing 7-1 (p. 104)**: `DeviceController.sendShutDown()` in "return code" style. An invalid handle is represented by a sentinel constant (`DeviceHandle.INVALID`), the device state is tested, and each failure produces a `logger.log`. Result: `if`s nested over two levels, and the algorithm (pause, flush the queue, close) drowned in verification.

The problem is twofold, and the second is more serious:

1. The caller is cluttered: each call must be followed by a test.
2. **It is easy to forget the test** — and nothing in the type reminds one of it.

**Listing 7-2 (p. 104-105)**: the exception version. `sendShutDown()` reduces to a `try` / `catch (DeviceShutDownError e)`, and `tryToShutDown()` chains the shutdown operations one after another, without any test. `getHandle()` throws the exception at the source. The gain is not cosmetic: the two concerns that were mixed — the shutdown algorithm and error handling — are now separated and read independently (p. 105).

**Note on the listing**: `record` is used in the status test without a visible assignment in the excerpt (`retrieveDeviceRecord(handle)` is called without its return being assigned). It is an extraction gap, not necessarily in the original code; do not draw any conclusion about the author from it.

### Write Your Try-Catch-Finally Statement First (p. 105-106)

The argument is technical before being stylistic: an exception **defines a scope**. Entering a `try` means declaring that execution may stop anywhere and resume in the `catch`.

Hence the analogy that carries the whole reasoning: "try blocks are like transactions" (p. 105). The `catch` must leave the program in a consistent state whatever happens in the `try`. Writing the `try-catch-finally` **first** therefore means fixing the caller's contract before knowing how the implementation fails.

The demonstration is conducted in TDD, which is consistent with the point:

1. A test expects `StorageException` on an invalid file name.
2. A stub returns an empty list: the test fails, as expected.
3. The implementation opens a `FileInputStream` and catches `Exception` to translate it into `StorageException`: the test passes.
4. **Refactoring**: the `catch` is tightened to `FileNotFoundException`, the type actually thrown.
5. The rest of the logic is written next **between** stream creation and closing, assuming nothing goes wrong (p. 106).

Point 4 is the most instructive: catching broadly is temporary scaffolding, not a destination. And point 5 is the reward: the `try` zone becomes a space where one codes normally.

**Internal tension the chapter does not resolve**: the title says *try-catch-finally*, but the example contains **no `finally`**, and `stream.close()` is placed in the `try`, hence never executed if opening succeeds and the rest fails. The text discusses neither try-with-resources nor resource release in case of exception — although this is precisely the role of `finally` that it highlights. To be treated as a gap in the example, not as a recommendation.

### Use Unchecked Exceptions (p. 106-107)

The tone is peremptory: "The debate is over." (p. 106). The historical argument is honestly recalled: when Java was introduced, *checked* exceptions seemed excellent, since they write into the signature all possible failures and make compilation fail in case of disagreement. Then the empirical argument: neither C#, nor C++, nor Python, nor Ruby has checked exceptions, and robust software is written in all these languages. So the question is not "is it useful?" but "is it worth its price?".

**The price** is named precisely: a violation of the Open/Closed principle. A checked exception thrown at the bottom of the stack forces **every** intermediate method to declare `throws` or to catch. A local modification forces a cascade of signature changes up to the top, with recompilation and redeployment of modules that changed nothing. And the consequence is more serious than a build cost: "Encapsulation is broken because all functions in the path of a throw must know about details of that low-level exception." (p. 107). The exception, meant to allow handling an error **remotely**, forces the whole path to know the local detail.

The final nuance is important and often caricatured: checked exceptions can be useful in a **critical library**, where the caller *must* catch them; in application development, the dependency cost wins (p. 107).

### Provide Context with Exceptions (p. 107)

A short section, a simple principle: an exception must make it possible to determine **the source and location** of the error. The stack trace gives the location but not the intention: it does not say which operation failed or why it was attempted. A message is therefore needed that names the operation and the type of failure, and enough information to log in the `catch`. The criterion is **downstream use**: one does not write a message for oneself, one writes it for the person (or system) who will catch it.

### Define Exception Classes in Terms of a Caller's Needs (p. 107-109)

Three classifications of errors are possible: by source (which component), by type (device, network, bug), or **by the way one catches them**. The chapter decides: in an application, it is the third that counts.

**The bad example** (p. 108): a call to a third-party library (`ACMEPort`) whose three distinct exceptions — `DeviceResponseException`, `ATM1212UnlockedException`, `GMXError` — are caught by three blocks that do **the same thing**: `reportPortError`, a log, and continue. The duplication is not a copy-paste accident: it reveals that the breakdown of exceptions belongs to the vendor, not to the caller.

**The correction** (p. 108-109): a `LocalPort` class wraps `ACMEPort` and **translates** the three exceptions into a single one, `PortDeviceFailure`. The calling code becomes a single `try` / `catch (PortDeviceFailure e)`. The wrapper does not remove the information: the original exception is passed as the cause.

The chapter generalizes: wrapping third-party APIs is a **best practice**, for three cumulative reasons (p. 109) — one minimizes the dependency (hence can change library), makes mocking easier in tests, and is not tied to the vendor's design choices.

Then the granularity rule, which is the real content of the section: "Often a single exception class is fine for a particular area of code." (p. 109). The information carried by the exception distinguishes cases. A distinct class is created only if one wants to **catch one and let the other pass**. It is a criterion of use, not of taxonomy.

### Define the Normal Flow (p. 109-110)

A logical consequence of the previous sections: if one wraps APIs and places a handler above, error detection migrates to the **edges** of the program and the core becomes a bare algorithm again. This is desirable most of the time — but not always, because sometimes one does not want to interrupt the calculation.

**The example** (p. 109): expense report calculation. If meals are spent, their total is added; otherwise, the employee receives a daily allowance. Written with an exception, this gives a `try` / `catch (MealExpensesNotFound e)` that adds the allowance. Technically correct, but the exception **is** a normal business case: it disrupts reading to signal the absence of data.

**The solution** (p. 110): `ExpenseReportDAO` always returns a `MealExpenses`; in the absence of expenses, it returns a `PerDiemMealExpenses` whose `getTotal()` returns the allowance. The client code becomes two lines again without `try`.

It is the **Special Case Pattern** (reference to Fowler): a class or object configured to handle the special case in place of the client, the exceptional behavior being encapsulated in the special object (p. 110).

The distinction to keep: the exception remains justified for what is **truly abnormal** (invalid handle, missing file); it is not for an **expected branch of the business**. The test is simple: if the case is documented in the business rule, it is not an exception, it is a value.

### Don't Return Null (p. 110-111)

The chapter then attacks what it calls things "that invite errors", the first being returning `null`.

The example (p. 110) is a `registerItem` with three nested `if (x != null)`. The text concedes that this may seem normal in an accustomed codebase, then asserts that it is bad. The reasoning is one of transferred burden: returning `null` is creating work for oneself and handing the problem to callers (p. 110). A single forgotten check is enough.

The reductio ad absurdum is well built: in the example, `persistentStore` is **not** tested. If it is null, the application throws a `NullPointerException`. And the rhetorical question closes the debate: what can a `NullPointerException` handler coming from the depths possibly do? Nothing useful.

Hence the reversal: the problem is not the missing check, it is that there are too many checks (p. 110) — the defect is the `null` regime that makes them necessary. Two remedies: throw an exception, or return a *special case* object; and if the third-party API returns `null`, wrap it to convert that `null` into one of the two.

**The list case** (p. 111) generalizes the remedy: `getEmployees()` can return `null`, which forces an `if` before the loop. By returning `Collections.emptyList()`, the test is removed and the loop is made unconditional. The empty collection is the natural *special case* of collections: iterating over nothing is a well-defined behavior.

### Don't Pass Null (p. 111-112)

The counterpart, more severe: "Returning null from methods is bad, but passing null into methods is worse." (p. 111). The reason is structural: a null argument **contaminates** all methods called downstream, whereas a null return contaminates only the immediate caller.

The example `MetricsCalculator.xProjection(Point p1, Point p2)` (p. 111-112) is a textbook dead end. What to do if `null` is passed?

1. **Let the NPE happen**: poor information, late diagnosis.
2. **Throw an `InvalidArgumentException`**: slightly better, but the text objects that a handler must then be defined — and asks what useful action it could possibly take (p. 112). An exception on a call bug cannot be fixed at runtime.
3. **`assert`s**: good documentation, but the text observes that the problem is not resolved (p. 112): if someone passes `null`, the runtime error remains.

The conclusion is an acknowledged admission of helplessness, immediately converted into a rule: "In most programming languages there is no good way to deal with a null that is passed by a caller accidentally." (p. 112). So `null` as an argument is **forbidden** by default. Benefit: a `null` in an argument list becomes a bug signal, not a case to handle.

It is a rule of convention, not of language: the chapter discusses no type mechanism that would enforce it, and proposes only collective discipline. It holds only if the whole team applies it.

### Conclusion of chapter 7 (p. 112)

Readability and robustness do not oppose each other: they are obtained together **if** error handling is treated as a separate concern, visible and reasonable independently of the main logic. The success criterion is therefore twofold: the nominal code reads as if it could not fail, and the error code reads as a policy, not as a patch.

### Summary table — errors

| Practice | Reason | Page |
|---|---|---|
| Throw an exception instead of returning a code | Removes the mandatory test after each call and the omission that goes with it; separates algorithm and error | 104-105 |
| Write `try-catch-finally` first | An exception defines a transactional scope; the caller's contract is fixed before the implementation | 105 |
| Drive this choice with a test that forces the exception | Builds the scope before the logic; allows tightening the `catch` afterwards | 105-106 |
| Prefer unchecked exceptions | Checked ones violate Open/Closed and break encapsulation along the whole path of the throw | 106-107 |
| Nuance: checked useful in critical libraries | The caller *must* then handle the failure; acceptable, even required, cost | 107 |
| Provide context (operation + failure type) | The stack trace locates but does not explain the intention; the message serves the `catch` | 107 |
| Classify exceptions by caller need | It is the only classification that reduces duplication in the catcher | 107-108 |
| Wrap third-party APIs and translate exceptions | A single class for an area; dependency minimized; mocking made easier | 108-109 |
| One exception class per area, unless filtering is needed | Distinction is made by content; a subclass is justified only if one wants to catch one and let the other pass | 109 |
| Model a normal business case as a *special case* object | Avoids an exception for an expected branch; the client has no `try` anymore | 109-110 |
| Do not return `null` | Transfers the burden to the caller; a single omission is enough to bring the application down | 110-111 |
| Return an empty collection rather than `null` | Makes the loop unconditional; iterating over nothing is defined | 111 |
| Do not pass `null` | Contaminates everything downstream; no useful handler exists for a call bug | 111-112 |
| Do not rely on `assert` for this | Documents the intention but does not change runtime behavior | 112 |

## Chapter 8 — Boundaries (p. 113-120)

### The framing: we control almost nothing

Grenning starts from an observation of software economics: one buys packages, uses open source, depends on other teams. One must therefore integrate foreign code **cleanly**. The boundary here is in the literal sense: the place where our code meets someone else's, with its conventions, its release rhythm and its defects.

### Using Third-Party Code (p. 114-115)

The section begins with a tension of interests, formulated precisely:

- the **vendor** seeks broad applicability, hence a generic interface;
- the **user** wants a narrow interface, tailored to their need.

It is this tension that produces boundary problems. The example is `java.util.Map` (figure 8-1, p. 114).

**Figure 8-1** is not an image in the source file: it is a list of methods (`clear`, `containsKey`, `entrySet`, `get`, `put`, `putAll`, `remove`, `size`, `values`, plus the methods inherited from `Object`: `equals`, `hashCode`, `getClass`, `notify`, `wait`…). It is therefore entirely available, but as a list, without the book's layout.

The reasoning on `Map` is a reasoning by **unwanted capabilities**:

- one wants no recipient to delete entries — but `clear()` and `remove()` are in the interface;
- one wants to restrict the stored types — but `Map` does not really constrain the objects placed in it (p. 114).

The concrete case: a `Map sensors` and, everywhere, `Sensor s = (Sensor) sensors.get(sensorId)`. The cast is repeated, the type is an implicit convention, and readability is worse. Generics (`Map<Sensor>`) improve readability (p. 115), **but do not solve the underlying problem**: `Map<Sensor>` still offers more capability than needed, and the `Map` type leaks everywhere in the system.

The decisive argument is one of cost of change, backed by a real precedent: when generics arrived with Java 5, the interface changed; entire systems were prevented from benefiting because of the number of sites to rework (p. 115). A leaking boundary is paid for years later.

**The solution** (p. 115): a `Sensors` class that keeps the `Map` private and exposes only `getById(String id)` (with the cast inside). Three benefits:

1. the boundary interface (`Map`) is **hidden** and can evolve without impact;
2. the use of generics becomes an **implementation detail** again;
3. the interface is **tailored and constrained** for the application, hence "easier to understand and harder to misuse" (p. 115), and can carry design and management rules.

The final prescription is narrower than "encapsulate everything": do not let a `Map` (or any boundary interface) circulate in the system; keep it in the class, or family of classes, that uses it; avoid returning it or accepting it in a public API (p. 115).

### Exploring and Learning Boundaries (p. 116)

A methodological observation: it is not our job to test third-party code, but it may be in our interest to write tests **on** the third-party code we use.

The problem is posed as an addition of difficulties: learning the library is hard, integrating it is hard, and doing both at once is doubly hard (p. 116). The usual consequence: long debugging sessions looking for whether the bug is ours or theirs.

**The alternative**: write tests to explore our understanding of the API, before using it in production code. Jim Newkirk calls them **learning tests** (p. 116). Their definition is operational: one calls the API **as one intends to use it**, one runs controlled experiments, and the tests bear on what one wants **to obtain** from the API, not on the totality of its behavior.

### Learning log4j (p. 116-118)

1. **First test**: `Logger.getLogger("MyLogger")` then `logger.info("hello")`. Result: an error demanding an `Appender`. Lesson: the logger is not enough, an output channel is needed.
2. **Second test**: a `ConsoleAppender` is added. Result: the appender has no output stream. Counter-intuitive lesson: a "console" appender does not know that it writes to the console.
3. **Third test**: `new ConsoleAppender(new PatternLayout("%p %t %m%n"), ConsoleAppender.SYSTEM_OUT)`, after `removeAllAppenders()`. Result: it works. Then experimentation continues: removing `SYSTEM_OUT` still works, removing the `PatternLayout` breaks again.

The diagnosis is a judgment on the library, not on the learner: the default constructor is "unconfigured", which is neither obvious nor useful, and the author concludes: "This feels like a bug, or at least an inconsistency, in log4j." (p. 117). It is a point of method: a learning test also documents the **oddities** of the API, and makes them debatable instead of letting them become team folklore.

**Listing 8-1** (`LogTest.java`, p. 117-118): three tests — `basicLogger` via `BasicConfigurator.configure()`, `addAppenderWithStream`, `addAppenderWithoutStream` — and a `@Before` that resets the state to zero (`removeAllAppenders()` on the logger **and** on the root logger). This `@Before` is the most important part of the listing: it shows that the library's global state is a test trap, and that isolation is paid for by explicit reset.

The practical conclusion: once knowledge is acquired, it is **encapsulated** in one's own logger class, so that the rest of the application is isolated from the log4j boundary (p. 118). The learning test is not a deliverable; it is the material of an abstraction.

### Learning Tests Are Better Than Free (p. 118)

Three arguments, of increasing strength:

1. **Zero cost**: the API had to be learned anyway; the test is an isolated and precise way to do so (p. 118).
2. **Positive return**: on version upgrades, the tests are replayed to detect behavioral differences. One gets an immediate alert instead of a distant regression.
3. **Boundary contract**: even without a need to learn, a clean boundary should be bordered by outgoing tests that exercise the interface **as the production code does**. Without them, migration is postponed longer than it should be (p. 118).

This third point is the strongest and the least practiced: it turns learning tests into **conformance tests** of the vendor, executable at each new version. The maintenance cost is real but the chapter does not quantify it (see § limits).

### Using Code That Does Not Yet Exist (p. 118-119)

A third type of boundary: the one separating the **known from the unknown**. Sometimes the other side is unknowable for now, sometimes one chooses not to look further.

**The story** (p. 118-119): a team develops a radio communication system; the "Transmitter" subsystem is poorly known and its interface is not defined. The team refuses to be blocked and starts far from the unknown area.

Two ideas combine here.

- **The interface as expression of the need.** By hitting the boundary, the team discovers what it **wants** to say to the transmitter: tune it to the provided frequency and emit an analog representation of the stream data (p. 119). It makes an interface of its own, `Transmitter`, with a `transmit(frequency, dataStream)` method. It is "the interface we wished we had" (p. 119).
- **Control as benefit.** Writing the interface one would have wanted puts it under one's control, which keeps the client code readable and focused on its objective.

**Figure 8-2** ("Predicting the transmitter") is a **missing diagram** from the file: only its caption and commentary remain. The text nevertheless allows reconstructing the architecture: `CommunicationsController` is isolated from the transmitter API by the homegrown interface; when the real API is defined, a `TransmitterAdapter` (ADAPTER pattern, [GOF]) bridges the gap and concentrates in a single place what will need to change when the API evolves (p. 119).

The secondary benefit is a test **seam** ([WELC]): a `FakeTransmitter` makes it possible to test `CommunicationsController` without hardware, and boundary tests will be able to check, once the API is known, that it is used correctly (p. 119).

The reasoning is that of an **explicit bet**: one bets on the shape of the need, not on the implementation. The cost of the bet is the adapter to write and the risk of a gap with the real API; the benefit is not being blocked and discovering one's own requirements earlier.

### Clean Boundaries (p. 120)

The conclusion brings everything back to an economics of change:

- at boundaries, interesting things happen — including change;
- a good design absorbs change without massive investment;
- when the code is not under our control, the investment must be protected.

Two prescriptions: **clear separation** and **tests that define expectations**; and above all, avoid too much code knowing the third party's peculiarities. The final formula deserves to be kept as a design criterion: "It's better to depend on something you control than on something you don't control, lest it end up controlling you." (p. 120). The mechanism is deliberately banal: very few places in the code reference the boundary; one wraps (like `Sensors` for `Map`) or adapts (like `TransmitterAdapter`). In both cases: the code speaks our language, usage is consistent across the boundary, and maintenance points are reduced (p. 120).

### Summary table — boundaries

| Situation | Technique | Cost |
|---|---|---|
| `Map` (or any broad interface) circulates in the system | Dedicated class (`Sensors`) that keeps the `Map` private and exposes a business method | One class to write; cast and generics confined; the interface can evolve without propagation |
| Boundary type accepted/returned by a public API | Forbid: keep it in the class or family of classes that uses it | Review discipline; sometimes a conversion layer |
| Unknown third-party API, opaque documentation | Learning tests: call the API as one intends to use it, encode what one learns | Writing time, judged zero because learning was needed anyway |
| New version of a dependency | Replay learning tests as conformance tests | Test maintenance; immediate alert on gaps |
| Third-party API whose exceptions are too fine-grained | Wrapper translating to a single exception for the area | Indirection; gain: a single `catch`, dependency minimized, mocking made easier |
| API that does not exist yet | Define the desired interface (`Transmitter`), then an `Adapter` when the API arrives | An adapter to write; risk of gap with the real API; gain: no blocking, better testing |
| Need to test code depending on a third party | Seam: homegrown interface + fake | A test double to maintain |
| Missing boundary (the third party everywhere) | This is the case to fix: only a few contact points | The cost is deferred, never avoided: it appears at version upgrade |
| Premature boundary (abstracting everything as a precaution) | Nothing in the chapter recommends it; encapsulate what is **used** at the boundary | Over-abstraction: empty classes, useless adapters |

## Tensions

### Encapsulation vs direct access

Chapter 6 does not say "hide everything". It says that **access must be a decision**, not a reflex. The tension is real: hiding data protects the freedom to change the representation; exposing accessors gives an extension point and reassures the frameworks that require them (beans); but an accessor per field is an admission — the structure is public, only disguised.

Chapter 6 accepts the discomfort and names it: if structures had public fields and objects private fields, reading would be clear; it is the intermediate conventions that blur the diagnosis (p. 98). Its practical position: accept the local convention, but **know** which of the two natures one is writing, because it is that nature which determines the costs of change.

### Checked vs unchecked exceptions

Feathers decides, but the tension remains alive in the text itself: checked exceptions **document** failure in the type and force the caller to handle it; they **break** encapsulation by imposing knowledge of the local detail along the whole path; they are useful in a **critical library**, harmful in applications.

The position is therefore not "unchecked everywhere", but "unchecked by default, checked when the caller really must decide". The real criterion, common with the section on exception classes, is **the caller's need**. The debate "should the language have…" is settled by usage, not by theory.

### Premature boundary vs missing boundary

Chapter 8 visibly leans toward encapsulation, but its argument is one of **cost of change**, not purity. This leaves a gray area the text does not explore. On one hand, the **missing boundary**: the third party is everywhere, and the cost appears at the first break (Java 5 and generics, p. 115). On the other, the **premature boundary**: one wraps an API used twice, writes an adapter for an interface that will never arrive, abstracts before knowing what need exists.

The chapter gives an implicit criterion: one wraps what is **already used in several places** (`Map` passed liberally), and invents an interface only when **the need is clear but the API unknown** (the `Transmitter`). In between — single use, stable API — the text says nothing. `Sensors` is moreover not an obligation: the chapter specifies that it does not ask to encapsulate every use of `Map` this way (p. 115).

### `null` vs Special Case

The two remedies for `null` are not equivalent, and chapter 7 presents them without ranking:

| Situation | Remedy | Why |
|---|---|---|
| **Abnormal** absence (call bug, invalid handle) | Throw an exception | The caller can fix nothing; it must bubble up |
| **Normal and expected** absence (no expenses, no employees) | *Special case* object / empty collection | The client has no branch to write; the case is in the type |
| Third-party API returning `null` | Wrapper converting to an exception or a special case | The third party cannot be changed; the boundary is changed |

The common point is a **localization rule**: the special case must not be handled by each caller, it must be handled once, in an object or in a wrapper. The difference is the **meaning of the case**: anomaly or domain branch. The test proposed above — "is it documented in the business rule?" — is enough to decide most cases.

## What the chapters do not say

- **No measurement.** The three chapters reason by cost of change, but give neither metric, nor threshold, nor study. The evidence is anecdote (Apache, log4j, Java 5) and cost reasoning. It is consistent with the genre, but a reader looking for a quantified decision rule will not find one.
- **No criterion for "enough abstraction".** Chapter 6 says "serious thought" is needed (p. 95) without saying how to recognize a good abstraction. The reader must supply their judgment; it is the most awkward limit for an agent.
- **No treatment of resources.** The title speaks of `try-catch-finally`, the example has no `finally` and closes the stream inside the `try` (p. 106). Nothing on try-with-resources, descriptor leaks, release in case of partial error, half-initialized constructors.
- **No concurrency.** No section on errors in a multithreaded context, shared and immutable *special cases*, visibility, asynchronous exceptions. Chapter 6 speaks of setter atomicity without discussing the concurrent meaning of the word.
- **No `Optional` or typed nullability.** Chapter 7 forbids passing `null` by convention, but discusses no type mechanism that would enforce it (the book predates their generalization). The rule therefore remains social.
- **No granularity for learning tests.** The text claims a positive return (p. 118) without saying how long these tests are kept, when they are deleted, nor how to distinguish them from regression tests. The maintenance cost is not discussed.
- **No version management or security.** Chapter 8 speaks of "new versions" and breaking compatibility, but not of update policy, licenses, supply chain, nor the risk of malicious third-party code. The scope is the cleanliness of the boundary, not dependency governance.
- **No architectural boundary.** `Map`, `ACMEPort` and `Transmitter` are code boundaries. Module, service and context boundaries are not addressed; the word "boundary" remains local.
- **No rule for fluent APIs.** The Law of Demeter, taken literally, condemns builders and chained DSLs. The chapter does not mention this case, although these are objects that return objects **on purpose**.
- **Little on validation.** Neither chapter 6 nor chapter 7 says where to place validation of a DTO or an Active Record (format in the structure? rule in the business object?). The separation is recommended, the distribution is not given.

## Agent reading

For an agent that writes or reviews code, these chapters translate into **verifiable gestures**, not principles.

### Before writing

1. **Name the nature of what is being created.** Object (invariants, behavior, hidden data) or structure (exposed data, behavior elsewhere)? If the answer is "a bit of both", it is the hybrid of p. 99: one must decide before writing.
2. **Identify the axis of change.** Will **types** be added (→ object, polymorphism) or **functions** (→ structure + procedures)? If one does not know, choose the option that keeps the door open locally, not globally.
3. **Write the `try-catch` before the body.** Fix what the caller must see, then fill the protected zone assuming nothing fails.
4. **Decide the `null` contract before the signature.** No `null` returned, no `null` passed; if the case is normal, plan the *special case* from design.
5. **Draw the boundary before calling the third party.** A class or interface of our own, even tiny, rather than a third-party type in the public signature.

### During review — signals and actions

| Signal in the code | Diagnosis | Action | Page |
|---|---|---|---|
| A getter and a setter per field, generated | Structure disguised as object; abstraction not thought through | Ask what operation the client really wants; name it in its place | 93-95 |
| Two setters for related fields (`setX`, `setY`) | No access policy; intermediate state possible | An atomic setter, or a business method carrying the invariant | 94 |
| Chain `a.getB().getC().getD()` | Train wreck; navigation in objects | Ask `a` to do the action, not to provide the path | 98-100 |
| Object with behavior **and** accessors exposing everything | Hybrid | Separate: structure + business object, or close access | 99 |
| Chained `instanceof` in a service class | Accepted procedural; acceptable if the axis is "new functions" | Check the axis; if types change often, move to polymorphism | 95-97 |
| A lingering generic `catch (Exception e)` | Scaffolding not tightened | Reduce to the real type; translate to the area's exception | 105-106 |
| Three `catch`es doing the same thing | Breakdown dictated by the vendor | Wrapper + single exception | 108-109 |
| Checked `throws` bubbling up the whole stack | Open/Closed violation, broken encapsulation | Switch to unchecked, or handle nearest | 106-107 |
| Exception used for a normal business branch | Exception as control flow | *Special case* | 109-110 |
| A series of `if (x != null)` | Contaminating `null` regime | Return an empty/special object, or throw | 110-111 |
| `assert p != null` in production | Documentation without effect | Forbid `null` by convention, or type absence | 112 |
| `Map`, `List` or third-party type in a public signature | Leaking boundary | Wrap, restrict, hide | 114-115 |
| No test on a library just adopted | Unverified understanding | Learning test before integration | 116-118 |
| Adapter written for an API that does not exist yet | Explicit bet, not an error | Document the desired interface; plan the test seam | 118-119 |

### What an agent must not conclude

- **"Everything must always be encapsulated."** False: chapter 6 explicitly recommends bare data structures when the axis is functional (p. 97), and chapter 8 refuses to impose a wrapper on every `Map` (p. 115).
- **"One dot per line."** That is not the Law of Demeter; it is a caricature. The rule concerns knowledge of the internal structure of **objects**, not the number of calls (p. 98).
- **"Checked exceptions are bad."** The text judges them useful in a critical library (p. 107). The rule is contextual.
- **"Returning `null` is acceptable if documented."** No: the proposed remedy is structural (*special case*, exception, empty collection), not documentary (p. 110-111).
- **"Every third-party dependency must be adapted."** Chapter 8 targets boundaries **widely used** or **exposed to change**; it does not ask for a layer for every call.

### Three questions to ask in a review

1. **Which axis of change does this code serve?** If the answer is fuzzy, so is the design.
2. **Where is the special case handled?** If it is in each caller, it is in the wrong place.
3. **How many places know the third party?** If the count exceeds "a few", the boundary is already leaky.
