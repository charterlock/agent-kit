# Chapter 25 — The catalog of dependency-breaking techniques (p. 325-414)

The densest chapter of the book: **24 refactorings** to make code testable. It is a catalog, not a course. Each technique has a mechanism, an *enabling point* and a cost. An agent must enter it through the problem, not the name.

## 1. The opening warning

Three sentences from chapter 25 frame everything else.

> "These techniques do not immediately make your design better. In fact, if you have good design sense, some of these techniques will make you flinch." (p. 325)

> "Technically, these techniques are refactorings — each of them preserves behavior. But unlike most refactorings written up in the industry so far, these refactorings are intended to be done without tests, to get tests in place." (p. 325)

> "This doesn't mean that they are completely safe." (p. 325)

The method is therefore: **make the smallest possible step**, with `Preserve Signatures` (p. 312) and `Lean on the Compiler` (p. 315), then clean up under the tests. The catalog produces **testable** code, not **beautiful** code. Beauty comes later, with tests (p. 325).

Two specific warnings to keep in mind before reading the catalog:

| Warning | Where |
|---|---|
| `Adapt Parameter` **does not preserve signatures**: "Use extra care" | p. 328 |
| `Supersede Instance Variable` can break resource management | p. 117, 404 |
| `Lean on the Compiler` misses uses masked by inheritance | p. 316 |
| `Extract and Override Factory Method` does not work in a C++ constructor | p. 350 |
| `Definition Completion` and `Link Substitution` require a **separate build** | p. 338, 377 |

## 2. Choosing by problem

```
What is preventing me from writing the test?
├─ A parameter I cannot construct
│  ├─ I control its class               → Extract Interface (362)
│  ├─ I don't control it / sealed       → Adapt Parameter (326)
│  └─ only a few values are useful      → Primitivize Parameter (385)
├─ The constructor creates the irritating object
│  ├─ I can add a parameter             → Parameterize Constructor (379)
│  ├─ creation is in a method           → Parameterize Method (383)
│  ├─ it's in the constructor, Java     → Extract and Override Factory Method (350)
│  ├─ it's in the constructor, C++      → Extract and Override Getter (352)
│  └─ the constructor does too much     → Supersede Instance Variable (404)
├─ A specific call has a side effect
│  ├─ it's a method call                → Extract and Override Call (348)
│  ├─ it's a static/global call         → Extract and Override Call (348)
│  └─ many calls to the same global     → Replace Global Reference with Getter (399)
├─ The method is private or depends on the instance
│  ├─ it doesn't use the instance       → Expose Static Method (345)
│  ├─ it's long and uses the instance   → Break Out Method Object (330)
│  ├─ the cluster is independent of the dependencies → Pull Up Feature (388)
│  └─ the dependencies are scattered    → Push Down Dependency (392)
├─ A global / singleton blocks isolation
│  ├─ a single singleton                → Introduce Static Setter (372)
│  ├─ grouped arrays/globals            → Encapsulate Global References (339)
│  └─ utility static methods            → Introduce Instance Delegator (369)
├─ The library class is sealed           → Adapt Parameter (326)
└─ No object seam available (C, C++)
   ├─ I can redefine the definition     → Definition Completion (337)
   ├─ I can replace the library         → Link Substitution (377)
   ├─ I have function pointers          → Replace Function with Function Pointer (396)
   ├─ the language has generics         → Template Redefinition (408)
   └─ the language is interpreted       → Text Redefinition (412)
```

## 3. Group A — Parameters

### `Adapt Parameter` (p. 326)

**Problem**: the parameter is of a low-level type or a third-party API, and `Extract Interface` is impossible (you cannot extract an interface from a standard interface like `HttpServletRequest`) or counterproductive.

**Mechanism**: create a narrow interface that expresses **the code's need**, not the API. `populate(HttpServletRequest)` becomes `populate(ParameterSource)` with `getParameterForName` returning **one** `String` instead of an array (p. 327). A production adapter wraps the API (`ServletParameterSource`), a test fake implements it.

| Element | Value |
|---|---|
| **Enabling point** | the parameter's type (you pass the interface) |
| **Advantage** | cuts the dependency on the API **and** improves communication: "interfaces that communicate responsibilities rather than implementation details" (p. 327) |
| **Risk** | **does not preserve signatures**; if the simplified interface drifts too far from the original, subtle bugs (p. 328) |
| **When** | sealed parameter, API with 23 methods, dependency on a technology |

### `Primitivize Parameter` (p. 385)

