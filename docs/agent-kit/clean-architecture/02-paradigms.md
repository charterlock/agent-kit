# Chapters 3 to 6 — Paradigms (p. 43-74)

The three paradigms are not three ways of writing code. They are three **prohibitions**. Structured programming removes unconstrained `goto`, object orientation removes hand-rolled function pointers, functional programming removes assignment. Martin insists: none adds power, each imposes a discipline that is "negative in its intent" (p. 45). This thesis governs the reading of the whole part: a clean architecture is made of chosen constraints, not accumulated freedom.

Pagination of the source PDF (the copy has no printed folio). The figures (5.1 to 5.3, 6.1) are not reproduced by the extraction: they are described only through the text surrounding them.

---

## 1. Overview: three paradigms, one single gesture (p. 43-45)

Chapter 3 is a table with three rows. It opens Part II, which starts with code because "software architecture begins with the code" (p. 41). The historical reminder is brief: Turing understands in 1938 that programs are data, writes real programs in 1945, and the language revolution follows — assemblers in the late 1940s, Grace Hopper's A0 compiler in 1951, Fortran in 1953 (p. 41).

Then the distinction that carries everything else: languages are a revolution, **paradigms** are another, "relatively unrelated to languages" (p. 41). A paradigm says which structures to use and when. There are three, and "there are unlikely to be any others" (p. 41-42).

| Paradigm | Discovery (according to the text) | Discipline imposed | Page |
|---|---|---|---|
| Structured | Dijkstra, 1968 | **Direct** transfer of control | 43-44 |
| Object-oriented | Dahl and Nygaard, 1966 | **Indirect** transfer of control | 44 |
| Functional | Church, 1936; LISP 1958 | **Assignment** | 44 |

The book's three definitions, to remember word for word:

> Structured programming imposes discipline on direct transfer of control. (p. 44)

> Object-oriented programming imposes discipline on indirect transfer of control. (p. 44)

> Functional programming imposes discipline upon assignment. (p. 44)

**The reasoning on page 45** is the heart of the chapter:

1. Each paradigm **removes** capabilities; none adds any.
2. They are negative in intent: they say what **not** to do.
3. Together, they remove three things: `goto`, function pointers, assignment.
4. "Is there anything left to take away? Probably not." (p. 45).
5. They were all discovered in the decade 1958-1968; nothing new since.

**Internal tension to point out**: the same text dates λ-calculus to 1936 and asserts that the three paradigms were discovered between 1958 and 1968. The 1936 date is that of the mathematical invention; the cited decade is that of their **adoption** as programming paradigms. The book does not make the distinction explicitly — do not attribute it to the book.

**Conclusion of chapter 3** (p. 45): polymorphism serves to cross architectural boundaries, functional programming to discipline the place of and access to data, structured programming to found the algorithms of modules. The three correspond to the three major concerns of architecture: function, separation of components, data management.

---

## 2. Structured programming: prove, then test (p. 46-51)

### The initial problem

Dijkstra, the first programmer in the Netherlands in 1952, works at the time of vacuum tubes, punched tape and an edit/compile/test cycle of several hours or days (p. 47). His observation: "programming is hard" (p. 47), and programmers do not do it well. A somewhat complex program contains too many details for one brain; a single neglected detail produces a program that **seems** to work and fails strangely.

A biographical detail that Martin uses as an argument: in 1957, the Dutch authorities refuse to register "programmer" as a profession on the marriage certificate, having never heard the word; Dijkstra declares "theoretical physicist" (p. 47). The profession did not yet have a recognized discipline.

### The project: a Euclidean hierarchy

The envisioned solution is mathematical **proof**: a chain of postulates, theorems, corollaries and lemmas, in which the programmer reuses proven structures and assembles the rest by proving it (p. 47).

While looking for how to prove simple algorithms, Dijkstra discovers that **some** `goto` statements prevent the recursive decomposition of a module into smaller units — and therefore forbid the divide-and-conquer needed for a reasonable proof (p. 47). Other uses of `goto` correspond to selection and iteration (`if/then/else`, `do/while`) and, these, can be subdivided into provable units (p. 48).

### Böhm-Jacopini: the founding coincidence

Two years earlier, Böhm and Jacopini proved that every program is built with three structures: **sequence, selection, iteration** (p. 48). The coincidence is remarkable: the structures that make a module provable are exactly the minimal set from which every program is built. "Thus structured programming was born." (p. 48).

