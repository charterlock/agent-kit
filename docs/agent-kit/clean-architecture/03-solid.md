# Chapters 7 to 11 — SOLID (p. 75-104)

The five principles are presented in the order SRP, OCP, LSP, ISP, DIP. Each answers the same question at a different level: **which dependencies must the code carry, and which must it refuse?** Martin does not present them as five independent recipes; he makes them dialogue, and this dialogue is often what mnemonic versions lack.

| Principle | Received definition | What these pages add | Page |
|---|---|---|---|
| SRP | a class has only one reason to change | "reason" = **actor**; the symptom is accidental duplication and merges | 75-81 |
| OCP | open to extension, closed to modification | the principle also targets **components**; the ideal is zero existing lines changed | 82-88 |
| LSP | a subtype replaces its type | substitutability applies to interfaces and services; a violation **pollutes the architecture** | 89-94 |
| ISP | do not depend on what you do not use | the criterion is the **client's need**; the real problem is carried baggage | 95-98 |
| DIP | depend on abstractions | the target is the **volatile** concretion; violations concentrate in `main` | 99-103 |

Three shifts structure the chapter. SRP is reformulated to become verifiable ("actor", not "thing"). OCP is moved from the class level to the component level, where it becomes a protection hierarchy. DIP is presented as the matrix of the future **Dependency Rule** (p. 103): the curved line of figure 11.1 will become the architectural boundary of the following chapters.

The principles compose explicitly: OCP is obtained by **SRP + DIP** (p. 83), SRP reappears at the component level as CCP and at the architectural level as *Axis of Change* (p. 81), ISP is the class-level version of CRP (p. 98). Reading a single principle is therefore already a reading error.

> Extraction note: figures 7.1 to 11.1 are images absent from the text file. The descriptions below rely solely on the prose that comments on them. Two typos are silently corrected: p. 83 "undo modification" (read *undue*) and p. 85 "FinancialGateway" (read *FinancialDataGateway*).

---

## 1. SRP — a single reason to change, that is, a single actor

**The name is bad, and the chapter starts by saying so.** "Single Responsibility Principle" suggests that a module must "do just one thing" (p. 75). Martin acknowledges that such a principle exists — for **functions**, at the lowest level, when splitting a large function into smaller ones — but asserts that this is **not** SRP (p. 75).

### The three successive formulations

| Formulation | Statement | What it lets through | Page |
|---|---|---|---|
| Historical | "A module should have one, and only one, reason to change." | "reason" remains vague: nobody knows who defines it | 76 |
| User | "A module should be responsible to one, and only one, user or stakeholder." | several users may want the **same** change | 76 |
| Actor | "A module should be responsible to one, and only one, actor." | the version retained by the book | 76 |

**Actor**: "one or more people who require that change" (p. 76). It is therefore not a physical person, nor a service, nor a technical role: it is the **group that requests the same evolution**. A module that answers two groups answers two actors, even if those groups work in the same department.

**Module**: most often a source file; in languages that do not have one, "a cohesive set of functions and data structures" (p. 76). Cohesion is not an extra touch of elegance: "Cohesion is the force that binds together the code responsible to a single actor" (p. 76). In other words, cohesion is the **consequence** of SRP, not its starting criterion.

### Symptom 1 — accidental duplication

The canonical case is the `Employee` class of a payroll application, with `calculatePay()`, `reportHours()` and `save()` (p. 76-77). Three methods, three actors:

- `calculatePay()` is specified by accounting, which reports to the **CFO**;
- `reportHours()` is specified and used by HR, which reports to the **COO**;
- `save()` is specified by the database administrators, which report to the **CTO**.

By gathering these three methods in a single file, developers **couple the actors to one another**: the CFO's decisions can break what the COO depends on (p. 77). The scenario is detailed:

