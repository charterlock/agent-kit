# Chapters 11 to 13 — Systems, emergence and concurrency (p. 153-192)

Chapter 11 (Kevin Dean Wampler) moves up a notch: clean code is not enough if the architecture is invasive, and the only defensible architecture is one that can be tested and grown in small steps. Chapter 12 (Jeff Langr) gives that growth a method: four ordered rules, whose first — tests — makes the other three possible. Chapter 13 (Brett L. Schuchert) changes register: concurrency is treated as a recognized danger, a decoupling of *what* and *when* that requires its own rules and its own test tooling. The three chapters share the same intellectual operation — separating what changes for different reasons — applied at three scales: the system, the design, execution. But they never cite one another, and no example unfolds the three together.

## Landmarks

| Pages | Content |
|---|---|
| 153-156 | Opening of Wampler; *How Would You Build a City?*; construction vs use; `getService()`; Separation of Main; Factories (figures 11-1, 11-2) |
| 157-160 | Dependency Injection; *Scaling Up*; EJB2 counterexample; listings 11-1 and 11-2; XML descriptors; DTO |
| 160-166 | Cross-Cutting Concerns; Java Proxies (11-3); Pure Java AOP (11-4); figure 11-3; EJB3 (11-5); AspectJ |
| 166-169 | Test Drive the System Architecture; BDUF; Optimize Decision Making; standards; DSL; conclusion |
| 169-170 | Bibliography of chapter 11 |
| 171-172 | Opening of Langr; the four rules; rule 1; rules 2-4 |
| 173-176 | No Duplication; `isEmpty`/`size`; `replaceImage`; TEMPLATE METHOD; Expressive; Minimal; conclusion |
| 177-180 | Opening of Schuchert; Why Concurrency?; Myths; Challenges |
| 180-183 | Concurrency Defense Principles; Know Your Library; Thread-Safe Collections |
| 183-185 | Know Your Execution Models |
| 185-186 | Synchronized methods; size of critical sections; shut-down |
| 186-190 | Testing Threaded Code and its subsections; instrumentation |
| 190-191 | Conclusion; bibliography |

Page 192 is blank. Chapter 11 contains three figures (11-1, 11-2, 11-3) of which the source gives only the **caption**: the drawing is absent, and nothing in this document claims to reconstruct it. The five listings (11-1 to 11-5) are present but degraded by extraction: the constructor of `BankProxyHandler` is called `BankHandler` (p. 162), Java imports are faulty (`java.utils`), and listing 11-5 has shifted braces around `addAccount` (p. 165-166). Chapters 12 and 13 have neither figure nor numbered listing: only inline code.

---

## Chapter 11 — Systems (p. 153-170)

### 11.1 How Would You Build a City? (p. 154)

Ray Ozzie's epigraph sets the tone: "Complexity kills. It sucks the life out of developers, it makes products difficult to plan, build, and test." (p. 153). The city then serves as a model of division of labor: nobody alone manages water, electricity, traffic, police, building codes; some hold the big picture, others the detail. The city works because it has evolved adapted levels of abstraction and modularity, which let components work without understanding the whole (p. 154).

The diagnosis follows immediately: software teams are often organized like cities, but their systems do not have this separation of concerns or these levels of abstraction. Clean code settles the problem at low levels; the chapter announces the same care at the system level. A remark the text does not itself draw: the city has no single architect, and it produces its standards by evolution — two ideas the chapter will reuse (decentralized decisions p. 167, standards p. 168) without tying them to the metaphor.

### 11.2 Separate Constructing a System from Using It (p. 154-155)

The metaphor of the hotel under construction is concrete: crane, construction elevator, hard hats, then, a year later, glass facade and occupants. The thesis: separate the startup process — building objects and wiring dependencies — from the execution logic that takes over afterwards (p. 154). Separation of concerns is presented as one of the oldest and most important design techniques in the trade.

The counterexample is the most instructive because it is **reasonable**:

```java
public Service getService() {
  if (service == null)
    service = new MyServiceImpl(...); // Good enough default for most cases?
  return service;
}
```

The LAZY INITIALIZATION idiom has three real merits: no construction cost if the object is not used, faster startup, never returns `null`. The chapter concedes all of this, then lists the costs:

| Claimed merit | Corresponding cost |
|---|---|
| Construction only on use | Hard-wired dependency on `MyServiceImpl` and everything its constructor requires |
| Fast startup | Compilation impossible without resolving these dependencies, even if the type is never instantiated at runtime |
| Never `null` | In tests, a TEST DOUBLE or a MOCK must be placed before the call, and both paths (`null` and non-`null`) tested |
| — | The method does construction **and** logic: SRP violation "in a small way" (p. 155) |
| — | The class must know the global context to choose the implementation; nothing says a single type suits all contexts |

The decisive point is not the isolated idiom, but its **multiplication**: many small setup devices scatter the overall initialization strategy, with little modularity and often significant duplication (p. 155). It is an argument of propagation, not of local fault. The practical consequence is a review principle: look for `new` in the domain, lazy singletons and service locators, not because they are wrong once, but because they become the default wiring system.

Hence the recommendation: modularize the startup process separately and adopt a global and coherent strategy for resolving major dependencies (p. 155).

| | Construction | Use |
|---|---|---|
| Moment | startup | runtime |
| Responsibility | instantiate, wire | execute business logic |
| Knowledge | knows concrete implementations | knows only abstractions |
| Dependencies | go from `main` to the application | no arrow toward `main` (figure 11-1, p. 156) |
| Testability | replaced by the test or the container | testable alone, without a container |

#### Separation of Main (p. 155)

The minimal solution: move all construction into `main`, or into modules called by `main`, and design the rest of the system assuming objects are built and wired. The flow of control is readable, and above all the direction of dependency arrows is **single**: from `main` to the application. The application ignores the existence of `main` and of the construction process; it expects everything to be ready.

This is the architectural form of the Dependency Inversion Principle of chapter 10, but the chapter does not name it here. The cost is not discussed: `main` becomes an omniscient module, and nothing is said of its size, readability or testing. Since figure 11-1 is present only through its caption, the exact geometry of the "barrier" remains unverifiable.

#### Factories (p. 155-156)

The case where the application must decide **when** an object is created: in order processing, it must create the `LineItem`s of an `Order`. The ABSTRACT FACTORY allows leaving it that temporal control while keeping the construction details on the `main` side. The factory interface is on the application side, the implementation (`LineItemFactoryImplementation`) on the `main` side; dependencies always point from `main` to the application. The application controls the moment and can even provide specific constructor arguments, without knowing how construction is done.

