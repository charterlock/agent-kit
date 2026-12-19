# Chapters 9 and 10 — Getting into the test harness (p. 105-150)

The operational heart of the book. As long as a class cannot be instantiated and a method cannot be executed in a test, there is no net — and without a net, no safe change. These two chapters are a **catalog of cases**: each concrete situation, the technique that gets out of it, and the price to pay.

The entry rule is given in chapter 9 (p. 105): **try first**. You write the construction test, let the compiler say what is missing, and discover the real obstacle instead of assuming it.

```java
public void testCreate() {
    CreditValidator validator = new CreditValidator();
}
```

> "The best way to see if you will have trouble instantiating a class in a test harness is to just try to do it." (p. 107)

## 1. The four problems of chapter 9

Feathers lists them from the first page (p. 105):

1. **The class's objects cannot be created easily.**
2. **The test harness does not compile easily with the class in it.**
3. **The constructor we must use has bad side effects.**
4. **Significant work happens in the constructor, and we need to observe it.**

The seven cases that follow are instances of those four problems. An agent that knows which of the four it is facing chooses its technique faster.

## 2. Case 1 — The irritating parameter (p. 106-112)

### The problem

`CreditValidator` takes three parameters (p. 106):

```java
public CreditValidator(RGHConnection connection,
                       CreditMaster master,
                       String validatorID)
```

- `CreditMaster` loads a read-only file: **not a problem** (p. 108).
- `RGHConnection` opens a network connection to a server: **the irritating parameter**. It is slow, the server is not always available, and the test depends on a third party.

### The way out: `Extract Interface` then a fake

You extract `IRGHConnection` from `RGHConnection`, then write a minimal fake (p. 109):

```java
public class FakeConnection implements IRGHConnection {
    public RFDIReport report;
    public void connect() {}
    public void disconnect() {}
    public RFDIReport RFDIReportFor(int id) { return report; }
    public ACTIOReport ACTIOReportFor(int customerID) { return null; }
}
```

The fake **seems** to violate every rule of production code — public field, empty methods, `null` return. And that is acceptable, because **it is not production code** (p. 110): the rules are different for a class that makes testing possible. The book's rule: test code does not have to meet production standards, but it must remain **clean and readable** (p. 110). The three duplicated lines in the tests go into `setUp()`.

### The two variants

| Technique | When | Limit | Page |
|---|---|---|---|
| **`Pass Null`** | the parameter is not used by the code under test | Java/C# only: the runtime must throw an exception. In C/C++, silent memory corruption | 111 |
| **`Subclass and Override Method`** | the dependency is created by a method call in the constructor (`connect()`), not by the constructor itself | you must be sure not to alter the tested behavior | 112 |

`Pass Null` is **not** a production technique: "Don't pass null in production code unless you have no other choice" (p. 111). In production, the book refers to the **Null Object Pattern** (p. 112), with the accompanying warning: a `NullEmployee` skews a count (`employeesPaid++` counts ghost employees).

## 3. Case 2 — The hidden dependency (p. 113-116)

### The problem

`mailing_list_dispatcher` creates its `mail_service` **in the constructor initializer** (p. 113):

```cpp
mailing_list_dispatcher::mailing_list_dispatcher()
  : service(new mail_service), status(MAIL_OKAY)
{
    const int client_type = 12;
    service->connect();
    if (service->get_status() == MS_AVAILABLE) {
        service->register(this, client_type, MARK_MESSAGES_OFF);
        service->set_param(client_type, ML_NOBOUNCE | ML_REPEATOFF);
    }
    ...
}
```

You can create the object, but the test sends real mail. The dependency is not in the signature: it is **hidden in the body**.

### The way out: `Parameterize Constructor` (p. 114)

You extract the body into a constructor that accepts the service, and the old constructor delegates:

```cpp
mailing_list_dispatcher::mailing_list_dispatcher()
  : mailing_list_dispatcher(new mail_service) {}

mailing_list_dispatcher::mailing_list_dispatcher(mail_service *service)
  : status(MAIL_OKAY)
{ ... }
```

The point Feathers emphasizes: **existing clients do not have to change** (p. 114). That is what makes the technique usable without tests. Only then does `Extract Interface` on `mail_service` allow a fake.

## 4. Case 3 — The "construction blob" (p. 116-118)

### The problem

`WatercolorPane` constructs `Panel`, `FocusWidget` and the like in its constructor, with cascading calls (p. 117). The constructor does significant work that we want to observe, and the created objects are hard to make.

### The way out: `Supersede Instance Variable` (p. 117)

You add a setter that replaces the instance **after** construction:

```cpp
void supersedeCursor(FocusWidget *newCursor) {
    delete cursor;
    cursor = newCursor;
}
```