The proof techniques, as the book describes them:

| Structure | Method | Page |
|---|---|---|
| Sequence | Enumeration: trace inputs to outputs | 48 |
| Selection | Enumeration of each path; both must yield a correct result | 48 |
| Iteration | Induction: case 1 by enumeration, then N ⇒ N+1, plus entry and exit criteria | 48 |

The cost is explicit: these proofs are "laborious and complex" (p. 48).

### The 1968 letter

In March 1968, Dijkstra publishes "Go To Statement Considered Harmful" in *CACM*. The battle lasts about ten years, by exchanged letters (p. 48-49). It ends because Dijkstra won: `goto` recedes as languages evolve, until it disappears. LISP never had it (p. 49).

A nuance the book takes care to add: Java's named `break` or exceptions are not equivalents of `goto`; they are not totally unrestricted transfers, and languages that keep the keyword often limit the target to the current function (p. 49).

### Functional decomposition

The practical consequence is **functional decomposition**: a problem statement is divided into high-level functions, themselves divided, down to provable units, each expressible with the three structures (p. 49). Structured analysis and design of the 1970s-1980s (Yourdon, Constantine, DeMarco, Page-Jones) derive from it (p. 49).

### The failure of proofs, and the rescue by science

"But the proofs never came." (p. 50). The Euclidean hierarchy was never built; programmers never saw the benefit of formally proving every function. The dream fades.

The replacement is the scientific method, which does not prove but **refutes**:

> Science does not work by proving statements true, but rather by proving statements false. (p. 50)

A physical law is falsifiable and not provable: one bets one's life on `F = ma` without ever demonstrating it. Likewise, a test can prove that a program is incorrect, never that it is correct — this is Dijkstra's quote that Martin takes up:

> Testing shows the presence, not the absence, of bugs. (p. 51)

Hence the thesis: software development is not a mathematical activity, it is **like a science** (p. 51). And the structured restriction keeps all its meaning: only **provable** programs can be declared correct by failure to refute them. A program that cannot be decomposed because of unconstrained `goto` cannot be declared correct, whatever the number of tests.

**Conclusion of chapter 4** (p. 51): what makes structured programming valuable today is the ability to produce **falsifiable units**. Functional decomposition remains a good practice, including at the architectural level: architects define modules, components and services that are easy to test, with analogous restrictive disciplines at a higher level.

---

## 3. Object-oriented programming: three promises, only one kept (p. 52-64)

Martin starts by setting aside two common definitions:

- "The combination of data and function" (p. 52): it would imply that `o.f()` differs from `f(o)`, which he considers "absurd" — structures were passed to functions well before 1966.
- "A way to model the real world" (p. 52): "an evasive answer at best" (p. 52); it does not say what OO is.

What remains is the magic trio: encapsulation, inheritance, polymorphism. The chapter grades them one by one.

### Encapsulation: zero points

C did better than objects. With a forward declaration in a header and the implementation in a separate file, the user has **no** knowledge of the structure or the functions:

> This is perfect encapsulation—in a non-OO language. (p. 54)

C++ breaks this for a technical reason: the compiler needs to know the size of instances of each class (note 1, p. 64), so members must appear in the header. The client knows that `x` and `y` exist; renaming a member forces recompilation of the implementation file. "Encapsulation has been broken." (p. 55). The keywords `public`, `private`, `protected` are described as "a hack" made necessary by this constraint (p. 55). Java and C# remove the header/implementation separation and weaken encapsulation further: declaration and definition can no longer be separated.

The book goes further: many OO languages — Smalltalk, Python, JavaScript, Lua, Ruby (note 2, p. 64) — enforce little or no encapsulation. A nuanced conclusion: OO depends on programmers' good behavior, not on a barrier checked by the machine.

**Methodological point**: the argument is not "encapsulation is useless". It is "encapsulation is not what OO brought". An agent that cites encapsulation as a benefit of object orientation is in the wrong chapter.

### Inheritance: half a point

Inheritance is "simply the redeclaration of a group of variables and functions within an enclosing scope" (p. 56). C programmers did it by hand: a `NamedPoint` structure whose first two fields follow the order of `Point` can pass for `Point` through a pointer cast. That is exactly how C++ implements single inheritance (p. 57).

