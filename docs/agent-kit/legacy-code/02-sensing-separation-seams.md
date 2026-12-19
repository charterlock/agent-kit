# Chapters 3 and 4 — Sensing, separation and the seam model (p. 21-44)

Two chapters that provide the vocabulary for the rest of the book. The first distinguishes **why** we break a dependency; the second explains **where** we can break it without editing the place where the behavior lives. Without these two distinctions, an agent confuses "making the code testable" with "rewriting the code".

## 1. The two reasons to break a dependency

"Generally, when we want to get tests in place, there are two reasons to break dependencies: sensing and separation" (p. 21).

| Reason | Definition | Symptom |
|---|---|---|
| **Sensing** | We break to **observe** a value that the code computes but that we cannot reach. | The code does something, but no return value tells us what. |
| **Separation** | We break to **execute** a piece of code in isolation. | We cannot even instantiate the object or run the method in a harness. |

Neither is harder than the other: "There is no clear answer" (p. 22). In practice, both are often needed, and the book treats them together.

### The example that shows both at once

`NetworkBridge` takes an array of `EndPoint` and, at construction, opens sockets and talks to network hardware (p. 22). Two simultaneous problems:

- **separation**: creating a `NetworkBridge` triggers hardware calls, so you cannot isolate it;
- **sensing**: once created, nothing says what the bridge did to the endpoints.

You could set up a local hardware cluster, sniff the network, etc. "Those solutions could work, but they are an awful lot of work" (p. 22). And above all, the logic you want to change may not need any of those devices: it is just that you do not have access to it.

The lesson: **the cost of the dependency is not proportional to the importance of the code it hides**.

## 2. Fake objects: the dominant sensing technique

"A fake object is an object that impersonates some collaborator of your class when it is being tested" (p. 23).

The book gives the example of a `Sale` in a point-of-sale system: `scan(barcode)` must display the name and price on the register display (p. 23). If the call to the display API is buried in `Sale`, impossible to know what was displayed.

The transformation happens in three steps (p. 23-24):

1. **Extract** the display code into an `ArtR56Display` class — the system does exactly the same thing as before.
2. **Extract an interface** `Display` with `showLine(String)`.
3. **Inject** the display through the constructor: `Sale(Display display)`.

You can then pass a `FakeDisplay` that records the last line, and write:

```java
FakeDisplay display = new FakeDisplay();
Sale sale = new Sale(display);
sale.scan("1");
assertEquals("Milk $3.99", display.getLastLine());
```

`FakeDisplay` is deliberately minimal: a `lastLine` field, a `showLine` that assigns it, a `getLastLine` that returns it (p. 25). "This is pretty slim behavior, but it helps us a lot" (p. 25).

### Fake or mock?

The book mentions mocks (p. 28) but does not put them in the foreground. A mock **declares its expectations** then verifies them (`verify()`); a fake **records** and can be queried. The advice is pragmatic: "mock object frameworks are not available in all languages, and simple fake objects suffice in most situations" (p. 28).

For an agent, the difference is operational: a fake reads as ordinary test code, a mock requires knowing the framework and couples the test to the exact sequence of calls.

## 3. The seam: the central notion

"A seam is a place where you can alter behavior in your program without editing in that place" (p. 31).

The definition is counterintuitive, and that is its whole point. Take `CAsyncSslRec::Init()` again (p. 30-31): you want to execute the whole method **except** `PostReceiveError(SOCKETCALLBACK, SSL_FAILURE)`, which talks to another subsystem. The obvious solution — deleting the line — is forbidden: production code must stay the same.

A seam is therefore a place where **behavior can change without the text of that place changing**. In the example, you add a virtual method `PostReceiveError` to the class, and a test subclass overrides it (p. 31-33).

### The enabling point

"Every seam has an enabling point, a place where you can make the decision to use one behavior or another" (p. 36).

It is the most useful half of the notion. A seam without an enabling point is not exploitable. In the preprocessor example, the seam is `#include`; the enabling point is `#define TESTING` (p. 36). In the Java `FitFilter` example, the seam is `new Parse(...)`; the enabling point is the **classpath** (p. 38). In the object example, the seam is the call `cell.Recalculate()`; the enabling point is **the argument passed to the method** (p. 42).

An agent that says "I found the seam" without naming the enabling point has found nothing.

## 4. The three families of seams

Feathers presents them in the order in which program text becomes executable code (p. 33): before compilation, at link time, at runtime.

### 4.1 Preprocessing seams

**Mechanism**: the preprocessor replaces text before the compiler sees it (p. 33). In C and C++, you can therefore substitute a function call with a macro.

The canonical example is `db_update` (p. 34-36): a function that talks directly to the database. You introduce a `localdefs.h` file that, under `#ifdef TESTING`, redefines `db_update` as a macro that records its arguments in global variables:

```c
#ifdef TESTING
struct DFHLItem *last_item = NULL;
int last_account_no = -1;
#define db_update(account_no,item) \
  {last_item = (item); last_account_no = (account_no);}
#endif
```