| Language | Trap |
|---|---|
| **C++** | you must `delete` the old object: the destructor may destroy things passed to the constructor. "we can introduce some subtle bugs" (p. 117) |
| **Java/C#** | the GC handles it, but **never use the method in production**: replaced objects may hold resources (p. 117) |

Feathers is explicit about his own use: "I don't like to use Supersede Instance Variable unless I can't avoid it" (p. 118). He uses it in C++ because `Extract and Override Factory Method` **does not work in a C++ constructor** (a base constructor cannot call a virtual function of the derived class).

## 5. Case 4 — The irritating global dependency (p. 118-127)

### The problem

The `Facility` constructor calls a singleton (p. 119):

```java
Permit associatedPermit =
    PermitRepository.getInstance().findAssociatedPermit(notice);
```

The test compiles, but you must initialize the repository with the right permits. And it is not isolated: "There are 10 other classes that have roughly the same line of code" (p. 119), in constructors, methods and static methods.

### Why globals get in the way

Two reasons, stated p. 120:

- **Opacity**: reading a call, you cannot know which external states it touches.
- **Setup**: you must find which globals the class uses and give them the right state **before each test**.

A singleton is a disguised global (p. 120). And a test must be "a mini-application" isolated from the others (p. 120): the "single instance" property is exactly what prevents isolation.

### The way out: `Introduce Static Setter` (p. 121-122)

You add a static setter that replaces the instance:

```java
public static void setTestingInstance(PermitRepository newInstance) {
    instance = newInstance;
}
```

But the constructor is private. The book proposes two exits:

| Option | Mechanism | When |
|---|---|---|
| **`setTestingInstance`** | you inject an instance built in the test | when public methods are not enough to set up the state |
| **`resetForTesting()`** | you set `instance = null` in `setUp`/`tearDown` | when public methods allow configuring everything (p. 122) |

### Should you keep the singleton?

Feathers distinguishes **why you want a single instance** from **why you use a singleton** (p. 122-123):

1. The real world contains only one (a permit database, a hardware card).
2. Two instances would be a serious accident (two control-bar controllers).
3. Two instances would consume too many resources (disk, memory, licenses).

If the reason is "it's convenient to have a global", there is **no reason to keep the singleton property** (p. 123). You can open the constructor to `protected`, subclass for tests (`TestingPermitRepository`, p. 124), or extract an interface and `Lean on the Compiler` to change references (p. 125).

### The cost of the alternatives

The book puts numbers on the two underlying refactorings (p. 126):

| Technique | Cost |
|---|---|
| **`Parameterize Method`** | many extra methods that distract the reader |
| **`Parameterize Constructor`** | an extra field in every object, hence memory, and the creator's constructor must have access to the instance |

And the observation that serves as a diagnosis: "variables that are global are globally accessible, but they really aren't globally used" (p. 126). A global is almost always used in **few places**. If it really is used everywhere, it is not a global problem: it is a problem of missing layers (p. 127).

## 6. Case 5 — Horrible include dependencies (p. 127-130)

### The problem

In C++, a class declaration **textually includes** the declarations it needs (p. 127). `Scheduler` has more than 200 methods and includes `Meeting.h`, `MailDaemon.h`, `SchedulerDisplay.h`, `DayTime.h`… To compile a `Scheduler` in a test, you must satisfy the whole transitive chain.

### The way out: redefine the missing definition

You provide a replacement definition for the irritating method, in the test file (p. 129):

```cpp
#include "TestHarness.h"
#include "Scheduler.h"

void SchedulerDisplay::displayEntry(const string& entryDescription) {}

TEST(create, Scheduler) {
    Scheduler scheduler("fred");
}
```

This is a form of **`Definition Completion`** (p. 337). Three consequences, all costly:

- you need a **separate test program** (only one definition per method in a program);
- you do **not** break the dependency at the language level: the code does not become cleaner;
- the duplicated definitions must be **maintained** for as long as the tests exist (p. 130).

Feathers reserves it for huge classes with severe dependencies (p. 130): "It is not a technique to use often or lightly."

## 7. Case 6 — The onion parameter (p. 130-133)

### The problem

`SchedulingTaskPane` needs a `SchedulingTask`, which needs a `Scheduler` and a `MeetingResolver`, which need other objects… "Objects inside of other objects — it seems like a big onion" (p. 131).

The book offers the only logical comfort: there is necessarily **a class that requires no object** as an argument, otherwise the system would never have compiled (p. 131).

### The way out: cut at the most immediate level

Three options, in order (p. 131):

1. **`Pass Null`** if the parameters are not used by the test.
2. **`Extract Interface`** or **`Extract Implementer`** on the **most immediate** dependency — here `SchedulingTask`, not `Scheduler`.
3. In Java, the interface can include methods inherited from `SerialTask`. In C++, you must provide a body that delegates (`virtual void run() { SerialTask::run(); }`, p. 132).