1. `calculatePay()` and `reportHours()` share the calculation of regular hours; to avoid duplication, developers extract it into `regularHours()` (p. 77).
2. The CFO requests an adjustment to this calculation; HR does not want it, because it uses those hours for something else (p. 78).
3. The developer modifies `regularHours()`, tests the payroll calculation, does not notice the other caller; the CFO validates, and it is deployed (p. 78).
4. HR reports now contain false figures; the COO discovers the problem and speaks of millions of dollars lost (p. 78).

The lesson is not "do not factor out": it is that the factoring was done **in the wrong place**. "These problems occur because we put code that different actors depend on into close proximity" (p. 78). SRP says: "separate the code that different actors depend on" (p. 78).

### Symptom 2 — merges

The second symptom is more mundane and more costly at the scale of a team. DBAs want to change the schema of the `Employee` table; HR wants to change the format of the hours report. Two developers, sometimes from two teams, modify the same class; the changes collide (p. 78-79).

- Merging is "a risky affair"; tools are good, but "no tool can deal with every merge case" (p. 79).
- Merging puts the CTO and COO in danger, and the CFO may be affected too (p. 79).
- All symptoms of this type have the same shape: **several people modify the same source file for different reasons** (p. 79).

This is the simplest diagnostic criterion of the chapter: if two actors can trigger modifications to the same file, SRP is violated, even if the code is "clean".

### Solutions: separate, then introduce a facade

| Solution | Mechanism | Cost | Page |
|---|---|---|---|
| Separate data from functions | `EmployeeData` without methods; three classes that do not know each other | three objects to instantiate and track | 79-80 |
| Dedicated facade | `EmployeeFacade` instantiates and delegates; it contains very little code | one level of indirection | 80 |
| Keep the main method in `Employee` | `Employee` acts as a facade for the secondary functions | the original class remains a checkpoint | 80-81 |

The first solution removes accidental duplication: each class holds only the code needed for its function, and "the three classes are not allowed to know about each other" (p. 79). The second answers the only real objection — having to instantiate three objects — without merging responsibilities again. The third is an acknowledged compromise: keep the most important business rules close to the data, and delegate the rest.

**Anticipated objection**: "each class would then have only one function". Martin replies that this is false in practice: the number of functions needed to calculate payroll, produce a report or save data is "likely to be large in each case", and each class will have many **private** methods (p. 81). A class is a **scope**: "Outside of that scope, no one knows that the private members of the family exist" (p. 81). SRP does not count methods; it counts actors.

### SRP at other levels

- **Components**: SRP becomes the **Common Closure Principle** — a component must not have several reasons to change (p. 81, 114).
- **Architecture**: it becomes the *Axis of Change* that justifies creating architectural boundaries (p. 81).
- **Functions**: "a function does one thing" remains a distinct principle, useful at the lowest level, but it must not be called SRP (p. 75).

---

## 2. OCP — open to extension, closed to modification

The principle is formulated by Bertrand Meyer in 1988: "A software artifact should be open for extension but closed for modification" (p. 82). Martin's gloss is the operational part: "the behavior of a software artifact ought to be extendible, without having to modify that artifact" (p. 82).

**The stake is architectural before being local.** If a simple extension of requirements forces massive changes, "the architects of that software system have engaged in a spectacular failure" (p. 82). Students often read it as a class design principle; the chapter insists on its meaning at the component level (p. 82-83).

### The thought experiment

A system displays a financial summary on a web page: scrolling data, negative numbers in red. Stakeholders request the **same** content as a printed report:

- black and white printing;
- correct pagination, headers, footers, column labels;
- negative numbers in parentheses (p. 83).

New code will have to be written. The only question that matters is: **how much old code will have to change?** "A good software architecture would reduce the amount of changed code to the barest minimum. Ideally, zero" (p. 83).

### How to obtain zero

The recipe is explicit and has two steps (p. 83):