Real differences: the cast is explicit in C, implicit in OO; multiple inheritance is much harder to counterfeit. The book's assessment: "no point to OO for encapsulation, and perhaps a half-point for inheritance" (p. 57).

### Polymorphism: the decisive point

Polymorphism existed before OO. `getchar()` and `putchar()` behave differently depending on the device behind `STDIN` and `STDOUT` (p. 58). The mechanism is simple: the `FILE` structure contains five function pointers — `open`, `close`, `read`, `write`, `seek` — and each driver fills that structure with its addresses (p. 58-59). `getchar()` reduces to `STDIN->read()`.

In C++, each virtual function has an entry in a `vtable`; derived class constructors load their versions there (p. 59). The conclusion is clear:

> polymorphism is an application of pointers to functions (p. 59)

So "OO has provided nothing new" (p. 59) — corrected at once: OO did not invent polymorphism, it made it **safe and convenient**. The problem with function pointers is that they rely on manual conventions: initialize, call through, everywhere. An oversight produces a bug that is very hard to track down (p. 60). OO removes these conventions, hence these dangers, and allows the conclusion: "OO imposes discipline on indirect transfer of control" (p. 60).

### The power of polymorphism: the plugin

The `copy` program needs **no** modification to read a new device, not even a recompilation: its source code does not depend on that of the drivers (p. 60). Devices have become plugins.

History justifies the design: in the 1950s, programs depended on punched cards; when customers moved to magnetic tape, large parts had to be rewritten. The plugin architecture was invented for independence from devices and equips almost every operating system since (p. 60-61). But programmers did not extend it to their own programs, because function pointers were dangerous.

> OO allows the plugin architecture to be used anywhere, for anything. (p. 61)

### Dependency inversion

Before safe polymorphism, the call tree imposed the structure: `main` called high-level code, which called mid-level code, which called low-level code; source code dependencies followed the flow of control (p. 61). To call, one had to name the called module — `#include`, `import`, `using`. The architect had almost no option.

With polymorphism, an interface interposes itself: `HL1` calls `F()` from `ML1` **through** an interface. At runtime, the interface does not exist (p. 62). But the source code dependency between `ML1` and the interface points in the opposite direction from the flow of control (p. 62). This is **dependency inversion**, and its scope is absolute:

> any source code dependency, no matter where it is, can be inverted (p. 62)

The architect therefore controls the direction of **all** source dependencies, without being constrained to align them with the execution flow.

**Concrete consequence** (p. 63): rearrange dependencies so that the database and the user interface depend on business rules, and not the other way around. Business rules mention neither the UI nor the database; the three compile into separate deployment units (jar, DLL, Gem). Hence two named properties:

- **independent deployability**: modifying a component redeploys only that component;
- **independent developability**: different teams can develop components separately.

**Final definition of chapter 5** (p. 63): for the architect, OO is the ability, through polymorphism, to obtain absolute control over every source dependency in the system, and therefore to build a plugin architecture where high-level policies ignore low-level details.

---

## 4. Functional programming: removing assignment (p. 65-71)

The chapter starts from an example, not a theory. Displaying the squares of the first 25 integers:

- in Java, a `for` loop with a mutable counter `i` (p. 66);
- in Clojure, a composition of `range`, `map`, `take`, `println` (p. 66).

The point is not concision but the absence of a mutated variable: in the Clojure version, `x` is initialized and never modified. Infinite lists are created only up to the 25th element, because nothing is evaluated before being accessed (p. 67).

> Variables in functional languages do not vary. (p. 67)

### Why this concerns the architect

The answer is brutally simple: all race conditions, deadlocks and concurrent update problems come from mutable variables (p. 67). Without an updated variable, no race; without a mutable lock, no deadlock.

Immutability is practicable only with infinite storage and speed. Otherwise, compromises are needed — and this is where the chapter becomes architectural.

### Mutability segregation

The standard compromise: separate the application, or the services, into **mutable** and **immutable** components (p. 68). Immutable components work in a purely functional way; they communicate with components that allow mutation. Since mutation exposes all concurrency problems, variables are protected by **transactional memory**, which treats variables the way a database treats records on disk (p. 68).

The example given is Clojure's `atom` and `swap!`, which applies a *compare and swap* algorithm with retry on conflict (p. 68-69). Acknowledged limitation: the `atom` suffices for simple applications, not for concurrent updates of several dependent variables; more elaborate mechanisms are then needed (p. 69).