The transferable lesson: **you do not break the whole onion, you cut the first layer**.

## 8. Case 7 — The aliased parameter (p. 133-136)

### The problem

`IndustrialFacility` accepts an `OriginationPermit` and passes it to `PermitRepository`, which returns a `Permit`. Yet `OriginationPermit` inherits from `FacilityPermit` which inherits from `Permit` (p. 134). You cannot extract an interface from `OriginationPermit` and assign it to the `Permit` field: in Java, an interface cannot inherit from a class.

The "clean" solution — extracting an interface for **each** class in the hierarchy — is judged harshly: "Yuck. That is a ridiculous amount of work" (p. 134). An almost one-to-one ratio between classes and interfaces clutters the design.

### The way out: `Subclass and Override Method` (p. 135)

You look at **why** the dependency is bad. Here, `OriginationPermit.validate()` talks to the database. You subclass only that point:

```java
class AlwaysValidPermit extends FakeOriginationPermit {
    public void validate() { becomeValid(); }
}
```

The local anonymous class is acceptable **in tests** (p. 136), not in production. And the limit is named: if the dependencies are not isolated in a single method, you must first extract methods — which refers to chapter 22 (not distilled).

## 9. The three problems of chapter 10

Chapter 10 starts from an observation: instantiating the class is only half the work (p. 137). Four possible obstacles (p. 137):

- the method is **not accessible** (private);
- its **parameters** are hard to build;
- it has **bad side effects**;
- you must **observe** through an object it uses.

Three cases are handled.

## 10. Case 8 — The hidden method (p. 138-141)

### The first question

"The first question to ask is whether we can test through a public method" (p. 138). Testing through the public API has two virtues: less work, and it guarantees that you test the method **as it is used**. It also avoids making the method more general than it should be.

### The direct answer

If you really want to test the private method: **make it public** (p. 138). And if that bothers you, it is usually the symptom of a class doing too much:

> "Good design is testable, and design that isn't testable is bad." (p. 139)

Two reasons to balk, and their answers (p. 138):

| Reason | Answer |
|---|---|
| "it's a utility detail, not a client matter" | one extra public method is forgivable; consider moving it |
| "a client could disturb the other methods" | move the private methods into a new class, public on that one |

### The graduated way out: `protected` + subclass

On `CCAImage::setSnapRegion`, making it public is dangerous: an external call would disturb the camera tracking (p. 139). The solution is **`protected` + test subclass** (p. 140):

```cpp
class TestingCCAImage : public CCAImage {
public:
    void setSnapRegion(int x, int y, int dx, int dy) {
        CCAImage::setSnapRegion(x, y, dx, dy);
    }
};
```

Feathers accepts the encapsulation violation: "For me, getting the tests in place is a fair trade" (p. 140). It is a temporary step, not a final state.

## 11. Case 9 — The "nice" language feature (p. 141-144)

### The problem