The distinction to remember is that of two responsibilities: **the when** remains with the domain, **the how** goes to configuration. It is the same division as in the rest of the chapter, one degree finer.

#### Dependency Injection (p. 157)

DI is defined as the application of Inversion of Control to dependency management. IoC moves secondary responsibilities to dedicated objects, which supports SRP: an object must not instantiate its own dependencies, it passes that responsibility to an authoritative mechanism — `main` or a container.

The chapter grades the forms:

- **JNDI** is *partial* DI: the caller does not choose the returned type, but it actively resolves the dependency (`jndiContext.lookup(...)`).
- **True DI**: the class is completely passive; it exposes setters, constructor arguments, or both. The container instantiates and wires, from a configuration file or a construction module. Spring is given as the reference container in Java.

The chapter then answers the LAZY objection: most containers construct only on demand, and many know how to invoke factories or create proxies, which allows LAZY-EVALUATION and comparable optimizations. Note 5 tempers this: "Don't forget that lazy instantiation/evaluation is just an optimization and perhaps premature!" (p. 157). The gain of DI is that the domain no longer contains a reference to construction; its cost — wiring errors moved from the compiler to runtime, indirection that blurs navigation — is not examined.

### 11.3 Scaling Up (p. 157-160)

Urban growth still serves as a model: narrow roads then paved then widened, small buildings replaced by skyscrapers, services added with density. The pain is real — the classic question of the driver stuck in a construction site — but the answer is that it could not have happened otherwise: who would justify a six-lane highway crossing a town that anticipates its growth?

Hence the formula: "It is a myth that we can get systems "right the first time."" (p. 158). The method is that of iterative agility: implement only today's stories, then refactor and extend for tomorrow's. TDD and refactoring make it possible **at the code level**. The system-level question is asked explicitly: does architecture not require prior planning?

The answer is the thesis of the chapter: software systems are unique because ephemeral, and their architectures **can** grow by increments — provided a correct separation of concerns is maintained (p. 158). The conditional carries all the weight: incremental growth is not free, it is the reward for the decoupling built above.

#### The EJB2 counterexample (p. 158-160)

An Entity Bean is defined as the in-memory representation of a table row. For a persistent `Bank`, one needed:

1. a local interface (same JVM) or remote interface (separate JVM) for clients — listing 11-1, which duplicates each address attribute in a getter and setter, with `throws EJBException`, plus `getAccounts`, `setAccounts`, `addAccount(AccountDTO)`;
2. an implementation class that extends the container types and implements the lifecycle methods — listing 11-2: `ejbCreate`, `ejbPostCreate`, `setEntityContext`, `unsetEntityContext`, `ejbActivate`, `ejbPassivate`, `ejbLoad`, `ejbStore`, `ejbRemove`, often empty;
3. one or more XML deployment descriptors for object-relational mapping, transactions, security.

The consequences follow one another: business logic is coupled to the container; isolated unit testing requires mocking the container — difficult — or deploying on a real server; reuse outside EJB2 is practically impossible; inheritance between beans is forbidden, which undermines OO; DTOs, structures without behavior, duplicate the types and impose copy code.

The judgment is retrospective and severe, but it must be read for what it is: it is not "containers are bad", it is "coupling the domain to the container destroys testability, reuse and inheritance". The chapter will acknowledge later (p. 168) that EJB2 was mostly adopted because it was **a standard**.

### 11.4 Cross-Cutting Concerns (p. 160-166)

A cross-cutting concern crosses the natural boundaries of the domain: one wants to persist all objects according to the same strategy, with the same naming conventions, the same transactional semantics. In principle, the strategy is thought out in a modular and encapsulated way; in practice, the same code spreads through many objects. The precise formulation of the problem is the **fine intersection** of two modularities: the framework is modular, the domain is modular, their intersection is not (p. 160). EJB architecture "anticipated" AOP.

An aspect is a modular construct that specifies **where** in the system a behavior must be modified consistently to serve a concern, by means of a concise declarative or programmatic mechanism. The modification is non-invasive: no manual editing of the target code.

#### Java Proxies (p. 161-163)

JDK dynamic proxies work only on interfaces; to proxy classes, CGLIB, ASM or Javassist are needed. Listing 11-3 shows the skeleton: a `Bank` interface, a `BankImpl` POJO, a `BankProxyHandler implements InvocationHandler` that dispatches on method name via reflection and calls the database, then `Proxy.newProxyInstance(...)`.

The reasoning is one of **reading cost**: there is a lot of code, relatively complicated even for this simple case, and bytecode manipulation libraries are just as demanding; this volume and complexity make the code hard to keep clean (p. 163). Above all, a proxy offers no mechanism to designate execution points at the system scale: it is therefore not a real AOP solution. Note 11 is conceptually the most important of the section:

> "The real value of an AOP system is the ability to specify systemic behaviors in a concise and modular way." (p. 163)

In other words: do not confuse AOP with its implementation techniques (method interception, proxy wrapping). The criterion is declarativeness, not mechanism.

#### Pure Java AOP Frameworks (p. 163-165)

Spring AOP and JBoss AOP use proxies internally to implement aspects in pure Java — "pure" meaning without AspectJ. The reversal is that one writes the business in POJOs: no dependency on enterprise frameworks, hence conceptually simpler, easier to test-drive, maintain and evolve. Infrastructure — persistence, transactions, security, cache, failover — is declared in files or APIs.

Listing 11-4 (Spring 2.5) chains three beans: `appDataSource` (`BasicDataSource`, MySQL driver, URL, user), `bankDataAccessObject` (the DAO, with `dataSource-ref`), `bank` (the model, with `dataAccessObject-ref`). Figure 11-3, "Russian doll of decorators", describes the stack: the client believes it calls `getAccounts()` on a `Bank`, it actually talks to the outermost decorator of a set of DECORATORs that extend the POJO. Decorators can be added for transactions, cache, etc.

On the application side, two lines suffice to request the root bean from the container (`XmlBeanFactory`, `getBean("bank")`). Spring-specific code being minimal, the application is almost entirely decoupled from the framework, which eliminates the coupling problems of EJB2. XML is verbose and hard to read, concedes the chapter, but the "policy" it expresses is simpler than the logic of proxies and aspects hidden and generated automatically. The success of Spring led to the complete redesign of EJB in version 3, which largely follows this declarative model (XML and/or Java 5 annotations).

Listing 11-5 shows the EJB3 `Bank`: `@Entity`, `@Table(name = "BANKS")`, `@Id @GeneratedValue`, an inner class `@Embeddable Address`, an `@Embedded Address` field, a collection `@OneToMany(cascade = ALL, fetch = EAGER, mappedBy = "bank")`, and ordinary getters/setters; `addAccount` is content to do `account.setBank(this)` then add to the collection. The code is much cleaner: entity details remain, but contained in annotations, hence localized, and the code remains clear, testable and maintainable. The chapter judges the compromise acceptable if the mappings change little, and recalls that they can be moved to XML to get back a pure POJO.