The architect's rule is a gradient, not a dogma: push as much processing as possible into immutable components, and keep as much code as possible out of those that must mutate (p. 69).

### Event sourcing

The reasoning proceeds by reductio ad absurdum. A bank stores balances and mutates them on each deposit or withdrawal. Variant: store only transactions, and recompute the balance by adding them up from the origin (p. 69-70). This seems absurd — storage and computation would grow without bound — but only if one requires the process to work **forever** (p. 70).

Yet offline storage grows to the point that terabytes have become small. Transactions can therefore be stored, with shortcuts: record the state at midnight, then recompute only from midnight (p. 70).

The architectural consequence is twofold:

1. **Nothing is deleted or updated** in such a store: applications are no longer CRUD but **CR** (p. 70).
2. Lacking update and deletion, **no concurrent update problem** can arise.

With enough storage and power, an application can be entirely immutable, hence "entirely functional" (p. 70). The final analogy makes the process familiar: this is exactly how a version control system works.

---

## 5. Part conclusion: what we have learned not to do (p. 71)

| Paradigm | Book's formulation | Page |
|---|---|---|
| Structured | Discipline imposed on direct transfer of control | 71 |
| Object-oriented | Discipline imposed on indirect transfer of control | 71 |
| Functional | Discipline imposed on variable assignment | 71 |

"Each of these three paradigms has taken something away from us" (p. 71). None has increased power or capabilities. The assessment of fifty years is negative knowledge:

> What we have learned over the last half-century is what not to do. (p. 71)

Hence the uncomfortable observation: software is not a technology that progresses quickly. The rules are the same as in 1946, when Turing wrote the first code executed on an electronic computer. Tools and hardware have changed, the essence has not (p. 71). And the final definition, which is also a list of what an architect has at their disposal:

> sequence, selection, iteration, and indirection. Nothing more. Nothing less. (p. 71)

Scope note: pages 72-74 open Part III and summarize SOLID (SRP, OCP, LSP, ISP, DIP) without developing it. They are not covered here.

---

## Summary table — paradigm | withdrawal | architectural consequence

| Paradigm | What it takes away from the programmer | Architectural consequence | Page |
|---|---|---|---|
| Structured | Unconstrained `goto` | Modules decomposable into falsifiable units; functional decomposition at all levels | 44, 48, 51 |
| Object-oriented | Hand-rolled function pointers | Absolute control over the direction of source dependencies; plugin architecture; independent deployment and development | 44, 60-63 |
| Functional | Variable assignment | Discipline over the place of and access to data; immutable components, segregated mutability, event sourcing | 44, 67-70 |

---

## Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| OO is justified by encapsulation | C had it perfectly; C++ broke it | 54-55 |
| Inheritance is presented as the main gain of objects | Half a point, at best | 57 |
| A class diagram stands in for an architecture | Objects are worth only through polymorphism and inversion | 62-63 |
| `private` is treated as a security boundary | It is a technical workaround, little or not enforced everywhere | 55 |
| Business rules import the UI or the database schema | Source dependencies have not been inverted | 63 |
| `goto` is replaced by exceptions or named `break` for the same flexibility | They are not unrestricted transfers | 49 |
| A giant function with multiple jumps | Not decomposable, therefore not falsifiable | 47-48, 51 |
| Tests are supposed to prove that the code is correct | They only prove incorrectness | 51 |
| Each state is protected by an additional lock | The cause is the mutable variable, not the lock | 67 |
| Nobody can explain how the current state was reached | Store transactions, not only the state | 70 |
| A fourth paradigm is expected | There is nothing left to take away | 45 |

## What the book forbids

- Defining OO by encapsulation or by "modeling the real world" (p. 52-55).
- Counting encapsulation as a contribution of objects, or inheritance as their main contribution (p. 54-57).
- Writing an unconstrained `goto`, or presenting an exception as its equivalent (p. 48-49).
- Claiming that a test proves the absence of bugs (p. 51).
- Letting a source dependency follow the flow of control when it could be inverted (p. 61-62).
- Making business rules depend on the interface or the database (p. 63).
- Using hand-rolled function pointers where the language offers safe polymorphism (p. 60).
- Treating mutability as inevitable: segregation is the compromise, not permission (p. 67-69).
- Expecting a new paradigm that would add capabilities (p. 45).
- Confusing the adoption of a paradigm with its mathematical invention (p. 44-45).