1. **Separate what changes for different reasons** — that is SRP. Here, two responsibilities: calculating the data to report and presenting it.
2. **Organize dependencies between these things** — that is DIP. Source code dependencies must cross the boundary in the right direction.

The resulting breakdown (figure 8.2) isolates `Controller`, `Interactor`, `Database` and four components for the `Presenters` and `Views` (p. 84-85). Two reading conventions: open arrows are *using* relations, closed arrows are *implements* or inheritance relations; all arrows are **source code** dependencies: "A depends on B" means that A's code mentions B's name, not the reverse (p. 85).

### The direction rule

Each double line in the diagram is crossed in only one direction; the component graph is unidirectional and the arrows point toward what one wants to **protect** (p. 85-86). Hence the formula to remember:

> "If component A should be protected from changes in component B, then component B should depend on component A." (p. 86)

Applied to the diagram: the `Controller` is protected from the `Presenters`, the `Presenters` from the `Views`, and the `Interactor` from "anything" (p. 86). The `Interactor` is the most protected because it contains the business rules and the highest-level policies; the other components deal with peripheral concerns (p. 86). The `Controller`, peripheral to the `Interactor`, is central for the `Presenters` and the `Views`: protection is therefore a **hierarchy of levels**, not an absolute ranking (p. 86-87).

Martin summarizes: "Architects separate functionality based on how, why, and when it changes" (p. 87); they then organize that functionality into a hierarchy where high-level components are protected from changes in low-level components.

### Two distinct uses of an interface

The diagram looks complex because the interfaces do not all serve the same purpose. Martin distinguishes explicitly:

| Interface | Role | What it prevents | Page |
|---|---|---|---|
| `FinancialDataGateway` | dependency inversion | the `Interactor` depending on the `Database` | 87 |
| `FinancialReportPresenter`, `View` interfaces | dependency inversion | the `Interactor` depending on presenters and views | 87 |
| `FinancialReportRequester` | **information hiding** | the `Controller` knowing the internals of the `Interactor` | 87 |

Without the last one, the `Controller` would have **transitive** dependencies on the `FinancialEntities`. Yet "software entities should not depend on things they don't directly use" (p. 87) — a principle the book finds again with ISP and CRP. An interface can therefore protect against a change (inversion) or against useless knowledge (hiding); confusing the two produces abstractions that protect nothing.

### The trap of anticipation

The classic misunderstanding consists in reading OCP as "foresee all future extensions" and multiplying extension points "just in case". These pages do not say that:

- OCP sets a **result criterion** — reduce the code to change, ideally to zero (p. 83) — not an obligation to guess the future.
- 100% closure is explicitly impossible: "closure must be strategic", limited to the most frequent, expected or already experienced changes (p. 114-115).
- An anticipated abstraction that is never used has a name in the book: it populates the **Zone of Uselessness** (p. 136).
- A "just in case" dependency is exactly what CRP forbids: not depending on what one does not need (p. 115-116).

**Agent reading**: OCP allows not abstracting as long as no real change requires it; it does not allow leaving business rules dependent on a volatile detail. The difference is that between *speculation* and *protecting an identified axis of change*.

---

## 3. LSP — substitutability

In 1988, Barbara Liskov defines the notion of subtype by a substitution property: for every object `o1` of type `S`, if there exists an object `o2` of type `T` such that, for every program `P` defined on `T`, "the behavior of P is unchanged when o1 is substituted for o2", then `S` is a subtype of `T` (p. 89).

Three reading consequences:

- the criterion is **behavioral**, not structural: inheriting or implementing is not enough;
- it is relative to a **client program** `P`: substitutability is judged from the user's point of view;
- it speaks of types and contracts, not of class hierarchies.

### The compliant case

`License` exposes `calcFee()`, called by the `Billing` application; `PersonalLicense` and `BusinessLicense` compute different fees (p. 90). The design respects LSP because the behavior of `Billing` "does not depend, in any way, on which of the two subtypes it uses" (p. 90). Two different implementations, one contract: this is the model to reproduce.