#### AspectJ Aspects (p. 166)

AspectJ is the most complete tool: an extension of Java with first-class aspects. Pure Java approaches suffice in 80 to 90% of cases — a figure asserted without measurement (p. 166). The drawback is adoption: new tools, new language constructs, new idioms. The "annotation" form of AspectJ and Spring integration mitigate the cost. The full discussion is explicitly out of scope.

| Mechanism | What it does | Cost or limitation | Page |
|---|---|---|---|
| Java Proxies (JDK) | `InvocationHandler` + reflection; wraps interfaces | volume and complexity; classes not covered without CGLIB/ASM/Javassist; no systemic points | 161-163 |
| Spring AOP / JBoss AOP | generated proxies, declarative aspects, POJOs preserved | verbose XML; "pure Java" = without AspectJ | 163-165 |
| AspectJ | first-class aspects, pointcuts | new tools and new language; covers the remaining cases | 166 |

The progression goes from explicit mechanism to declaration, with more power as one approaches AspectJ — and a growing adoption cost. The selection criterion remains that of note 11: how much mechanism leaks into the domain.

### 11.5 Test Drive the System Architecture (p. 166-167)

If business logic is written in POJOs decoupled from architectural concerns, then the architecture itself can be test-driven: it evolves from simple to sophisticated by adopting technologies on demand. BDUF (Big Design Up Front) is not only useless, it is **harmful**, for two reasons: psychological resistance to throwing away earlier effort, and the influence of architectural choices on later thinking. It is a cognitive argument, not an economic one — and that is what makes it interesting.

Building architects must do BDUF because a physical structure does not radically reorganize itself once built. Software has its own *software physics*, but radical change is economically feasible **if** the structure separates its concerns effectively. One can therefore start from a "naively simple" but well-decoupled architecture, deliver quickly, then add infrastructure. The largest websites are summoned as proof — without name, without figure.

Important nuance: no "rudderless" project. One keeps expectations on scope, objectives, schedule and general structure; above all one keeps the ability to change course. EJB is given as an example of over-engineered API, and the chapter generalizes: even a good API can be too much, and a good API should largely disappear from view most of the time (p. 167), so that creative effort goes to user stories.

The recap deserves to be quoted because it condenses the whole chapter:

> "An optimal system architecture consists of modularized domains of concern, each of which is implemented with Plain Old Java (or other) Objects." (p. 167)

With integration by aspects or equivalent tools, this architecture is test-driven "just like the code". The expression is stronger than the demonstration: no example of architecture testing is given.

### 11.6 Optimize Decision Making (p. 167-168)

Modularity and separation of concerns make decentralized management possible: in a fairly large system, nobody can make all the decisions. Two rules: entrust responsibilities to the most qualified, and **delay** decisions until the last possible moment. This is neither laziness nor irresponsibility: it is the condition of an informed choice, with the maximum of customer feedback, reflection and implementation experience.

> "A premature decision is a decision made with suboptimal knowledge." (p. 168)

The flexibility of modularized POJOs allows just-in-time decisions and reduces their complexity. The chapter does not say which decisions are **irreversible** — data format, exposed protocol, vendor lock-in — although these are precisely those for which "waiting" is not an option. It is the practical limit of the maxim.

### 11.7 Use Standards Wisely, When They Add Demonstrable Value (p. 168)

Construction is a mature industry, with parts, methods and standards optimized by centuries of pressure. Software sometimes imitates this model poorly: many teams chose EJB2 **because it was a standard**, even when a lighter design would have sufficed; others became obsessed with highly publicized standards and lost sight of customer value.

The benefits of standards are real: reusing ideas and components, recruiting experienced people, encapsulating good ideas, wiring components. But the standardization process can be too slow for the industry, and some standards lose contact with the real needs of their adopters. The title gives the criterion — "when they add demonstrable value" — without providing the method of demonstration. The historical irony is not pointed out: EJB3 became a standard by adopting Spring's model, that is, a de facto practice later consecrated de jure.

### 11.8 Systems Need Domain-Specific Languages (p. 168-169)

Construction has a vocabulary, idioms, patterns that convey essential information concisely. Software is experiencing a renewed interest in DSLs: small separate scripting languages, or APIs in a standard language, that make it possible to write code like structured prose that a domain expert could write.

A good DSL minimizes the communication gap between the business concept and the code implementing it; if one implements in the expert's language, the risk of faulty translation decreases. DSLs raise the level of abstraction above code idioms and patterns, and let intention be revealed at the right level. Hence the conclusion:

> "Domain-Specific Languages allow all levels of abstraction and all domains in the application to be expressed as POJOs […]" (p. 169)

JMock is cited as an example of a Java API that creates a DSL. But the chapter shows no concrete DSL, does not distinguish internal DSL (fluent API) from external DSL (dedicated language), and discusses neither the construction cost nor the maintenance cost of a homegrown language. The final claim is more a program than a result.

### 11.9 Conclusion and bibliography (p. 169-170)

An invasive architecture overwhelms business logic and destroys agility; when the domain is obscured, bugs hide more easily and stories become harder to implement; agility compromised, productivity drops and the benefits of TDD are lost. At all levels of abstraction, intention must be clear — which presupposes POJOs and non-invasive mechanisms such as aspects. The last sentence is a safeguard against the chapter's own over-engineering: "never forget to use the simplest thing that can possibly work" (p. 169).

The bibliography (p. 169-170) is technical and dated: Alexander, AOSD, ASM, AspectJ, CGLIB, Colyer, DSL, Fowler (IoC/DI), Goetz, Javassist, JBoss, JMock, Kolence, Spring, Mezzaros, GOF. It serves as a map of tools, not as a theoretical corpus.

---

## Chapter 12 — Emergence (p. 171-176)

### 12.1 Getting Clean via Emergent Design (p. 171-172)

The chapter opens with three rhetorical questions: what if four simple rules sufficed to produce good designs? if they gave access to principles like SRP and DIP? if they made the design **emerge**? The reference is Kent Beck and his four rules of Simple Design (`[XPE]`). The key word is "emergence": one does not apply a design, one follows local rules and a structure appears.

| Rule | Verification question | Page |
|---|---|---|
| 1. Runs all the tests | Does the suite pass entirely, all the time? Is the system verifiable? | 172 |
| 2. Contains no duplication | Two identical or similar lines, two implementations of the same knowledge? | 173-175 |
| 3. Expresses the intent | Does a reader guess the responsibility from the name and the purpose from the size? | 175-176 |
| 4. Minimizes classes and methods | Does the split manufacture more parts than the problem requires? | 176 |