**Problem**: domain classes have monstrous transitive dependencies; instantiating a `Sequence` would "suck the world into our test harness".

**Mechanism**: extract a free function that works on a **primitive representation** — here a `vector<unsigned int>` of durations — and make the original method delegate:

```cpp
bool Sequence::hasGapFor(Sequence& pattern) const {
    vector<unsigned int> base = getDurationsCopy();
    vector<unsigned int> pat = pattern.getDurationsCopy();
    return SequenceHasGapFor(base, pat);
}
```

| Element | Value |
|---|---|
| **Enabling point** | a free function on primitives |
| **Advantage** | you test the algorithm without the domain |
| **Cost** | you must write the domain → primitives conversion, and maintain it |
| **When** | the computation depends only on a few simple values |

## 4. Group B — Object creation

### `Parameterize Constructor` (p. 379)

**Problem**: the constructor does `new MailReceiver()`.

**Mechanism**: add a constructor that accepts the object, and keep the old one delegating:

```java
public MailChecker(int checkPeriodSeconds) {
    this(new MailReceiver(), checkPeriodSeconds);
}
public MailChecker(MailReceiver receiver, int checkPeriodSeconds) { ... }
```

| Element | Value |
|---|---|
| **Enabling point** | the constructor's argument list |
| **Advantage** | **existing clients do not change** (p. 379); that is what makes the technique safe without tests |
| **Cost** | clients may become dependent on a type that was not in the interface (p. 384) |
| **When** | the dependency is created in the constructor and you control the class |

### `Parameterize Method` (p. 383)

**Problem**: creation is in an ordinary method, not in a constructor.

**Mechanism**: same principle, with a forwarding method that keeps the old signature:

```cpp
void TestCase::run() { run(new TestResult); }
void TestCase::run(TestResult *result) { ... }
```

| Element | Value |
|---|---|
| **Enabling point** | the method's argument list |
| **Cost** | extra methods that distract (p. 126); new types exposed to the interface |
| **Alternative** | `Extract and Override Factory Method` if the new type must not leak |

### `Extract and Override Factory Method` (p. 350)

**Problem**: creation is in the constructor, and you do not want to change the public signature.

**Mechanism**: extract the creation into a `protected` method (`makeTransactionManager()`), then subclass to override it (p. 351).

| Element | Value |
|---|---|
| **Enabling point** | the test subclass |
| **Advantage** | does not change the public interface |
| **Limit** | **impossible in C++**: a base constructor cannot call a virtual function of the derived class (p. 350) |
| **C++ alternative** | `Extract and Override Getter` or `Supersede Instance Variable` |

### `Extract and Override Getter` (p. 352)

**Problem**: same thing, in C++, or the object is created only on demand.

**Mechanism**: introduce a **lazy getter** that creates the object on first call, replace all uses of the field with the getter, then subclass to return a fake (p. 353):

```cpp
TransactionManager *getTransactionManager() const {
    if (tm == 0) { tm = new TransactionManager(reader, persister); }
    return tm;
}
```

| Element | Value |
|---|---|
| **Enabling point** | the subclass that overrides the getter |
| **Risk** | a use of the field **before** initialization; hence the rule: all code must go through the getter (p. 354) |
| **When** | C++, creation in the constructor, no work after creation |

### `Supersede Instance Variable` (p. 404)

**Problem**: the constructor builds several objects and does work that we want to observe.

**Mechanism**: add a setter that replaces the instance after construction (p. 117).

| Element | Value |
|---|---|
| **Enabling point** | the call to the setter after construction |
| **Risk** | **high**: in C++ you must `delete` the old one, and the destructor may destroy objects passed to the constructor; in Java/C#, the replaced objects may hold resources (p. 117) |
| **Rule** | **never** use the setter in production |
| **When** | last resort, especially in C++ when the other techniques do not apply |

## 5. Group C — Methods and classes

### `Extract Interface` (p. 362)

**Problem**: a dependency on a concrete class you control.

**Mechanism**: create an interface with the methods used in that context, have the class implement it, pass the interface. Three ways: automatic tool, incremental extraction, copy-pasting declarations (p. 362).

| Element | Value |
|---|---|
| **Enabling point** | the declared type (interface instead of class) |
| **Advantage** | **one of the safest**: "If you get a step wrong, the compiler tells you immediately" (p. 362) |
| **Cost** | one more interface; the one-to-one ratio clutters the design (p. 134) |
| **When** | by default, when the class is under control |

### `Extract Implementer` (p. 356)

**Problem**: you want an interface, but **the perfect name is already the class's name**.