### The canonical violation case: square and rectangle

`Square` is not a correct subtype of `Rectangle`: the height and width of a rectangle are **independently** modifiable, those of a square must change **together** (p. 91). The caller believes they are talking to a rectangle:

- it sets the width to 5;
- it sets the height to 2;
- it checks that the area is 10.

If the object is a square, the assertion fails (p. 91). The problem is not in `Square`'s arithmetic: it is in the subtyping relation, which promises a contract that `Square` cannot honor.

**The only defense is an admission of failure**: "The only way to defend against this kind of LSP violation is to add mechanisms to the User" (p. 91), for example an `if` that detects that the rectangle is actually a square. As soon as the client has to test the concrete type, substitutability is lost: "those types are not substitutable" (p. 91). An `if` on the type is therefore never the fix for an LSP violation; it is its symptom.

### From language to architecture

LSP has "morphed into a broader principle of software design that pertains to interfaces and implementations" (p. 92). The interfaces concerned may be:

- a Java-style interface, implemented by several classes;
- several Ruby classes sharing the same method signatures;
- a set of services answering the same REST interface (p. 92).

In all cases, users depend on well-defined interfaces **and on the substitutability of their implementations** (p. 92). The question is no longer "should we inherit?" but "can the client ignore which implementation it uses?".

### What the violation breaks in the architecture

The counterexample is a taxi service aggregator. The client chooses a taxi on the website; the system dispatches through a REST service whose URI is stored in the drivers' database (p. 92). Bob's URI looks like `purplecab.com/driver/Bob`, and the system appends the fields `pickupAddress`, `pickupTime`, `destination` (p. 92-93).

Acme, the largest local provider, abbreviates `destination` as `dest` (p. 93). Cascading consequences:

1. A **special case** is needed for all Acme drivers.
2. The simplest reflex — an `if` on `acme.com` in the order builder module — is refused: putting a provider's name into the code creates "all kinds of horrible and mysterious errors", not to mention security flaws (p. 93).
3. The acquisition of Purple Taxi immediately raises the question of a second `if` (p. 93).
4. The architect ends up creating an order builder module driven by a **configuration database indexed by URI** (p. 93-94).

| URI | Dispatch format |
|---|---|
| `Acme.com` | `/pickupAddress/%s/pickupTime/%s/dest/%s` |
| `*.*` | `/pickupAddress/%s/pickupTime/%s/destination/%s` |

The result is a "significant and complex" mechanism added only because the REST interfaces are not all substitutable (p. 94). The violation did not break a test: it added a configuration layer, a per-provider axis of variation, and a dependency of the architecture on the identity of partners. This is exactly what LSP at the architectural level makes it possible to avoid.

> "A simple violation of substitutability, can cause a system's architecture to be polluted with a significant amount of extra mechanisms." (p. 94)

---

## 4. ISP — depend only on what you need

The name comes from the diagram: a class `OPS` exposes `op1`, `op2`, `op3`; `User1` uses only `op1`, `User2` only `op2`, `User3` only `op3` (p. 95-96).

In a static language such as Java, the source code of `User1` depends **also** on `op2` and `op3`, even if it does not call them (p. 96). The consequence is concrete: a modification of `op2` forces `User1` to be recompiled and redeployed, although nothing it cares about has changed (p. 96). The solution is to split `OPS` into interfaces `U1Ops`, `U2Ops`, `U3Ops`: `User1` now depends only on `U1Ops` and `op1` (p. 96-97).

### A language question, then an architecture question

The mechanism depends on typing: static languages impose imported or included declarations, which create the source code dependencies; dynamic languages (Ruby, Python) infer at runtime, so they do not have these dependencies and are "more flexible and less tightly coupled" (p. 97). One could conclude that ISP is a language problem.