| Property | Value |
|---|---|
| **Enabling point** | a preprocessor definition (`TESTING`) |
| **Advantage** | powerful, does not touch calling code |
| **Cost** | test code and production code diverge; macros hide bugs; hard to maintain |
| **When to use** | C/C++ only, when dependencies are pervasive and there is nothing better |

Feathers is explicit about the cost: conditional compilation directives "pretty much force you to maintain several different programs in the same source code" (p. 34).

### 4.2 Link seams

**Mechanism**: the linker (or class loader) resolves calls to other files. By substituting the library or classpath, you change the implementation without touching the source (p. 36-37).

Two variants:

- **Dynamic linkage** — in Java, you create classes of the same name in another directory and change the classpath (p. 37-38). Enabling point: the classpath.
- **Static linkage** — in C/C++, you create a stub library and modify the build script to link it in test (p. 38). Enabling point: the makefile or the IDE configuration.

The graphics library example is the most telling (p. 38-40): `drawText`, `drawLine` and the like are replaced by empty stubs, or by stubs that stack the calls in an `actions` queue for sensing.

| Property | Value |
|---|---|
| **Enabling point** | outside the program text: build, classpath, deployment script |
| **Advantage** | makes it possible to replace an entire library, including a third-party one |
| **Cost** | "somewhat hard to notice" (p. 40); you must maintain a test build; stubs must return plausible values |
| **Rule** | make the test/production difference **obvious** (p. 40) |

### 4.3 Object seams

**Mechanism**: in object code, a call `cell.Recalculate()` does not say **which** implementation runs. If you can change the object pointed to without changing the call, the call is a seam (p. 40-41).

This is the most useful family in OO, and the book says so plainly: "Object seams are pretty much the most useful seams available in object-oriented programming languages" (p. 40).

But **not every method call is a seam**. The counterexample is clear (p. 41):

```java
Cell cell = new FormulaCell(this, "A1", "=A2+A3");
cell.Recalculate();
```

The object is created in the same method: no enabling point, hence no seam. The same call becomes a seam as soon as `cell` arrives as a parameter (p. 42):

```java
public Spreadsheet buildMartSheet(Cell cell) {
  ...
  cell.Recalculate();
}
```

The enabling point is **the argument list**.

The case of the private static method is subtler (p. 42-43): a static `Recalculate(cell)` is not a seam; but if you remove `static` and make it `protected`, you can override it in a test subclass — the seam is created by the visibility change, the enabling point is the creation of an instance of the subclass.

## 5. Choosing your seam

The book ends with a hierarchy of preference (p. 44):

> "In general, object seams are the best choice in object-oriented languages. Preprocessing seams and link seams can be useful at times but they are not as explicit as object seams. In addition, tests that depend upon them can be hard to maintain. I like to reserve preprocessing seams and link seams for cases where dependencies are pervasive and there are no better alternatives."

| Situation | Preferred seam | Why |
|---|---|---|
| Class whose source we control | **object** | explicit, local, readable in the test |
| Call to a method of a class we can modify | **object** (`protected` method, test subclass) | no separate build |
| Parameter of a sealed third-party API | **object** via `Adapt Parameter` (p. 326) | you cannot extract an interface from a `final` class |
| Entire library, pervasive dependency | **link** | replacing the library costs less than wrapping every call |
| C/C++ without objects, macro already present | **preprocessing** | last resort, maintainable only if localized |

### The decision test

```
I want to change a behavior in test without editing that place.
├─ Can I pass another object?                 → object seam (the best)
├─ Can I change a visibility / subclass?      → object seam
├─ Can I change the classpath or the build?   → link seam (costly)
└─ Can I define a macro?                      → preprocessing seam (last resort)
```

If no answer is yes, it is not a seam: you must first **create** the enabling point, which is precisely the catalog's job (`06`).

## 6. What these chapters forbid

| Mistake | Why it is rejected | Page |
|---|---|---|
| "I delete the line to test, I put it back afterward" | Source must be identical in production and test; otherwise you are not testing the delivered code | 31 |
| "I found the seam" (without an enabling point) | A seam without an enabling point is not exploitable | 36 |
| "All method calls are seams" | An object created locally offers no enabling point | 41 |
| "I use the preprocessor because it's faster" | High maintenance cost, hidden bugs; reserved for desperate cases | 34, 44 |
| "The link seam is invisible, so it's convenient" | Precisely: "somewhat hard to notice"; you must make the difference obvious | 40 |

## 7. Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| You cannot say whether the test observes or executes | You have not named sensing vs separation, so you do not know what to break | 21 |
| A fake knows the exact sequence of calls | It is a mock; more fragile than a fake that records | 28 |
| A test depends on a `#define` or a classpath | Unexplicit seam, to be reserved for pervasive dependencies | 44 |
| A seam is created by an object built inside the tested method | It is not a seam: no enabling point | 41 |
| Test code duplicates a production definition | It is a `Definition Completion` or a link stub: explicit maintenance debt | 38, 130 |