**Mechanism**: copy the class as `ProductionModelNode`, empty the original class of its data and concrete methods, make its methods **pure virtual** (p. 356-357). The original class becomes the interface; the implementer carries the production name.

| Element | Value |
|---|---|
| **Enabling point** | the declared type |
| **Advantage** | keeps the right name for the interface, without an artificial `I` prefix (p. 356) |
| **Cost** | two declarations to maintain; in C++, a pure virtual destructor to define |
| **When** | no refactoring tool, and the class name is the right interface name |

### `Subclass and Override Method` (p. 401)

**Problem**: a specific call has a side effect, or the method is private.

**Mechanism**: make the method `protected` (or public), then override it in a test subclass (p. 401).

> "Subclass and Override Method is a core technique for breaking dependencies in object-oriented programs. In fact, many of the other dependency-breaking techniques in this chapter are variations on it." (p. 401)

| Element | Value |
|---|---|
| **Enabling point** | the subclass instantiated in the test |
| **Advantage** | minimal modification: change a visibility (p. 402) |
| **Limit** | depends on the class's **slicing**: if the side effect is mixed with the logic, you must extract first (p. 136) |
| **When** | the dependency is isolated in an identifiable method |

### `Extract and Override Call` (p. 348)

**Problem**: **a single** method or static function call gets in the way.

**Mechanism**: extract the call into a local `protected` method, then override it (p. 348):

```java
protected List formStyles(StyleTemplate template, int id) {
    return StyleMaster.formStyles(template, id);
}
```

| Element | Value |
|---|---|
| **Enabling point** | the subclass that overrides the extracted method |
| **Advantage** | "very useful"; ideal for an isolated static call (p. 349) |
| **When not to** | if there are **many** calls to the same global → `Replace Global Reference with Getter` (p. 349) |

### `Expose Static Method` (p. 345)

**Problem**: the class is impossible to instantiate, but the method **uses neither instance data nor instance methods**.

**Mechanism**: make the method `public static` (p. 345).

| Element | Value |
|---|---|
| **Enabling point** | the static call from the test |
| **Advantage** | no object to construct |
| **Legitimacy argument** | "the static area of a class isn't really part of the class" (p. 346); a static method proves that it does not touch private data |
| **When** | short, stateless method |

### `Break Out Method Object` (p. 330)

**Problem**: long method that **uses** the instance, in a class impossible to instantiate.

**Mechanism**: move the method into a new "method object" class. The constructor takes a reference to the original **and** the method's arguments, in `Preserve Signatures` (p. 331). Local variables become fields. Then you compile and fix errors one by one.

Seven steps (p. 335-336): create the class, the constructor, the fields, an empty execution method, copy the body, `Lean on the Compiler`, then replace the body of the original method with the creation of the object.

| Element | Value |
|---|---|
| **Enabling point** | the new class, instantiable |
| **Cost** | private details become public; "odd" structure at first (p. 334) |
| **When** | long method, dependent on the instance, non-instantiable class |

### `Pull Up Feature` (p. 388)

**Problem**: a **cluster** of methods is independent of the class's bad dependencies.

**Mechanism**: pull the cluster up into an abstract superclass; the irritating dependencies stay in the subclass (p. 389).

| Element | Value |
|---|---|
| **Enabling point** | the test subclass of the superclass |
| **Advantage** | no need to break each dependency |
| **Cost** | one more abstract class; protected fields are pulled up |
| **When** | the methods to test use **no** irritating dependency |

### `Push Down Dependency` (p. 392)

**Problem**: the irritating dependencies are **scattered** throughout the class, not isolated in a call.

**Mechanism**: make the class **abstract**, push the dependencies into a production subclass, and subclass the abstract class for tests (p. 392).

```cpp
class OffMarketTradeValidator : public TradeValidator {
protected:
    virtual void showMessage() = 0;   // pushed down
    ...
};
class WindowsOffMarketTradeValidator : public OffMarketTradeValidator { ... };
```

| Element | Value |
|---|---|
| **Enabling point** | the test subclass of the abstract class |
| **Advantage** | separates UI/hardware from the domain |
| **Cost** | an abstract class and a production class; the class name changes role |
| **When** | pervasive dependencies, `Subclass and Override Method` insufficient |

## 6. Group D — Statics, globals, singletons

### `Encapsulate Global References` (p. 339)

**Problem**: globals (here two frame arrays) are used by several classes and cannot become fields of a single one.

**Mechanism**: create a "smart" class that contains the globals, then move the methods that manipulate them into it (p. 339-340).