The chapter refuses this conclusion by looking at the deep motivation: "it is harmful to depend on modules that contain more than you need" (p. 97). This is true of source code dependencies, and it is true **higher up**, at the architectural level.

### The framework and database case

An architect wants to integrate a framework `F` into their system `S`. The authors of `F` tied it to a database `D`: `S` depends on `F`, which depends on `D` (p. 97-98). If `D` contains features that `F` does not use:

- a modification of those features can force the redeployment of `F`, hence of `S`;
- a **failure** of one of those features can cause failures in `F` and in `S` (p. 98).

The criterion of ISP is therefore not the size of the interface, nor the number of methods. It is the **client's need**: a client must not depend on anything it does not use. A fat interface is a symptom; the cause is a dependency carrying baggage.

> "depending on something that carries baggage that you don't need can cause you troubles that you didn't expect" (p. 98)

The link with chapter 13 is explicit: ISP is the "class" version of the **Common Reuse Principle** (p. 98, 116).

---

## 5. DIP — inverting the direction of dependencies

**The rule, in the chapter's words**: "the most flexible systems are those in which source code dependencies refer only to abstractions, not to concretions" (p. 99). In Java, `use`, `import` and `include` statements must target only modules containing interfaces, abstract classes or abstract declarations; no dependency must target a concretion (p. 99). The same rule holds in Ruby or Python, with a harder definition of "concrete module": any module in which the called functions are **implemented** (p. 99-100).

**Its canonical form** — high-level modules do not depend on low-level modules; abstractions do not depend on details; details depend on abstractions — is not quoted word for word in these pages. The chapter gives the operational version: no source code dependency toward a **volatile** concretion (p. 99-101).

### Why the rule is not absolute

"Treating this idea as a rule is unrealistic" (p. 100). `String`, in Java, is concrete; forcing its abstraction would be absurd, and the dependency on `java.lang.String` "cannot, and should not, be avoided" (p. 100). The reason is not a cultural exception: `String` is **stable**, its changes are rare and tightly controlled (p. 100).

The criterion is therefore **volatility**, not concreteness:

- concrete dependencies toward the platform and the operating system are tolerated, because one can count on their stability;
- dependencies toward "the volatile concrete elements of our system" are refused, those actively developed and changing often (p. 100).

### Abstractions are more stable

Any change to an abstract interface corresponds to a change in its implementations; the reverse is not true. Hence "interfaces are less volatile than implementations" (p. 100). Good designers work to **reduce the volatility of interfaces** and to add features to implementations without touching the interfaces — "Software Design 101" (p. 100).

### The four coding practices

| Practice | Statement | Reason | Page |
|---|---|---|---|
| 1 | "Don't refer to volatile concrete classes." | any reference creates a compilation dependency | 100 |
| 2 | "Don't derive from volatile concrete classes." | in a static language, inheritance is the "strongest, and most rigid" relationship | 101 |
| 3 | "Don't override concrete functions." | overriding a concrete function **inherits** its dependencies | 101 |
| 4 | "Never mention the name of anything concrete and volatile." | a restatement of the principle itself | 101 |

Practice 1 "puts severe constraints on the creation of objects and generally enforces the use of Abstract Factories" (p. 100). Practice 3 has an architectural consequence: if a concrete function must vary, it must be made abstract and several implementations created, not overridden.

### The creation problem

Creating an object requires, in almost every language, a source code dependency on its concrete definition (p. 101). The abstract factory solves this point:

1. the `Application` uses `ConcreteImpl` through the `Service` interface;
2. it calls `makeSvc()` on `ServiceFactory`, an interface;
3. `ServiceFactoryImpl` implements that interface and derives from `ServiceFactory`;
4. `ServiceFactoryImpl` instantiates `ConcreteImpl` and returns it as `Service` (p. 101).