The order is an order of **priority**, not a project sequence: in case of conflict, rule 1 prevails over 2, 2 over 3, 3 over 4. The chapter asserts that the rules are given in order of importance (p. 172), which implies this arbitration procedure without making it explicit.

### 12.2 Simple Design Rule 1: Runs All the Tests (p. 172)

A design must produce a system that does what is intended; a design perfect on paper but unverifiable makes the whole paper effort doubtful. The operational definition: testable is a system tested completely and that passes all its tests all the time. Hence the formula: "Systems that aren't testable aren't verifiable." (p. 172), and the more radical conclusion that an unverifiable system should never be deployed.

The central reasoning is a feedback loop, not a proof:

1. making the system testable pushes toward small classes with single responsibility;
2. it is easier to test classes that comply with SRP;
3. the more tests one writes, the more one pushes toward what is simple to test;
4. tight coupling makes tests difficult, so one uses DIP, dependency injection, interfaces, abstraction;
5. the design improves further.

The chapter is surprised by it itself: a simple and obvious rule — having tests and running them continuously — acts remarkably on the OO goals of low coupling and high cohesion. Writing tests leads to better designs (p. 172). It is the strongest thesis of the chapter, and it rests on experiential plausibility, not on measurement.

### 12.3 Simple Design Rules 2–4: Refactoring (p. 172)

Once tests are in place, one is allowed to clean up. One refactors by increments: every few lines added, one stops, asks whether the design has just degraded, cleans up, reruns the tests. The presence of tests removes the fear of breaking — this is the explicit link with chapter 9.

During this refactoring, one can apply the whole corpus of good design: increase cohesion, reduce coupling, separate concerns, modularize, reduce functions and classes, name better. Rules 2 to 4 are therefore not three separate activities: they are the **criteria** of continuous refactoring. This reading is the most useful for an agent, because it turns four slogans into a single loop: test → observation of degradation → cleanup → test.

### 12.4 No Duplication (p. 173-175)

"Duplication is the primary enemy of a well-designed system." (p. 173). It represents additional work, risk and complexity. The chapter distinguishes several forms: identical lines, similar lines (which can be brought closer to factor them better), and duplication of implementation.

| Form | Chapter's example | Remedy |
|---|---|---|
| Identical lines | `dispose()`, `System.gc()`, reassignment in two methods | extract `replaceImage` |
| Similar lines | `scaleToOneDimension` and `rotate` | normalize, then extract |
| Duplication of implementation | `isEmpty` with a boolean, `size` with a counter | express one through the other |
| High-level duplication | `accrueUSDivisionVacation` / `accrueEUDivisionVacation` | TEMPLATE METHOD |

The `isEmpty`/`size` case is the most abstract and the most useful: two separate implementations is the same knowledge twice — the definition of emptiness — with two risks of desynchronization. The solution `return 0 == size();` does not only remove lines, it **derives** one definition from the other.

The `replaceImage` case is tiny: `scaleToOneDimension` and `rotate` share `image.dispose(); System.gc(); image = newImage;`. Extracting this block seems disproportionate; this is precisely the argument of the chapter: a clean system demands the will to eliminate duplication, even over a few lines (p. 173). And the side effect is discovery: by extracting, one sees an SRP violation, one can move the method to another class, raise its visibility, and a colleague will reuse it elsewhere. It is "reuse in the small" which, according to the text, melts complexity and conditions "reuse in the large" (p. 174) — a statement of principle, not measured.

TEMPLATE METHOD handles higher-level duplication. `VacationPolicy` contains two methods that calculate hours, apply legal minimums, then pass to payroll; only the calculation of minimums differs (US vs EU). The refactoring extracts `accrueVacation()` which calls `calculateBaseVacationHours()`, `alterForLegalMinimums()` (abstract) and `applyToPayroll()`; `USVacationPolicy` and `EUVacationPolicy` fill the hole. The reasoning is that of an **algorithm with varying slots**: the stable part becomes a skeleton, the variable part an abstract method. The chapter does not point out that this remedy introduces inheritance, hence coupling — precisely what chapter 10 recommended to watch.

### 12.5 Expressive (p. 175-176)

The economic thesis: most of a project's cost is long-term maintenance; to reduce defects on change, one must be able to understand what the system does; the more complex the system, the more time understanding takes and the more likely misunderstanding is. Code must therefore clearly express its author's intention.

The means listed:

- **names**: hear a class or function name without being surprised by its responsibilities;
- **size**: small functions and classes, hence easy to name, write, understand;
- **standard nomenclature**: naming classes with the patterns they implement (`COMMAND`, `VISITOR`) is an act of communication;
- **tests**: well-written tests serve as documentation by example and give a quick idea of what a class is.

The most important means is the least tooled: **try**. One often obtains code that works, then moves to the next problem without making it readable. The reminder is curt: "the most likely next person to read the code will be you" (p. 176). The conclusion is a call to craft — choose better names, split large functions, take care of what one has created — and the text recalls that attention is a precious resource (p. 176).

### 12.6 Minimal Classes and Methods (p. 176)

An explicit counterweight to the first three rules: eliminating duplication, expressiveness and SRP can be pushed too far, to the point of producing a multitude of tiny classes and methods. The rule therefore asks to keep **counts** low. Two dogmas are named: the mandatory interface for every class, and the systematic separation of fields (data classes) and behaviors (behavior classes). One must resist them and adopt a pragmatic approach.

The chapter accepts the hierarchy: it is the least priority rule. Better tests, no duplication and expression than a low count. Note the tension with chapter 10, which precisely refused to measure a class in lines or methods: here, the count returns as an indicator, but only as a brake, never as an objective.

### 12.7 Conclusion and bibliography (p. 176)

No set of practices replaces experience — the answer is clear. But the book's practices are a crystallized form of decades of experience, and Simple Design encourages and makes it possible to adhere to principles and patterns that would otherwise take years to learn. Bibliography: `[XPE]` (Beck, *Extreme Programming Explained*, 1999) and `[GOF]`.

---

## Chapter 13 — Concurrency (p. 177-192)

The chapter is signed Brett L. Schuchert and opens with an epigraph from James O. Coplien: "Objects are abstractions of processing. Threads are abstractions of schedule." (p. 177). It announces its status from the start: concurrency is a whole-book topic, and this chapter is only an overview, with a more detailed tutorial in "Concurrency II" on page 317 — that is, appendix A. This announcement structures the whole reading: the chapter gives principles and heuristics, not proofs nor complete algorithms.