> "If several globals are always used or are modified near each other, they belong in the same class." (p. 339)

| Element | Value |
|---|---|
| **Enabling point** | the instance of the new class |
| **Advantage** | names a concept and prepares for moving methods |
| **Cost** | larger refactoring than the others; you must find the right name |
| **When** | several globals go together |

### `Replace Global Reference with Getter` (p. 399)

**Problem**: **many** calls to the same global or the same static method.

**Mechanism**: introduce a `protected` getter that returns the global, replace **all** accesses with the getter, then subclass to return a fake (p. 399-400):

```java
protected Inventory getInventory() { return Inventory.getInventory(); }
```

| Element | Value |
|---|---|
| **Enabling point** | the subclass that overrides the getter |
| **Advantage** | a single point to override for many calls |
| **Cost** | you must replace **every** access; an omission = residual dependency |
| **When** | several calls to the same global (otherwise `Extract and Override Call`) |

### `Introduce Static Setter` (p. 372)

**Problem**: a singleton prevents test isolation.

**Mechanism**: add a static setter that replaces the instance (`setTestingInstance`), or a `resetForTesting()` (p. 121-122). If needed, make the constructor `protected` and subclass (p. 124), or extract an interface from the singleton (p. 125).

| Element | Value |
|---|---|
| **Enabling point** | the call to the setter in `setUp` |
| **Advantage** | unblocks extended global dependencies |
| **Limit** | "it doesn't do much to get past the global dependencies" (p. 126): you make it testable, you do not fix the design |
| **When** | singleton, several dependent classes |

### `Introduce Instance Delegator` (p. 369)

**Problem**: a **utility** class contains only static methods ("static cling"), and you cannot substitute a behavior.

**Mechanism**: add an instance method that delegates to the static method, then replace static calls with calls on a passed instance (p. 369-370):

```java
public void updateBalance(int userID, Money amount) {
    updateAccountBalance(userID, amount);
}
```

| Element | Value |
|---|---|
| **Enabling point** | the instance of the utility class |
| **Advantage** | opens an object seam where there was none |
| **Cost** | you must be able to create and pass the instance (p. 370) |
| **When** | class of static methods, behavior to substitute |

## 7. Group E — Languages and build

### `Definition Completion` (p. 337)

**Problem**: in C/C++, declaration is separate from definition; a method declared in the header pulls its dependencies.

**Mechanism**: include the header in the test file and provide **a replacement definition** for the irritating methods (p. 337):

```cpp
void CLateBindingDispatchDriver::BindName(int id, OLECHAR FAR *name) {}
```

| Element | Value |
|---|---|
| **Enabling point** | the test file that completes the definition |
| **Cost** | **mandatory separate build** (link conflict), two sets of definitions to maintain, debugger to configure (p. 338) |
| **When** | C/C++, huge class, severe dependencies; "I don't recommend using Definition Completion" in general (p. 338) |

### `Link Substitution` (p. 377)

**Problem**: in procedural code (C), you cannot substitute one function for another.

**Mechanism**: create a library of doubles with the same signatures, and link it in test (p. 377). The doubles can record their arguments for sensing.

| Element | Value |
|---|---|
| **Enabling point** | the build script / link step |
| **Advantage** | replaces an entire library, including a third-party one |
| **Cost** | barely visible seam; test build to maintain; stubs must be plausible (p. 40) |
| **When** | C, pervasive library dependency |

### `Replace Function with Function Pointer` (p. 396)

**Problem**: in C, you want to substitute a function without changing the build.

**Mechanism**: replace the direct call with a call through a function pointer, and initialize the pointer differently in test (p. 396).

| Element | Value |
|---|---|
| **Enabling point** | the function pointer initialization |
| **Advantage** | no build change; also makes it possible to vary the implementation in production |
| **Cost** | function pointers are considered risky by some teams (p. 396) |
| **When** | C, a few functions to substitute |

### `Template Redefinition` (p. 408)

**Problem**: in C++, a class uses a concrete type (`CSocket`) that cannot be instantiated in test.

**Mechanism**: turn the class into a template over that type, then instantiate with a fake in the test; a `typedef` keeps the old name (p. 408-409):

```cpp
template<typename SOCKET> class AsyncReceptionPortImpl { ... };
typedef AsyncReceptionPortImpl<CSocket> AsyncReceptionPort;
```

| Element | Value |
|---|---|
| **Enabling point** | the template's type parameter |
| **Advantage** | the `typedef` avoids changing all references |
| **Cost** | the class becomes a template; heavier compilation |
| **When** | C++ with generics, dependency on a concrete type |