The curved line of figure 11.1 is an **architectural boundary**: it separates the abstract from the concrete, and all source code dependencies cross it in the same direction, toward the abstract side (p. 102). The abstract component contains the high-level business rules; the concrete component, the details those rules manipulate (p. 102).

**The flow of control crosses the curved line in the opposite direction** from the source code dependencies. It is this inversion that gives the principle its name: "The source code dependencies are inverted against the flow of control" (p. 102).

### The concrete component and `main`

The concrete component in the figure contains only one dependency: it therefore violates DIP. This is normal: "DIP violations cannot be entirely removed, but they can be gathered into a small number of concrete components" (p. 102). Most systems have at least one such component, often called `main`, which contains the `main` function: it instantiates `ServiceFactoryImpl` and places the instance in a global variable of type `ServiceFactory`, which the `Application` consults (p. 102-103).

DIP therefore does not require a system without concretions. It requires that volatile concretions be **concentrated** where they do not contaminate the rest: at the entry point of the system.

### Toward the Dependency Rule

The chapter announces what follows: the curved line will become the architectural boundaries; the single direction of dependencies, toward more abstract entities, will become the **Dependency Rule** (p. 103). It is the most visible principle of the book's architecture diagrams.

---

## Recap table

| Principle | Question to ask the code | Typical violation | Page |
|---|---|---|---|
| **SRP** | "Who requests this change? Does this file answer to several actors?" | `Employee` with payroll, report and save; `regularHours()` shared between CFO and COO | 76-79 |
| **OCP** | "Does adding this case force a modification of the existing core?" | A new report format forces a modification of the `Interactor` | 82-86 |
| **LSP** | "Can I replace this implementation without the caller changing?" | `if` on `acme.com` in the dispatch order builder | 89-94 |
| **ISP** | "Does this client depend on methods it does not call?" | `User1` recompiled because `op2` changed in `OPS` | 95-97 |
| **DIP** | "Does this policy module mention a volatile concrete class?" | `new ConcreteImpl()` scattered through business rules | 99-103 |

## Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| A class carries methods whose specifications come from different directions | Actors are coupled; the CFO can break the COO | 77-78 |
| A shared calculation is modified for one use and silently breaks the other | Accidental duplication through code proximity | 78 |
| Two teams modify the same file for different reasons | Likely merge, risk for both actors | 78-79 |
| Adding a view, a format or a channel requires modifying the core | OCP is violated; the architecture has failed | 82-83 |
| An `if` on the type, name or URI of a provider appears in the domain | LSP violation; configuration mechanism in sight | 91-93 |
| A client recompiles because a method it does not use has changed | Useless source code dependency (ISP) | 96 |
| A business module imports a concrete infrastructure class | Dependency toward a volatile concretion (DIP) | 99-100 |
| An interface changes with every evolution of the implementation | Interfaces become as volatile as the details | 100 |
| `new` calls to concrete classes are scattered through business rules | Creation not isolated; abstract factory missing | 101-102 |
| An interface exists "just in case", with no client or implementation | Speculative abstraction; cost without benefit | 136 |

## What the book forbids

- **Reading SRP as "a class does one thing"**: that is another principle, reserved for functions (p. 75).
- **Letting two actors depend on the same source file**: coupling of actors is the defect, not the size of the class (p. 78).
- **Counting on the merge tool** to absorb concurrent changes from different actors (p. 79).
- **Considering that a correct extension must modify existing code**: the announced objective is zero lines changed, not merely "few" (p. 83).
- **Putting the name of a concrete partner into the code**: mysterious errors and security flaws (p. 93).
- **Making a client depend on an interface of which it uses only part** (p. 96, 98).
- **Mentioning the name of a volatile concrete class, deriving from it or overriding its concrete functions** (p. 100-101).
- **Claiming to eliminate every DIP violation**: they are concentrated in a small number of concrete components, including `main` (p. 102).
- **Believing that ISP is only a language matter**: the baggage of a framework or a database remains at the architectural level (p. 97-98).