### 13.1 Why Concurrency? (p. 178-179)

"Writing clean concurrent programs is hard—very hard." (p. 178). The opening observation is also a warning: multithreaded code may look correct on the surface and be broken deep down; it works until load is applied.

The definition is the most quoted of the chapter:

> "Concurrency is a decoupling strategy. It helps us decouple what gets done from when it gets done." (p. 178)

In single-thread mode, the *what* and the *when* are so tightly coupled that the state of the application can be read in the call stack: one breakpoint, or a sequence of breakpoints, suffices to know the state. Decoupling the two improves throughput and structure: the application resembles several small computers collaborating rather than a large main loop, which can make it more comprehensible and separate concerns.

The servlet model is the structural example: the container partially manages concurrency, servlets execute asynchronously on each request, the programmer does not manage all incoming requests, and each execution lives "in its own little world". The caveat is immediate: the container's decoupling is "far less than perfect", and the programmer must remain very attentive. The structural benefits remain, but they do not dispense with understanding.

Three non-structural motives are then given:

1. **Information aggregator**: a single-threaded program queries sites one after another; it must finish in under 24 h; as sites are added, it exceeds the deadline; time is spent waiting for I/O on sockets; multithreading makes it possible to hit several sites at once.
2. **Responsiveness**: a system handles one user at a time, one second per user; correct for a few users, but the queue grows; nobody wants to wait behind 150 others.
3. **Computational parallelism**: large datasets yield a complete solution only after all are processed; they can be spread across several machines.

The chapter treats them as three examples of "concurrency", whereas they call for different models: I/O-bound and latency, responsiveness by request decoupling, data parallelism. This lack of differentiation is a clue to the deliberately introductory level.

### 13.2 Myths and Misconceptions (p. 179-180)

| Myth | Correction | Page |
|---|---|---|
| Concurrency always improves performance | Sometimes only, when there is a lot of wait time shareable between threads or processors; neither situation is trivial | 179 |
| Design does not change when writing concurrent code | The design of a concurrent algorithm can be remarkably different; the what/when decoupling has a major structural effect | 179 |
| Understanding concurrency is unnecessary with a Web or EJB container | One must know what the container does and guard against concurrent update and deadlock | 179 |

Four more balanced "sound bites" follow: concurrency has a cost in performance and code; correct concurrency is complex even for simple problems; concurrency bugs are generally not reproducible, hence often ignored as one-offs although they are real defects; concurrency often requires a fundamental change of design strategy (p. 179-180).

> "Concurrency bugs aren't usually repeatable, so they are often ignored as one-offs" (p. 180)

It is the sentence that justifies the rest of the chapter: the problem is not only technical, it is **epistemic**. A defect one cannot reproduce is a defect one does not learn from.

### 13.3 Challenges (p. 180)

The textbook case fits in three lines:

```java
public class X {
  private int lastIdUsed;
  public int getNextId() {
    return ++lastIdUsed;
  }
}
```

Two threads share one instance, `lastIdUsed` is 42, both call `getNextId()`. Three outcomes are possible: 43/44 with 44, 44/43 with 44, and 43/43 with 43. The third is the surprising one: the two threads step on each other, and the increment is lost.

The chapter explains why: there are many possible execution paths through **a single line** of Java, and some produce an incorrect result. The exact number depends on what the JIT does with the bytecode and what the Java Memory Model considers atomic. A quick answer, at bytecode level, gives 12,870 paths for two threads in `getNextId`; with a `long` instead of an `int`, 2,704,156 (p. 180). Most are valid; the problem is the minority that is not.

The figure is cited without derivation, with reference to "Possible Paths of Execution" (p. 321) and "Digging Deeper" (p. 323): it is the first sign that the technical demonstrations live in appendix A. The immediate lesson, for its part, is self-sufficient: `++` is not atomic, and the probability of a faulty interleaving is not proportional to the simplicity of the code.

### 13.4 Concurrency Defense Principles (p. 180-182)

Four principles, each with its concrete gesture and its targeted risk.

**SRP.** A method, a class, a component must have a single reason to change; concurrency is a sufficient reason in itself, so it deserves to be separated. Three arguments: concurrency code has its own life cycle (development, change, tuning); its challenges are different and often harder; the number of ways it can fail is already enough without the burden of the surrounding application code. Recommendation: "Keep your concurrency-related code separate from other code." (p. 181).

**Limit the scope of data.** Two threads modifying the same field of a shared object interfere. The solution is `synchronized` around a critical section, but the **number** of these must be restricted: the more places where shared data is updated, the more chance of forgetting one — which breaks all code that modifies that data —, the more duplicated effort to keep everything in check (DRY violation), and the harder it is to locate already hard-to-find failures. Recommendation: severe encapsulation, tightly limited access to shareable data.

**Copy the data.** Avoid sharing rather than protect it: copy objects and process them read-only, or copy per thread, collect results, merge in single-thread. The creation cost objection is handled pragmatically: one must experiment; if copies avoid synchronization, the savings from the intrinsic lock should probably offset creation and GC (p. 182). It is an empirical bet, not a theorem.

**Thread independence.** Write each thread as if it were alone in the world, with data from a non-shared source stored in local variables. The example is `HttpServlet`: `doGet` and `doPost` receive everything as parameters, each servlet acts as its own machine, and as long as it uses only locals, it cannot cause a synchronization problem. The caveat is realistic: most applications end up sharing resources, at least database connections. Recommendation: partition data into independent subsets, processed by independent threads, possibly on different processors.

### 13.5 Know Your Library (p. 182-183)

Java 5 brings four pieces of advice: use the provided thread-safe collections; use the `Executor` framework for independent tasks; prefer non-blocking solutions when possible; remember that several library classes are **not** thread-safe.

Thread-safe collections come from Doug Lea (`[Lea99]`), whose work joined the JDK in `java.util.concurrent`. They are safe and performant; `ConcurrentHashMap` behaves better than `HashMap` in almost all situations, allows simultaneous reads and writes, and offers methods for composite operations that would not be thread-safe otherwise. If Java 5 is the deployment environment, one must start with `ConcurrentHashMap`.

The chapter then cites three classes, whose presentation is blurred by extraction (the definitions overlap): `ReentrantLock`, a lock that can be acquired in one method and released in another; `Semaphore`, the classic semaphore, a lock with a counter; `CountDownLatch`, a lock that waits for a number of events before releasing all waiting threads, which gives them a fair chance to start together.

Recommendation: know `java.util.concurrent`, `java.util.concurrent.atomic`, `java.util.concurrent.locks`. The chapter says nothing of pool sizes, the choice between lock and atomic primitive, nor the real cost of structures; it refers to the library as to a toolbox whose contents must be known before tinkering.