### `Text Redefinition` (p. 412)

**Problem**: in an interpreted language, a method has a side effect.

**Mechanism**: reopen the class in the test file and redefine the method (p. 412):

```ruby
class Account
  def report_deposit(value)
  end
end
```

| Element | Value |
|---|---|
| **Enabling point** | the redefinition in the test file |
| **Risk** | the redefinition **persists until the end of the program**; one test can inherit another's redefinition (p. 413) |
| **When** | Ruby or interpreted language; in C/C++, this is the preprocessing seam (p. 413) |

## 8. Summary table of the 24 techniques

| # | Technique | Page | Enabling point | Main risk |
|---|---|---|---|---|
| 1 | `Adapt Parameter` | 326 | parameter type | does not preserve signatures |
| 2 | `Break Out Method Object` | 330 | new class | exposes private details |
| 3 | `Definition Completion` | 337 | test file | separate build, duplicated definitions |
| 4 | `Encapsulate Global References` | 339 | class instance | large refactoring, name to find |
| 5 | `Expose Static Method` | 345 | static call | changes public visibility |
| 6 | `Extract and Override Call` | 348 | subclass | one call at a time |
| 7 | `Extract and Override Factory Method` | 350 | subclass | impossible in C++ |
| 8 | `Extract and Override Getter` | 352 | subclass | use before initialization |
| 9 | `Extract Implementer` | 356 | declared type | two declarations to maintain |
| 10 | `Extract Interface` | 362 | declared type | one more interface |
| 11 | `Introduce Instance Delegator` | 369 | utility instance | must be able to create it |
| 12 | `Introduce Static Setter` | 372 | setter in `setUp` | does not fix the design |
| 13 | `Link Substitution` | 377 | build / link | invisible seam |
| 14 | `Parameterize Constructor` | 379 | constructor arguments | exposes new types |
| 15 | `Parameterize Method` | 383 | method arguments | extra methods |
| 16 | `Primitivize Parameter` | 385 | free function | conversion to maintain |
| 17 | `Pull Up Feature` | 388 | subclass of the abstract class | one more abstract class |
| 18 | `Push Down Dependency` | 392 | subclass of the abstract class | two classes, renamed role |
| 19 | `Replace Function with Function Pointer` | 396 | pointer init | pointers considered risky |
| 20 | `Replace Global Reference with Getter` | 399 | subclass | every access to replace |
| 21 | `Subclass and Override Method` | 401 | subclass | depends on slicing |
| 22 | `Supersede Instance Variable` | 404 | setter after construction | resource management |
| 23 | `Template Redefinition` | 408 | type parameter | heavier compilation |
| 24 | `Text Redefinition` | 412 | redefinition in the test | persists until the end |

## 9. What the catalog forbids

| Mistake | Why it is rejected | Page |
|---|---|---|
| "I choose the technique that gives the most beautiful design" | The catalog serves testing, not beautifying; design comes later | 325 |
| "These refactorings are safe since they preserve behavior" | Done **without tests**: "not completely safe" | 325 |
| "I use `Adapt Parameter` like the others" | It does not preserve signatures; risk of subtle bug | 328 |
| "`Supersede Instance Variable` is convenient, I use it everywhere" | Resource leaks, destructors; the author avoids it | 117 |
| "`Lean on the Compiler` found all uses" | False with inheritance: a same-named method masks the omission | 316 |
| "`Definition Completion` is simpler than an interface" | Separate build + duplicated definitions to maintain | 338 |
| "I redefine the method in Ruby and forget about it" | The redefinition persists for the whole program | 413 |
| "I apply `Extract Interface` to every class in the hierarchy" | One-to-one ratio, cluttered design | 134 |

## 10. Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| You look for the "right" technique before writing the test | Try first; the compiler reveals the obstacle | 107 |
| The chosen technique changes a signature | Check that it is not `Adapt Parameter`, or pair up | 328 |
| A test setter is called in production | `Supersede`/`Static Setter` are test techniques | 117, 123 |
| The test build requires a separate executable | `Definition Completion`/`Link Substitution`: accepted maintenance cost | 338, 377 |
| A test depends on a global redefinition | `Text Redefinition` leaks between tests | 413 |
| Interfaces pile up one by one | A sign that `Adapt Parameter` or `Subclass and Override` should have been used | 134 |
| The class becomes abstract just for testing | `Push Down Dependency`: check that the UI/domain separation makes sense | 392 |
| A `protected` appears only for the test | Acceptable, but it is a debt to repay after the tests | 140, 402 |