`HttpPostedFile` and `HttpFileCollection` are **`sealed`** (C#) or **`final`** (Java), with no public constructor: impossible to derive from them, impossible to extract an interface from them. And it is not a whim: `sealed` and `final` protect sensitive classes (string security, posted files) (p. 141-142).

### The way out: `Adapt Parameter` + `Skin and Wrap the API`

You cannot extract an interface from a sealed class, and in Java you cannot extract an interface from a standard interface (p. 142). So you **wrap** the parameter behind a narrow interface:

```java
public interface IHttpPostedFile {
    int ContentLength { get; }
    string FileName { get; }
    Stream InputStream { get; }
}
```

Then a production wrapper (`HttpPostedFileWrapper`) and a test fake (`FakeHttpPostedFile`) (p. 143). The production method now takes the interface. The price: you must **iterate the original collection and wrap each element** before the call (p. 143-144). "That's the price of security."

The underlying rule is not against `sealed`: it is against **direct dependency on a library you do not control** (p. 144). A wrapper gives you room to maneuver.

## 12. Case 10 — The undetectable side effect (p. 144-150)

### The problem

`AccountDetailFrame.actionPerformed` creates a window, displays it, waits for an interaction, gets a symbol, then writes into a text field (p. 144-145). "There is no decent place to sense what this code does" (p. 145). The test would open a window and wait for a human.

### The way out in three steps

**1. Separate the GUI hook from the work** — extract the body into `performCommand(String source)`, which cuts the dependency on `ActionEvent` (p. 145).

**2. Extract the accesses to the other window** — make `detailDisplay` a field, then extract methods named **by what they compute for that class**, not by the component they manipulate (p. 147):

```java
void setDescription(String description) { ... }
String getAccountSymbol() { ... }
void setDisplayText(String description) { ... }
```

**3. `Subclass and Override Method`** — the test subclass replaces the extracted methods and records what would have been displayed (p. 148-149):

```java
public void testPerformCommand() {
    TestingAccountDetailFrame frame = new TestingAccountDetailFrame();
    frame.accountSymbol = "SYM";
    frame.performCommand("project activity");
    assertEquals("SYM: basic account", frame.displayText);
}
```

### What the technique produces, and what it does not

The result is **ugly**: `setDescription` creates and displays a window (p. 149). Feathers accepts it: "doing these coarse extractions is a decent first step". You get a test that executes the business logic; you do not get a good design.

The next step is named: `SymbolSource` represents the decision to create a window to obtain a symbol, and could become an interface (p. 150). But **you do not go there until the tests are in place**.

The naming principle is important for an agent: **name after the responsibility, not after the widget**. `getAccountSymbol()` can hide a `DetailFrame` today and something else tomorrow; `getDetailFrameSymbol()` freezes the implementation in the name.

### The principle that justifies extraction

The **Command/Query Separation** box (p. 147): a method is a command **or** a query, not both. A command modifies state without returning a value; a query returns a value without modifying state. The primary reason is **communication**: if a method is a query, you should not have to read its body to know whether you can call it several times in a row.

That is what makes `setDescription` / `getAccountSymbol` testable separately.

## 13. Decision table

| Observed symptom | Technique | Page | Main cost |
|---|---|---|---|
| A parameter opens a connection, talks to a server | `Extract Interface` + fake | 108 | one more interface |
| A parameter is not used by the code under test | `Pass Null` (test only) | 111 | none, but forbidden in production |
| The constructor creates its dependency | `Parameterize Constructor` | 114 | one parameter, but existing clients are preserved |
| The constructor does work we must observe | `Supersede Instance Variable` | 117 | resource management; to avoid |
| A singleton blocks isolation | `Introduce Static Setter` / `resetForTesting` | 121-122 | relaxes the singleton property |
| A C++ include pulls the whole chain | `Definition Completion` + separate build | 129 | duplicated definitions to maintain |
| The parameters form an onion | cut the most immediate dependency | 131 | judgment on which layer to cut |
| The extracted interface cannot be assigned to the field | targeted `Subclass and Override Method` | 135 | the dependency must be isolated |
| The method is private | public, or `protected` + subclass | 138-140 | temporary encapsulation violation |
| The class is `sealed` / `final` | `Adapt Parameter` + `Skin and Wrap the API` | 143 | wrapper to write, collection to re-wrap |
| The effect is undetectable (GUI, I/O) | `Extract Method` then `Subclass and Override Method` | 145-148 | coarse extractions, provisional names |

## 14. What these chapters forbid

| Mistake | Why it is rejected | Page |
|---|---|---|
| "I pass `null` in production, it works" | `Pass Null` is a test technique; in production, Null Object | 111 |
| "In C/C++, `null` will throw an exception" | No: silent memory corruption, tests wrong without saying so | 111 |
| "I use `Supersede Instance Variable` everywhere" | Resource risk; the author himself avoids it | 118 |
| "I keep the singleton because that's the design" | Often a disguised global; the property brings nothing | 123 |
| "I break the onion layer by layer" | You cut the most immediate dependency, not the whole tree | 131 |
| "I extract an interface for every class in the hierarchy" | "Yuck": one-to-one ratio, cluttered design | 134 |
| "I name the method after the widget" | The name must say the responsibility, not the implementation | 147 |
| "The extracted code is ugly, so I throw it away" | The first step can be ugly; tests come first | 149-150 |
| "I depend directly on a sealed third-party API" | You isolate behind a wrapper before depending on it | 144 |

## 15. Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| You analyze at length before writing the construction test | Just try: the compiler says what is missing | 107 |
| The test opens a network connection or waits for a server | Irritating parameter: extract an interface, make a fake | 108 |
| A test passes `null` and the code raises nothing | In an unsafe language, the test may be wrong | 111 |
| The constructor contains `new` on a collaborator | Hidden dependency: `Parameterize Constructor` | 114 |
| A test must initialize a singleton before each case | The singleton prevents isolation; setter or reset | 120-122 |
| The test build includes dozens of headers | Include dependencies; separate build, last resort | 129 |
| A private method is tested through a `public` subclass | Acceptable, but it is the sign of a class that is too big | 140 |
| You cannot derive from a library class | `sealed`/`final`: wrap before depending | 142 |
| A test cannot observe anything after the call | Undetectable effect: extract methods, then override | 145 |
| An extracted method is named after a GUI component | Name by responsibility, otherwise the name lies | 147 |