### 13.6 Know Your Execution Models (p. 183-185)

Five definitions precede the models, also battered by layout:

- **Bound resource**: resource of fixed size or number (database connections, fixed-size read/write buffers).
- **Mutual exclusion**: only one thread accesses the shared data or resource at a time.
- **Starvation**: a thread or group is prevented from progressing for a very long time, or forever — for example if fast threads always go first.
- **Deadlock**: two or more threads wait for each other; each holds a resource the other demands.
- **Livelock**: threads in lockstep, each trying to advance but finding the other "in the way"; by resonance, they retry without progressing.

| Model | Pattern | Main risk |
|---|---|---|
| **Producer-Consumer** | producers deposit work in a bounded queue; consumers take it out; the queue is the bounded resource; non-empty and non-full signals | producers blocked for lack of space, consumers blocked for lack of an item; deadlock if signaling is incorrect |
| **Readers-Writers** | resource mostly read, sometimes updated; must balance throughput, correctness and starvation | writer starvation if readers are continuous; throughput drop if writers are priority; stale information |
| **Dining Philosophers** | N threads around a table, N resources; each needs two neighboring resources | deadlock, livelock, degradation of throughput and efficiency |

The producer-consumer model is described precisely: the queue is the bounded resource, producers wait for space, consumers wait for an item, and coordination goes through mutual signals. The chapter provides no `ThreadSafeQueue` class: the safe queue it speaks of is this bounded queue (p. 184), and the concrete tooling is that of `java.util.concurrent` (p. 182-183). The readers-writers model is presented as a trade-off: the simple strategy — the writer waits until there are no more readers — starves writers if readers never stop; giving priority to writers degrades throughput. The philosophers model is the generic version of resource competition in enterprise applications.

The chapter asserts that most problems encountered will be a variation of these three, and recommends studying them and reimplementing them oneself. The assertion is strong and slightly contradicted by the chapter itself: the `getNextId` case of p. 180 is **none** of the three models — it is a data race, not resource coordination. The three models cover contention; they do not cover memory visibility or atomicity, which are yet the heart of "Challenges".

### 13.7 Beware Dependencies Between Synchronized Methods (p. 185)

`synchronized` protects an individual method. If several synchronized methods coexist on the same shared class, the system can be incorrect: each method is atomic, but the **sequence** of calls is not. Two threads can interleave between the first and second call and see an intermediate state.

Recommendation: "Avoid using more than one method on a shared object." (p. 185). When that is not possible, three remedies: **Client-Based Locking**, where the client locks the server before the first call and ensures the scope of the lock covers the last call; **Server-Based Locking**, where the server exposes a method that locks, calls all internal methods, then unlocks; the **Adapted Server**, an intermediary that performs the locking, when the original server cannot be modified. The first remedy moves the locking protocol to the client, hence leaks encapsulation; the second is the cleanest but bloats the interface; the third is a special case of the second. The chapter does not discuss this trade-off, it lists.

### 13.8 Keep Synchronized Sections Small (p. 185)

The `synchronized` keyword introduces a lock; all sections guarded by the same lock guarantee that only one thread moves through them at a time. Locks are expensive: they create delays and add overhead. One must therefore not pepper the code with them. But critical sections must be guarded — a critical section being any section that must be protected from simultaneous use for the program to be correct. Good design minimizes the **number** of critical sections.

The chapter then targets a symmetrical naive error: some programmers widen their critical sections to "simplify". This is the opposite of the goal: extending synchronization beyond the minimal critical section increases contention and degrades performance (p. 185).

There is an unresolved tension with the previous section: fewer synchronized methods and smaller sections push in opposite directions as soon as a composite operation must be atomic. The resolution is deferred to "Increasing Throughput" (p. 333), in appendix A.

### 13.9 Writing Correct Shut-Down Code Is Hard (p. 186)

A system intended to stay alive is not a system that shuts down cleanly. Graceful shutdown is difficult; common problems are deadlocks with threads waiting for a signal that will never come.

Two scenarios:

1. A parent creates several children and waits for all of them to finish before releasing its resources. If a child is deadlocked, the parent waits indefinitely and the system never stops.
2. A system receives the order to stop; the parent asks the children to give up and finish. If two children formed a producer/consumer pair, the producer can receive the signal and stop quickly; the consumer, which was waiting for a message from the producer, remains blocked and cannot receive the stop signal; the parent never finishes.

The chapter draws an expectation from it, not a technique: one will have to spend a lot of time making shutdown work. Recommendation: "Think about shut-down early and get it working early." (p. 186), and re-read existing algorithms, because it is probably harder than one thinks. No shutdown pattern (poison pill, cooperative interruption, timeout, `shutdown` state) is given here; on deadlock, the chapter refers to appendix A (p. 335).

### 13.10 Testing Threaded Code (p. 186-190)

The framing is honest: proving correctness is impractical; testing does not guarantee correctness; a good test minimizes risk. True in single-thread, and markedly more complex from two threads and shared data onward.

The main recommendation is a **test policy**, not a technique: write tests that have the potential to expose problems, run them frequently, with different programmatic and system configurations, and under load; if a test fails, track the failure down; never ignore it because it passes on the next run (p. 186). Seven finer recommendations follow: treat sporadic failures as candidate threading bugs; get non-threaded code working first; make threaded code pluggable; make it tunable; run with more threads than processors; run on different platforms; instrument to force failures.

#### Treat Spurious Failures as Candidate Threading Issues (p. 187)

Threaded code fails in a way that "simply cannot fail". Most developers have no intuition for thread interaction — "authors included" — and symptoms may appear once in a thousand or a million. Reproduction attempts are frustrating, which leads to classifying the failure as cosmic ray, hardware glitch or one-off. The instruction reverses the burden of proof: "It is best to assume that one-offs do not exist." (p. 187). The more one ignores these one-offs, the more one builds code on a potentially faulty approach.

#### Get Your Nonthreaded Code Working First (p. 187)

A useful piece of evidence: make the code work outside threads. This generally means POJOs called by threads, unaware of threading, hence testable outside the threaded environment. The more the system fits in such POJOs, the better. Recommendation: do not chase a threading bug and an ordinary bug at the same time.

#### Make Your Threaded Code Pluggable (p. 187)

Being able to run in several configurations: one thread, several, variable at runtime; interaction with real or test double; fast, slow, variable test doubles; tests configured for N iterations. It is the concurrency version of dependency injection: configuration is a parameter, not a constant.

#### Make Your Threaded Code Tunable (p. 187-188)

Finding the right balance of threads requires trial and error. One must measure performance early under different configurations, make it easy to adjust the number of threads, consider changing it at runtime, and possibly self-tuning according to throughput and system usage. No sizing algorithm is given.

#### Run with More Threads Than Processors (p. 188)

Problems appear during task switches. To encourage *task swapping*, more threads than processors or cores are needed: the more frequent the switches, the more chances to encounter a missing critical section or a deadlock. It is a **probabilistic detection** strategy, not a proof; the chapter does not discuss oversubscription as a production performance problem.

#### Run on Different Platforms (p. 188)

A dated account: in 2007, a concurrency programming course is developed under OS X and presented under Windows XP in a VM. The tests supposed to demonstrate failure conditions failed less often under XP than under OS X, although the tested code was known to be incorrect. Threading policies differ across OSes. Note 16 adds that the Java model does not guarantee preemptive threading, even if modern OSes provide it "for free". Recommendation: run on all target platforms, early and often.

#### Instrument Your Code to Try and Force Failures (p. 188-190)

Concurrency defects hide: simple tests do not expose them, and they may appear only once per hours, days or weeks. The reason is combinatorial: out of the thousands of possible paths through a vulnerable section, very few fail; the probability of taking a faulty path is therefore extremely low.

To increase the chances, one instruments the code in order to change the execution order, via `Object.wait()`, `Object.sleep()`, `Object.yield()` and `Object.priority()`. Two options: manually, or automated.

**Hand-Coded** (p. 189). One inserts the calls oneself. The example is `nextUrlOrNull()`: after `urlGenerator.next()`, one adds `Thread.yield(); // inserted for testing.` The comment is important: if the code breaks, it is not because of the `yield`, it is because it was already broken and the `yield` made the fault visible. Problems are numerous: where to place the call, which call to choose, the slowdown in production, and above all the "shotgun" approach — one may or may not find a defect, the odds are not on one's side. Hence the need for test-only instrumentation and varied configurations; splitting the system into threading-unaware POJOs and threading-controlling classes facilitates placement, and makes it possible to multiply "test jigs" that invoke the POJOs under different `sleep`, `yield`, etc. regimes.

**Automated** (p. 189-190). One can instrument via AOP, CGLIB or ASM. The example is a `ThreadJigglePoint` class with an empty `jiggle()` method, called at several places:

```java
ThreadJigglePoint.jiggle();
String url = urlGenerator.next();
ThreadJigglePoint.jiggle();
updateHasNext();
ThreadJigglePoint.jiggle();
```

An aspect randomly chooses between doing nothing, sleeping or yielding. Or the class has two implementations: a no-op version in production, a version that draws a random number and chooses between sleep, yield and direct passage. A thousand runs with jiggling can flush out defects; if the tests pass, one can at least say one has shown diligence. The chapter judges the tool simplistic but reasonable, and cites IBM's ConTest as a more sophisticated version. The formula that summarizes: "The point is to jiggle the code so that threads run in different orderings at different times." (p. 190). The source contains a typo (`ThreadJiglePoint`): a printing artifact.

### 13.11 Conclusion and bibliography (p. 190-191)

Concurrent code is hard to write correctly; code that is simple to follow becomes nightmarish with several threads and shared data. One must therefore write cleanly, rigorously, on pain of subtle and infrequent failures.

The program of the conclusion comes down to five gestures. **SRP first**: split the system into POJOs separating threading-aware code from threading-unaware code, and test the thread-aware code alone, hence small and focused. **Know the sources**: several threads on shared data or on a common pool, with special attention to boundary cases — clean shutdown, end of loop iteration. **Know the library and the fundamental algorithms**, and see how available features support similar problems. **Lock correctly**: find the regions that must be, do not lock the rest, avoid calling a locked section from another, keep few shared objects and a narrow scope, and change the design of shared objects to accommodate clients rather than forcing clients to manage shared state. **Wait and instrument**: problems that do not appear early are classified as one-offs and occur under load; one must test in many configurations and platforms, repeatedly, and instrument early, manually or automatically, to run threaded code as long as possible before production.

Bibliography: `[Lea99]` (Doug Lea, *Concurrent Programming in Java*, 2nd ed., 1999), `[PPP]` (Martin, 2002), `[PRAG]` (Hunt and Thomas, 2000).

### 13.12 What the chapter claims, what it admits, and the reference to appendix A

**What it claims.** Concurrency is a decoupling, not an automatic accelerator. It requires separating concurrent code from the rest (SRP), reducing and encapsulating shared data, preferring copies and thread independence, knowing the library and three execution models, avoiding dependencies between synchronized methods, keeping critical sections small, treating shutdown as a first-class problem, and testing by jiggling across several configurations.

**What it admits it does not solve.** It opens with the admission that the thing is very difficult, calls the subject a whole-book topic, concedes that correct concurrency is complex even for simple problems, that bugs are not reproducible, that testing guarantees nothing and that shutdown will take longer than expected. It provides neither proof, nor complete algorithm, nor test metric. The chapter is explicitly an **overview**.

**Why appendix A.** The removed demonstrations are all technical and localized:

| Reference from the chapter | Page |
|---|---|
| "Client/Server Example" | 317 |
| "Possible Paths of Execution" (the 12,870 paths) | 321 |
| "Digging Deeper" (the 43/43 result) | 323 |
| "Dependencies Between Methods Can Break Concurrent Code" | 329 |
| "Increasing Throughput" (size of critical sections) | 333 |
| "Deadlock" | 335 |

The reference is therefore not a comfort reference: it carries the **derivations** (combinatorics of interleavings), the **complete examples** (client/server), and the **solutions** to the tensions the chapter leaves open (dependencies between methods, throughput/contention trade-off, deadlock). A reader who has only this chapter has a map; whoever wants the territory must go to p. 317 and following — outside this source.

---

## What the chapters do not say

**Systems.** No metric, no threshold, no cost. The three figures are absent from the source: one can verify neither the geometry of the `main`/application barrier, nor the stacking of decorators. The chapter asserts that an omniscient `main` is preferable to scattered wiring, but says nothing of its size, testability, nor when it becomes a god module. DI is presented through its gains; its costs — wiring errors at runtime, indirection, IDE navigation, life cycles — are not weighed. The "80–90 percent" of AspectJ is unsourced. BDUF is condemned by a psychological and cognitive argument, never by a measurement. "Demonstrable value" is not operationalized. The DSL is illustrated by no constructed example, and the internal/external DSL distinction is not made. Finally, "systems" here designates the application architecture: despite the urban metaphor, nothing is said of operation, deployment, supervision, operational security or distributed systems.

**Emergence.** The four rules are ordered, but no arbitration procedure is given for real conflicts: duplication can make a test more readable, a tiny class can improve expression, a slow test can hinder rule 1. Chapter 9 explicitly tolerated a dual standard (performance sacrificed, cleanliness not); chapter 12 does not take up this nuance and seems to treat duplication as a uniform evil. Duplication is defined by example, not by criterion: duplication of text, knowledge, structure? No tool, no threshold. Expressiveness is not measurable and the chapter accepts it. "Minimal classes and methods" reintroduces a counting that chapter 10 refused. TEMPLATE METHOD introduces inheritance without discussing the corresponding coupling. Finally, all examples are tiny: no application of the four rules to a legacy codebase, where rule 1 precisely presupposes a test suite that does not exist.

**Concurrency.** No performance figures, no pool sizing, no lock/atomic comparison, no memory model (happens-before, `volatile`, final) — all of this is deferred to appendix A. No alternative to native threads: no actors, no STM, no structured concurrency, no reactive programming. Testing is probabilistic: no statistical stopping criterion, no interleaving coverage, no bound on residual risk. "More threads than processors" is presented as a means of detection, without discussing oversubscription in production. Platform differences rest on a 2007 anecdote (OS X vs XP in VM). The three execution models are presented as covering the essentials, whereas the race on `lastIdUsed` is none of them. Finally, distributed concurrency is evoked by the aggregator example, but the chapter remains entirely intra-process: nothing on clocks, partitions, consistency across machines.

**Together.** The three chapters do not cite one another. The same operation — separating what changes for different reasons — is called "separation of concerns" (ch. 11), "SRP / cohesion" (ch. 12) and separation of concurrency code (ch. 13), without the link being made. No example crosses the three scales: one never sees a system whose POJO architecture, emergent design and concurrent code are shown together. The arguments remain plausibilities of experience, analogies (city, hotel, road) and narratives (EJB2, 2007 course), never measurements. It is consistent with the book's genre, but one must know it before drawing quantified decision rules from it.

## Agent reading

**The most profitable test of chapter 11: is the domain testable without a container?** If instantiating a business object requires a `main`, a container, a database or an XML file, the architecture is invasive. An audit can verify it mechanically: look for framework imports in the domain (`javax.ejb`, `org.springframework`, `javax.persistence`), `new` calls to concrete implementations in business classes, lazy singletons, JNDI `lookup`s. The remedy is a **composition root**: all wiring in `main` or in a dedicated module, the domain knowing only interfaces.

**Choose an AOP mechanism by its leakage cost, not by its power.** JDK proxy to wrap a simple interface; Spring/JBoss AOP for most cases, with POJOs; AspectJ when system-wide pointcuts are needed and the team accepts the tooling. Do not write an `InvocationHandler` by hand: the chapter shows it precisely to discourage it. The criterion of note 11 — specifying systemic behavior concisely and modularly — is a good review test: if the declaration fits in one line, it is AOP; if it fits in fifty lines of reflection, it is a proxy.

**Do not confuse "decoupled" with "without dependencies".** DI moves dependencies, it does not remove them. An agent inspecting a project must look at the **direction** of the arrows (domain → abstractions, `main` → implementations), not the absence of `new`. And it must check configuration: a wiring error is no longer visible at compile time.

**For chapter 12, apply the rules in order, as a review checklist.** First: does the suite pass? If not, stop, nothing else makes sense. Then: is there duplication of knowledge? Then: do the name and size express the intention? Finally only: are there too many classes? An agent that reverses the order — split first, test afterwards — produces exactly the failure the chapter describes.

**Detect semantic duplication, not textual duplication.** The `isEmpty`/`size` test gives the question: can one of the two definitions be expressed from the other? If so, there is duplication of knowledge even without identical lines. An agent can look for possible derivations (`return 0 == size()`), repeated three-line blocks (`dispose/gc/reassign`), and algorithms that differ by only one step (`TEMPLATE METHOD`). Be careful not to factor a coincidence: two identical blocks that will change for different reasons must remain separate — a criterion the chapter does not give explicitly.

**Use "minimal classes and methods" as a brake, never as an objective.** Refuse an interface per class, refuse the dogmatic separation of data/behavior, and be wary of a split that produces more parts than the problem has concepts. The hierarchy is explicit: tests > absence of duplication > expressiveness > count.

**For concurrency, the audit order is imposed by the chapter.** 1) Locate shared mutable state — it is the real source. 2) Count critical sections and check that each access is covered. 3) Check **sequences**: two synchronized methods on the same object do not make the sequence atomic. 4) Check composite operations on thread-safe collections: `ConcurrentHashMap` protects each operation, not `get` then `put`. 5) Check shutdown: who waits for which signal, and what happens if the producer dies before the consumer? 6) Test with more threads than cores, on target platforms, with jiggling.

**The reflex to forbid: widening locks.** Faced with a race, an agent may be tempted to add `synchronized` everywhere or widen critical sections. The chapter says the opposite: locks cost, large sections increase contention, and multiplying synchronized methods creates dependencies. The right gesture is to **reduce sharing** (copies, local data, partitioning), not to widen protection.

**What an agent can conclude, and what it cannot.** It can establish: the construction/use separation, the POJO purity of the domain, the presence of invasive AOP mechanisms, the order of the four rules, the points of state sharing, the size of critical sections, the existence of a shutdown path. It cannot conclude: that the code is thread-safe (testing proves nothing), that it handles the load (no measurement), that it is free of deadlock (no analysis given), nor that the architecture will evolve without cost. References p. 317-335 leave this file: they are treated in `09-appendices.md`. A report citing them must refer to appendix A, not to this document.

| Verification | Signal in the code | Reference |
|---|---|---|
| Isolated construction | `new` of implementations in the domain, `lookup`, lazy singleton | p. 154-157 |
| POJO domain | framework imports in business classes | p. 163-166 |
| Non-invasive AOP | hand-written proxy, declarative XML/annotations | p. 161-166 |
| Tests first | suite absent or red, refactoring without a net | p. 172 |
| Duplication | two definitions of the same knowledge, repeated blocks | p. 173-175 |
| Class count | interface per class, dogmatic data/behavior separation | p. 176 |
| Shared state | mutable fields accessible to several threads | p. 181-182 |
| Critical sections | broad lock, several synchronized methods | p. 185 |
| Shutdown and testing | signal wait without timeout, no jiggling or varied configuration | p. 186-190 |

**The blind spot to point out.** These three chapters give heuristics of judgment, not a dashboard. An audit based on them can say where to look and in what order; it cannot produce coverage rates, safety guarantees or performance forecasts. Any quantified conclusion must come from a measurement external to the book — and any statement about appendix A must be verified in appendix A.
