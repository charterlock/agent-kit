# Chapters 26 to 34 — Details and cases (p. 219-292)

The first half of the book draws the rule and the boundaries. This half applies the rule to everything that is **not** the architecture: the entry point, services, tests, firmware, the database, the web, frameworks. The movement is each time the same: take an element that the industry believes to be structuring, show that it is a **mechanism**, and push it back into the outer circles. Chapter 33 synthesizes on a complete case; chapter 34 examines what the rule becomes once translated into packages.

Two chapters out of nine are not by Robert Martin, and that changes the tone: chapter 29, **Clean Embedded Architecture**, is signed by **James Grenning** (p. 237) and applies the principles to firmware with the authority of an embedded engineer; chapter 34, **The Missing Chapter**, is signed by **Simon Brown** (p. 275). Brown approves of SOLID, REP, CCP and CRP, but draws a different conclusion on code organization — and proposes a definition of **component** that is not Martin's (p. 284-285). It is the only true internal divergence in the book.

A common thread: none of these chapters says that services, databases, the web or frameworks must be ignored. All say they must be **used without letting them define the structure**. The difference between a detail and an architecture is not technical importance; it is the direction of dependencies. Figures are not reproduced in the extraction; descriptions come from the text.

---

## 1. The Main Component — "the ultimate detail" (p. 219-223)

> "The Main component is the ultimate detail—the lowest-level policy." (p. 219)

The paradox is apparent: `Main` is both the most **concrete** point of the system and the one with the most **power**. It creates the factories, strategies and global facilities, then hands over to the abstract high-level portions. Nothing, "other than the operating system" (p. 219), depends on it. It is therefore a component of the lowest layer in the sense of policy, yet located in the outermost circle.

### What `Main` does, and what it does not do

| `Main` does | `Main` does not |
|---|---|
| create factories, strategies, global objects | contain business rules |
| receive injection from the DI container, then distribute dependencies **without** the container (p. 219-220) | let the container invade business objects |
| load configuration, strings, concrete parameters (p. 220-221) | let these strings rise into the core |
| start the flow and interpret raw inputs (p. 221-222) | implement use cases |
| exist in several copies, one per configuration (p. 223) | be unique |

The example of *Hunt the Wumpus* (p. 220-223) is instructive because it is deliberately dirty. `Main` loads the string arrays (`environments`, `shapes`, `cavernTypes`, `adornments`) that the body of the program must not know. It calls `HtwFactory.makeGame("htw.game.HuntTheWumpusFacade", new Main())`: the class name is passed **as a string** because that class is even dirtier than `Main`, which avoids recompiling and redeploying `Main` when it changes (p. 221). It creates the input stream, holds the main loop, translates `e`, `w`, `n`, `s`, `r`, `sw`… into commands, then delegates all processing to the higher-level components (p. 221-222). It also builds the map (p. 222-223).

### The conclusion: a plugin, not a tier

`Main` is "a plugin to the application—a plugin that sets up the initial conditions and configurations" (p. 223). Practical consequence: there can be **several** `Main` components, one for Dev, one for Test, one for Production, one per country, jurisdiction or client. The configuration problem ceases to be an architecture problem: it becomes a problem of choosing a plugin behind a boundary (p. 223).

**Agent reading**: in a repository, `main`, `bootstrap`, `App`, `Program` or `cmd/` are free zones. Concrete code, environment reads and wiring can go there. No business rule can go there, nor can a domain module be made to depend on this entry point. The cleanliness test is simple: deleting `Main` must not break any business-rule test.

---

## 2. Services: Great and Small (p. 224-232)

### 2.1 Service architecture is not an architecture

> "The architecture of a system is defined by boundaries that separate high-level policy from low-level detail and follow the Dependency Rule." (p. 224-225)

Martin attacks head-on the idea that "doing services" is an architecture: "This is patently untrue" (p. 224). Services that merely separate application behaviors are "little more than expensive function calls" (p. 225) and have no architectural significance. He immediately concedes that not all services need to be significant: separating functionality across processes and platforms has real benefits, whether or not the dependency rule is respected. Simply, these benefits do not define an architecture. The analogy is that of function calls in a monolith: services are "just function calls across process and/or platform boundaries" (p. 225); some count, others do not.

### 2.2 The two promises and their grain of truth

| Promise | What the book answers | Page |
|---|---|---|
| Strong decoupling | decoupled at the level of variables, but **strongly coupled by shared data** and common resources | 225-226 |
| Better-defined interfaces | no more formal, rigorous or better-defined than function interfaces | 226 |
| Independent development and deployment | coordination is needed as soon as data or behavior coupling exists | 226 |
| Scalability through the number of services | monoliths and component-based architectures also scale; history shows it | 226 |
| Absence of cross-cutting concerns | a feature like kitten delivery crosses **all** services | 227-228 |

The most operational point is coupling through data: adding a field to a shared record forces every service that uses it to change, and all must agree on its interpretation (p. 225-226). The "well-defined" interface protects against nothing: it is of the same order as a function signature.

### 2.3 The kitten problem

The textbook case (p. 226-228): a taxi aggregator split into `TaxiUI`, `TaxiFinder`, `TaxiSuppliers`, `TaxiSelector`, `TaxiDispatcher`. Marketing announces kitten delivery: a nearby taxi picks up the kitten at a collection point and delivers it. Some drivers are allergic; a vehicle that has carried a kitten in the last three days must not be offered to an allergic client. How many services change? "**All of them**" (p. 228). Development and deployment must be tightly coordinated: the services are coupled.

This is the problem of **cross-cutting concerns**. It is not specific to services: any functional decomposition is vulnerable to it. But splitting into services makes it more visible and more costly, because it adds deployment coordination to code coordination.

### 2.4 The object answer, then the component answer

With SOLID, one would have created polymorphically extensible classes (p. 228). The classes correspond to the services, but dependencies follow the rule; the common logic remains in base classes, and the parts specific to **rides** and to **kittens** become two components that override those bases via Template Method or Strategy. Factories are under the control of the UI. Only `TaxiUI` must change; a new `.jar`, `.gem` or `.dll` is added and loaded at runtime (p. 228-229).

And the same can be done **inside** a service: a service does not need to be a little monolith. It is designed with SOLID and a component structure; a new feature is one more file on the load path, which respects the Open-Closed Principle (p. 229-230).

### 2.5 Where boundaries fall

The central sentence of the chapter:

> "Architectural boundaries do not fall between services. Rather, those boundaries run through the services, dividing them into components." (p. 231)

In other words, a service can be a single component surrounded by a boundary, or several components separated by boundaries; in rare cases, client and service are so coupled that the whole has no architectural significance (p. 231-232). The footnote is a field warning: the number of microservices will be roughly equal to the number of programmers (p. 232), and the rarity of insignificant cases is belied by experience (p. 232, n. 2).

**Agent reading**: a service is not a unit of architecture, it is a unit of **deployment and communication**. The question to ask is never "how many services?" but "where are the boundaries separating policy from detail, and do dependencies cross them in the right direction?".

---

## 3. The Test Boundary (p. 233-236)

> "The tests are part of the system." (p. 233)

Martin starts with the ordinary confusion: are tests inside the system or outside it? unit or integration? acceptance, functional, Cucumber, TDD, BDD, component? He refuses the debate: "From an architectural point of view, all tests are the same" (p. 234). A tiny TDD test and a large FitNesse or Cucumber test are architecturally equivalent.

### Tests as a component

| Property | Consequence |
|---|---|
| They follow the dependency rule | they always depend inward, from the tested code (p. 234) |
| They form the outermost circle | nothing in the system depends on them (p. 234) |
| They are independently deployable | most often on a test system, not in production (p. 234) |
| They are the most isolated component | useless to operation; no user depends on them (p. 234) |
| They serve development, not operation | and yet they are full-fledged components (p. 234) |

The formula to remember: "they represent the model that all other system components should follow" (p. 234). A component that depends inward, that nobody knows, and that can be deployed alone: that is the definition of a good external component.

### Design for testability

The catastrophic view consists in believing that tests are outside the design (p. 234). Poorly integrated tests are fragile and make the system rigid. The mechanism is coupling: a test strongly coupled to the system must change with it, and a trivial change can break hundreds or thousands of tests — the **Fragile Tests Problem** (p. 234).

The example is a suite that verifies business rules through the graphical interface: it connects, navigates the pages, then checks. Any modification to the login page or navigation breaks a considerable number of tests (p. 234-235). Perverse effect: developers resist legitimate changes because they know they will trigger an avalanche of failures. The fragile test does not protect the system; it freezes it.

> "Don't depend on volatile things." (p. 235)

This is the first rule of design, not only of testing. GUIs are volatile; a suite that goes through the GUI **must** be fragile. The system and the tests must therefore be designed so that business rules are tested without a GUI.

### The testing API

The solution is an API dedicated to tests, endowed with "superpowers": bypassing security constraints, avoiding costly resources (databases), forcing the system into a testable state (p. 235). This API is a superset of the **interactors** and **interface adapters** used by the UI.

Its purpose is not only to detach tests from the UI, but to decouple the **structure of the tests** from the **structure of the application** (p. 235). This is **structural coupling**, "one of the strongest, and most insidious, forms of test coupling" (p. 235): one test class per production class, one test method per production method. The slightest structural change breaks the suite.

The testing API hides the structure. It allows two separate evolutions: production code is refactored without breaking tests, tests are refactored without touching the code. This separation is necessary because tests become over time increasingly **concrete and specific**, while production code becomes increasingly **abstract and general** (p. 236). Structural coupling prevents this double maturation.

**Security**: the superpowers of the testing API would be dangerous in production; if that is a concern, the API and the dangerous parts live in a separate component, independently deployable (p. 236).

---

## 4. Clean Embedded Architecture (p. 237-253) — by James Grenning

The chapter opens with a quote from Doug Schmidt: "Although software does not wear out, firmware and hardware become obsolete, thereby requiring software modifications" (p. 237). Grenning draws from it a sentence that holds for the whole book:

> software can be "destroyed from within by unmanaged dependencies on firmware and hardware" (p. 238).

### 4.1 Firmware is a detail

The common definitions — firmware = code in ROM, EPROM or flash; program burned onto a device — are false or obsolete for Grenning. Firmware is not defined by where it is stored, but by **what it depends on** and by the difficulty of changing it when hardware evolves (p. 238). Hardware evolves: embedded code must be structured accordingly.

The practical thesis: "what we really need is less firmware and more software" (p. 238). And firmware is not only the business of embedded developers: a non-embedded developer writes firmware when they bury SQL in their code, when they spread platform dependencies, when an Android developer does not separate business logic from the Android API (p. 238).

Two textbook examples (p. 239):

- a communications subsystem moving from TDM to VoIP, whose entangled legacy code served as the **specification** for the new product: the implementation did not separate the call technology from the business logic, the whole product had become firmware;
- a message processor that knows the format, parses and dispatches — but lives in the same file as the UART controller code. The message processor is polluted by hardware details: "The message processor is denied the opportunity to become software" (p. 239).

### 4.2 The App-titude test

Grenning takes up Kent Beck's three activities (p. 240):

1. "First make it work." — without that, the business is dead.
2. "Then make it right." — refactor so that others understand and can evolve it.
3. "Then make it fast." — for the **necessary** performance, not for systematic micro-optimization.

The embedded code he observes often stops at step 1, with an obsession with step 3 added as micro-optimizations everywhere (p. 240). The **App-titude test** is the test passed by a programmer who is content to make the application work: they pass it, but that says nothing about the quality of the architecture.

The demonstration is a single file mixing `ISR(TIMER1_vect)`, `calc_RPM`, `btn_Handler`, `Read_RawData`, `Load_FLASH_Setup`, `bytes2float`, `Sensor_init`… (p. 240-241). Grenning groups them by concern: domain logic, hardware initialization, button reaction, A/D reading, persistent storage. And he spots a function that does not do what its name announces: `Sensor_init` (p. 241). The file, and the file structure, imply that the only place to test is the embedded target (p. 242).

### 4.3 The target-hardware bottleneck

This is the **target-hardware bottleneck** (p. 242): when code is structured without the principles, one can test only on the target. Yet the target arrives late, has its own defects, and the test cycle becomes the limiting factor. Embedded is special — limited memory, real time, limited IO, sensors — but not to the point that the book's principles do not apply (p. 242).

### 4.4 Layers and the HAL

The separation of hardware from the rest of the system is a given, not a choice (p. 243). The problem starts when hardware knowledge pollutes all the code: mixing software and firmware is an **anti-pattern**; it resists change, makes changes dangerous, requires full regressions for minor modifications (p. 244).

The boundary between software and firmware is called the **hardware abstraction layer** (HAL). It exists for the software above it, and its API must be tailored to **its** needs, not to those of the hardware (p. 245):

| What firmware knows how to do | What the HAL exposes to software |
|---|---|
| store bytes and byte arrays in flash | store and read name/value pairs, without saying where |
| drive a GPIO bit | `Led_TurnOn(5)`, then `Indicate_LowBattery()` |
| manage a storage controller | persistence, whether flash, disk, cloud or central memory |

The movement is that of an abstraction that **climbs**: from the register to the LED, from the LED to "low battery". And layers contain layers: "It is more of a repeating fractal pattern than a limited set of predefined layers" (p. 245). The section title is the requirement: **Don't Reveal Hardware Details to the User of the HAL** (p. 246). A successful HAL provides the seam, or the set of substitution points, that makes off-target testing possible.

### 4.5 The processor and the OS are details

Embedded toolchains add keywords to C, expose global variables for registers, ports, timers, IO bits and interrupt controllers. The code looks like C, "but it is no longer C" (p. 246): it no longer compiles for another processor, sometimes not with another compiler. The `acmetypes.h` example (p. 246-247) shows the trap: including it ties the code to a DSP family. The answer is to go through `stdint.h`, even if it means writing a local `stdint.h` that relies on `acmetypes.h` for the target (p. 247-248).

The `say_hi()` case (p. 248-249) writes directly to `IE`, `SBUF0`, `TI_0`: microcontroller registers, non-standard binary notation, busy waits. "Anything that knows about these registers becomes firmware" (p. 249). These accesses must be confined to a few places, all in firmware, and low-level functions isolated behind a **processor abstraction layer** (PAL). Firmware above the PAL can be tested off-target, hence become "a little less firm" (p. 249).

Same reasoning for the OS: an RTOS or embedded Linux is a detail. A change of vendor, royalties, quality or capabilities must not force rewriting the software. The **operating system abstraction layer** (OSAL) isolates the software (p. 249-250). The choice is presented unambiguously: "modify a bunch of complex existing code, or write new code to a defined interface and behavior?" (p. 250) — he chooses the second. The OSAL also isolates duplication, imposes a common structure (message passing rather than thread-hacked concurrency) and provides off-target and off-OS test points (p. 251).

### 4.6 Interfaces and conditional compilation

Using headers as interface definitions, without exposing implementation structures, constants or typedefs in them: that would be noise, and above all unwanted dependencies (p. 251). The case of `#ifdef BOARD_V2` repeated "several thousand times" — six thousand times in a telecom application (p. 252) — violates DRY. A HAL makes the hardware type invisible; software is then linked to hardware by the linker or by runtime binding, instead of peppering the code with compilation conditions (p. 252).

**Conclusion**: letting all code become firmware is not good for the health of the product; being able to test only on the target is not either; a clean embedded architecture is (p. 252-253).

---

## 5. The Database Is a Detail (p. 255-260)

> "The database is a non-entity—it is a detail that does not rise to the level of an architectural element." (p. 255)

The acknowledged comparison: the relation of the database to the architecture is that of a **doorknob** to the architecture of a house (p. 255). Martin knows the formula is provocative — "these are fighting words" — and immediately states the distinction that makes it defensible: he is not talking about the **data model**. The structure given to data in the application is highly significant. The database, for its part, is software, a utility that gives access to data, a low-level mechanism. A good architect does not let mechanisms pollute the architecture.

### 5.1 The relational model is a technology

Codd defined the relational model in 1970; it has dominated storage since the mid-1980s, rightly so: it is elegant, disciplined, robust (p. 256). But "no matter how brilliant, useful, and mathematically sound a technology is, it is still just a technology. And that means it's a detail" (p. 256). There is nothing architectural about arranging data in rows in tables; use cases must neither know it nor care. Knowledge of the tabular structure is confined to the lowest utility functions, in the outer circles.

Corollary: frameworks that allow circulating rows and tables as objects commit an **architectural error** (p. 256). They couple use cases, business rules and sometimes the UI to the relational structure.

### 5.2 Why databases dominate: disks

The answer fits in one word: "disks" (p. 256). The rotating magnetic disk has been the dominant medium for five decades; it is slow. Reading a byte requires moving the head, waiting for the sector, reading 4 KB into RAM, then indexing: milliseconds, a million times a processor cycle (p. 256-257). Hence indexes, caches, optimized query schemas, and a regular way of representing data so that these mechanisms know what to work on. Hence, in short, a data access management system.

Two families (p. 257):

| Family | Strength | Weakness |
|---|---|---|
| File systems | whole documents, access by name | slow content search |
| Relational DBMS | search by content, associations between records | storing and retrieving opaque documents |

Both organize data on disk for their use, with their indexes, then bring it back into RAM to manipulate it.

### 5.3 What if there were no disk?

The thought experiment (p. 257-258): when all disks have disappeared and data live in RAM, will they be organized in tables queried in SQL? In files and directories? No: in linked lists, trees, hash tables, stacks, queues, with pointers. "Because that's what programmers do" (p. 258). And that is already what one does: read the database, then reorganize in RAM for one's own convenience. It is very unlikely that data are left as tables or files.

The intermediate conclusion: the database is "a big bucket of bits" (p. 258) where data are stored long-term, but it is rarely used in that form. From the architecture's point of view, one should not worry about the form of data on a rotating disk; "we should not acknowledge that the disk exists at all" (p. 258). Performance, for its part, is an architectural concern, but for storage it can be **entirely encapsulated** and separated from business rules (p. 258): being fast is a matter of access mechanisms, not of global architecture.

### 5.4 The anecdote and the real lesson

In the late 1980s, a T1 network management startup stores its data in direct-access files, in trees and linked lists, because content relations are rare (p. 258-259). The marketing director demands a relational DBMS: it is not a technical option, it is a sales argument. A hardware engineer campaigns for the same thing, with the metaphor of the house on a post. Martin fights, loses, and the DBMS is installed. "In the end, they were absolutely right and I was wrong" (p. 259) — not for engineering reasons: clients **expected** a relational database, a checkbox on their shopping list, with no real use (p. 259-260).

The lesson is not "the database is useless". It is that the demand is external, irrational and real. What he should have done: "bolt an RDBMS on the side of the system and provide some narrow and safe data access channel to it", while keeping direct-access files at the core (p. 260). In other words: satisfy the client at the periphery without letting the mechanism enter the kernel.

**Conclusion**: "The data is significant. The database is a detail." (p. 260)

---

## 6. The Web Is a Detail (p. 261-264)

> "The web didn't change anything. Or, at least, it shouldn't have." (p. 261)

The web is the latest in a series of oscillations going back to the 1960s: computing power moves from central servers to terminals, then back. Martin lists the recent episodes with visible weariness: server farms and dumb browsers, applets, dynamic content returned to servers, Web 2.0 and Ajax/JavaScript, then Node bringing JavaScript back to the server — "(Sigh.)" (p. 261-262).

### The endless pendulum

Before the web: client-server; before: central minicomputers and passive terminals; before: mainframes and intelligent green screens, analogous to browsers; before: machine rooms and punched cards (p. 262). "We can't seem to figure out where we want the computer power" (p. 262). On the scale of computing history, the web changed nothing: it is one more oscillation.

This is precisely why the architect must look far ahead: these oscillations are **short-term** matters, to be pushed outside the core of business rules (p. 262).

### The two "marketing genius" stories

- **Company Q** (p. 262-263): personal finance software for the desktop, with a useful GUI. When the web arrived, the new version imitated the appearance and behavior of a browser; clients hated it, and after a few versions the product returned to a desktop GUI. What should have been done **before**: decouple business rules from the UI, "because you never know what the marketing geniuses will do next" (p. 263).

### The thesis

> "The GUI is a detail. The web is a GUI. So the web is a detail." (p. 263)

And the image that governs everything: "The WEB is an IO device" (p. 263). In the 1960s, one learned to write device-independent applications; the motivation has not changed.

### The honest objection, and the boundary that remains

Martin concedes the opposing argument: a web GUI is rich, interaction is "chatty", the browser/application ballet differs from the desktop GUI/application ballet; abstracting this ballet as UNIX abstracted devices seems improbable (p. 263-264).

But another boundary can be abstracted: that of **use cases**. Business logic is a sequence of use cases, each described by its input data, its processing and its output data. At some point in the ballet, the input data are complete; the use case executes; the output data return to the ballet. Each use case can therefore be treated as operating the IO device that is the UI, independently of the device (p. 264).

**Conclusion**: the abstraction is not easy and will require several iterations, but it is possible — and often necessary in a world full of marketing geniuses (p. 264).

---

## 7. Frameworks Are Details (p. 265-268)

> "Frameworks are not architectures—though some try to be." (p. 265)

Martin starts with praise: many frameworks are free, powerful, useful. Then he turns goodwill into structural suspicion: authors offer their work for good reasons, but "they do not have **your** best interests at heart" (p. 265). They cannot: they do not know you, nor your problems. They solve **their** problems, those of their colleagues and friends. The usefulness comes from the overlap between these problems and yours (p. 265-266).

### An asymmetric marriage

The relationship is extraordinarily unbalanced: you commit massively, the author commits to nothing (p. 266). The documentation — written by the author and by other users — advises wrapping your architecture around the framework, deriving from base classes, importing its facilities into your business objects, coupling as tightly as possible. For the author, this coupling is not a risk: they control the framework. For you, it is a one-way commitment.

> "It's a one-directional marriage." (p. 266)

### The risks

| Risk | What it produces | Page |
|---|---|---|
| The framework's architecture is often not clean | it violates the dependency rule and asks you to inherit in the **Entities**, the innermost circle; "once in, that framework isn't coming back out" | 267 |
| Outgrowing the framework | the product grows beyond the framework's facilities, which fight it more and more | 267 |
| Forced evolution | unnecessary version upgrades, used features that disappear or change | 267 |
| A better framework becomes available | one can no longer switch without rewriting | 267 |

The marriage image returns: "The wedding ring is on your finger; and it's going to stay there" (p. 267).

### The solution

> "Don't marry the framework!" (p. 267)

One can **use** the framework, not couple to it. Keep it at a distance, treat it as a detail of the outer circles. If it asks you to derive your business objects from its base classes, refuse: derive **proxies**, and keep those proxies in components that are **plugins** of your business rules. Integration happens in components that plug into the core, following the dependency rule (p. 267).

The Spring example is the most concrete: using Spring for dependency injection is legitimate, but `@autowired` must not be sprinkled through business objects. Business objects must not know Spring. On the other hand, `Main` can know Spring: it is the dirtiest and lowest component of the architecture (p. 267-268).

### Inevitable marriages

Some frameworks must be married: STL in C++, the standard library in Java (p. 268). That is not a reason for it to be unconscious. "It should still be a **decision**": one stays married for the whole life cycle of the application, "for better or for worse, in sickness and in health, for richer, for poorer" (p. 268). Conclusion: date the framework before committing, keep it behind a boundary as long as possible, and perhaps "get the milk without buying the cow" (p. 268).

---

## 8. Case Study: Video Sales (p. 269-274)

The chapter applies the rules to a complete product, deliberately simple: a site that sells videos, inspired by cleancoders.com (p. 269).

### 8.1 The product (p. 269-270)

| Actor | What they do |
|---|---|
| Individual | pays to stream, or more to download and own |
| Company | buys streaming licenses in batches, with volume discounts |
| Author | provides video files, descriptions, exams, problems, solutions, source code and ancillary material |
| Administrator | adds series, adds or removes videos, sets license prices |

### 8.2 Use case analysis

First step: identify actors and use cases (p. 270). The four actors are the four primary **sources of change**, in the sense of the Single Responsibility Principle. Each new feature or modification serves one of them; the system must therefore be partitioned so that a change intended for one actor does not affect the others (p. 271). The list of use cases in the figure is not complete: the book deliberately omits login and logout so as not to double in size (p. 271-272), and the dotted cases in the center (`View Catalog as Viewer`, `View Catalog as Purchaser`) are abstract, inheriting from `View Catalog` (p. 272).

### 8.3 Component architecture

Figure 33.2 distributes **views**, **presenters**, **interactors** and **controllers**, each category split by actor (p. 272). Each component is a potential `.jar` or `.dll`. Two special components, `Catalog View` and `Catalog Presenter`, carry the abstract use case: concrete views and presenters inherit from abstract classes living there (p. 272-273).

Must all these components really be delivered separately? "Yes and no" (p. 273). Martin would certainly split compilation and build that way, to **be able** to produce independent deliverables, but reserves the right to group them: five jars (views, presenters, interactors, controllers, utilities); or views + presenters on one side, the rest on the other; or only two jars (p. 273). Keeping these options open makes it possible to adapt deployment to the way the system changes.

### 8.4 Dependency management

The flow of control goes from right to left: input arrives at the controllers, the interactors process it, the presenters format it, the views display it (p. 274). But most dependency arrows go from left to right: they cross boundaries in a single direction, toward the components of higher policy. **Using** relations (open arrows) follow the flow of control; **inheritance** relations (closed arrows) go against the flow. It is the Open-Closed Principle that keeps dependencies in the right direction and prevents low-level details from rising (p. 274).

**Conclusion**: the diagram carries two dimensions of separation — the actors (SRP) and the dependency rule. The first separates what changes for different **reasons**; the second, what changes at different **paces** (p. 274). Once the code is structured this way, grouping into deliverables is free and revisable.

---

## 9. The Missing Chapter — Simon Brown (p. 275-292)

Brown warns: everything above helps design better components, but "the devil is in the implementation details" and it is very easy to fail at the last hurdle (p. 275). His running case is a book-selling site, with the use case "view the status of one's orders". The language is Java, the principles hold for others.

### 9.1 A disagreement of definition, not of principles

Brown approves "wholeheartedly" of SOLID, REP, CCP, CRP and the essence of the book, but arrives at a slightly different conclusion on code organization (p. 281-282). The divergence is explicit:

| | Martin | Brown |
|---|---|---|
| Definition | "Components are the units of deployment"; in Java, jars (p. 284) | "A grouping of related functionality behind a nice clean interface, which resides inside an execution environment like an application" (p. 285) |
| Consequence | the component is a unit of **deployment** | the component is a **module boundary**; the separate jar is "an orthogonal concern" (p. 285-286) |

This is what makes "package by component" possible in a single source tree and a single jar. Brown does not betray Martin on the dependency rule; he moves its support, from the deployed file to compiled visibility.

### 9.2 Package by layer

The traditional horizontal split: a web layer, a "business logic" layer, a persistence layer. In a **strict** layered architecture, a layer depends only on the layer immediately below. In Java, layers are packages; all arrows point downward (p. 275-276). The typical types: `OrdersController` (web controller), `OrdersService` (business interface), `OrdersServiceImpl`, `OrdersRepository` (access interface), `JdbcOrdersRepository` (p. 276).

Fowler presents this type of split as a good start, and Brown confirms it: it is fast, without much complexity. The problem comes with scale: "having three large buckets of code isn't sufficient", one must modularize further (p. 277). Second, deeper problem: "a layered architecture doesn't scream anything about the business domain" (p. 278). Two applications from very different domains, placed side by side, look strangely alike: web, services, repositories.

### 9.3 Package by feature

A vertical split by feature, business concept or aggregate root (DDD vocabulary): all types go into a single package named after the concept. It is a very simple refactoring from "package by layer", and the top level of the code finally **screams** the domain: one sees that it is about orders, not about web, services and repositories. One also finds more easily all the code to modify when the use case changes (p. 278); but Brown does not validate it for all that: "both are suboptimal" (p. 278), because splitting by feature fixes the scream of the domain, not encapsulation.

### 9.4 Ports and adapters

The "ports and adapters", "hexagonal architecture", "boundaries, controllers, entities" approaches aim at the same thing: a business core independent and separate from technical details (frameworks, databases). The code consists of an **inside** (domain) and an **outside** (infrastructure: UI, databases, third-party integrations). The major rule: the outside depends on the inside, never the reverse (p. 279-280).

In the example, `com.mycompany.myapp.domain` is the inside. `OrdersRepository` there simply becomes `Orders`: in DDD, the names of things inside must be spoken in the ubiquitous language of the domain — one speaks of orders, not of an order repository (p. 280). The diagram is simplified: it omits interactors and the objects that carry data across boundaries (p. 281).

### 9.5 Package by component

Brown's hybrid approach: group all responsibilities related to a **coarse-grained** component in a single Java package. It is a service-oriented view of the system, like microservices; and, just as ports and adapters treats the web as a simple delivery mechanism, package by component keeps the UI separate from these coarse-grained components (p. 284).

The idea: encompass business logic **and** persistence in a single thing, the component. Separation of concerns inside is maintained, but it becomes an implementation detail that consumers do not need to know (p. 286). A single place to go for everything related to orders: `OrdersComponent`. This is close to an `OrdersService` of a microservice or SOA, with one difference: the **decoupling mode**. Well-defined components in a monolith are "a stepping stone to a micro-services architecture" (p. 286).

### 9.6 The "relaxed layered architecture"

This is the most useful moment of the chapter. A strict layered architecture must have an acyclic dependency graph, with arrows going down. But one can **cheat** and keep an acyclic graph (p. 282). Scenario: a newcomer must implement a use case on orders. They find `OrdersController`, put the web page there, then discover `OrdersRepository` already ready and inject it directly into the controller. Everything compiles, the arrows still point downward, and `OrdersController` bypasses `OrdersService` (p. 282-283).

This is a **relaxed layered architecture**: layers can skip their neighbors. Sometimes this is intentional — CQRS, for example. Often it is undesirable, especially if the business layer carries authorization for access to records (p. 283). Brown sees this pattern regularly at his clients, generally revealed when the team visualizes for the first time what its code really is.

The missing principle would be: "Web controllers should never access repositories directly" (p. 284). The application remains. Many teams answer: discipline and code reviews, "because we trust our developers". Brown concedes the trust, then recalls budgets and deadlines. Others use static analysis tools (NDepend, Structure101, Checkstyle) with rules like "types in `**/web` must not access types in `**/data`", run after compilation. It is "a little crude", but it can work (p. 284). Both approaches are fallible and the feedback loop is longer than it should be; left unchecked, they lead to the "big ball of mud". Brown prefers to use the **compiler** to enforce the architecture.

### 9.7 The devil is in `public`

The defect he observes everywhere: the liberal use of `public`, by reflex, in book examples, tutorials and open-source frameworks (p. 286). If all types are public, packages serve only to **organize** — like folders — and not to encapsulate. One can then ignore packages, hence ignore the architectural style: the four approaches become **syntactically identical** (p. 286-287, figure 34.7 p. 288). Brown summarizes: they are no more than four ways of describing a traditional horizontal layered architecture.

Returning to access modifiers changes everything (p. 288-289):

| Approach | Types that must remain public | What can be package-protected |
|---|---|---|
| Package by layer | `OrdersService`, `OrdersRepository` (incoming dependencies) | `OrdersServiceImpl`, `JdbcOrdersRepository` |
| Package by feature | `OrdersController`, the single entry point | everything else — but all external access must then go through the controller |
| Ports and adapters | `OrdersService`, `Orders` | implementations, injected at runtime |
| Package by component | `OrdersComponent` | everything else, including `OrdersRepository` |

The rule is quantitative: fewer public types, fewer potential dependencies. In package by component, nothing outside the package can use `OrdersRepository` directly anymore: the compiler enforces the principle (p. 289). In .NET, the equivalent is obtained with `internal`, provided an assembly is created per component.

### 9.8 Conclusion

> "Your best design intentions can be destroyed in a flash if you don't consider the intricacies of the implementation strategy." (p. 291)

One must think through the correspondence between the intended design and the code structures, the organization of sources, the decoupling modes at runtime and at compile time. Leave options open, but stay pragmatic: team size, skill level, solution complexity, time and budget (p. 292). Brown also mentions modules (OSGi, Java 9), the distinction between public and published types, and separate source trees — with the "Periphery" anti-pattern when all infrastructure lives in a single tree and can bypass the domain (p. 290-291). Use the compiler to enforce the chosen style, and watch other couplings, especially data models.

> "The devil is in the implementation details." (p. 292)

---

## Table — these things are not your architecture

| Detail | Why it is not architecture | Page |
|---|---|---|
| `Main` | entry point, lowest policy, plugin; nothing other than the OS depends on it | 219, 223 |
| Services | expensive function calls across processes; boundaries run **through** them, not between them | 225, 231 |
| Tests | outermost component, not deployed in production; they follow the rule, they do not define it | 234 |
| Firmware, hardware | detail that changes with silicon; the useful boundary is the HAL, not the physical component | 237-238, 244 |
| The database | storage mechanism; it is the **data model** that is significant | 255, 260 |
| The web, the GUI | IO device, latest oscillation of a pendulum that has lasted since the 1960s | 261, 263 |
| Frameworks | solve their author's problems; to be kept in the outer circles | 265-267 |
| The relational schema and SQL | technology for moving data on a rotating disk | 256, 260 |

## Table — the four code organizations of chapter 34

| Approach | What it encapsulates | What it lets leak | Page |
|---|---|---|---|
| **Package by layer** | a technical function: web, business, persistence | the domain, absent from the first level; service and repository interfaces must be public; the business layer can be bypassed (relaxed) | 275-278, 282-283 |
| **Package by feature** | all the code for a feature, concept or aggregate root in a package | external access to the feature's data: one must go through the controller, the only public entry point | 278-279, 288 |
| **Ports and adapters** | the domain inside, the infrastructure outside | the domain interfaces (`OrdersService`, `Orders`) remain public; the two-tree variant lets infrastructure talk to itself while bypassing the domain | 279-281, 290-291 |
| **Package by component** | business logic **and** persistence behind the interface of a coarse-grained component | the component interface; the inside is an implementation detail, which is the goal — at the price of a coarser grain | 281-289 |

## Warning signs

**Boundaries**
- A service is presented as an architectural boundary: a feature like kittens forces modification of **all** services (p. 227-228).
- The injection container appears in business objects, or `@autowired` is sprinkled through the domain (p. 220, 267-268).
- A web controller directly injects a repository, bypassing the business layer (p. 282-283).
- The team justifies enforcing the architecture by "discipline and code reviews", without a build rule (p. 284).
- Most types are `public`: packages no longer encapsulate anything (p. 286-289).

**Data**
- Rows or tables from the database circulate as objects in use cases, and the relational schema dictates the structure of business rules (p. 255-256).
- SQL is buried in application code, or vendor-specific API calls are spread everywhere (p. 238, 321-322).

**Tests**
- Business rules are verified through the GUI, login and navigation (p. 234-235).
- One test class per production class, and a trivial change breaks hundreds of tests (p. 235).

**Embedded**
- Processor registers or GPIO bits appear anywhere other than firmware, or the HAL exposes flash bytes instead of business services (p. 245-246, 249).
- `#ifdef BOARD_V2` is repeated thousands of times (p. 252).

**Frameworks**
- `Entities` inherit from framework base classes, or the framework documentation dictates the structure of the core (p. 266-267).

## What the book forbids

- **Making the core depend on the framework.** Business objects must not know Spring, nor inherit from framework base classes (p. 267-268). A marriage remains possible, but it must be an explicit decision, never a drift (p. 268).
- **Circulating database rows and tables as objects.** It is "an architectural error", which couples use cases, rules and sometimes the UI to the relational schema (p. 256).
- **Testing business rules through the GUI.** A suite that depends on volatile elements **must** be fragile (p. 235).
- **Treating the split into services as an architecture.** Services are function calls across processes; the architecture is defined by the boundaries and the dependencies that cross them (p. 224-225, 231).
- **Letting firmware contaminate software.** Mixing software and firmware is an anti-pattern; it makes changes dangerous and requires full regressions (p. 244).
- **Revealing hardware details to the user of the HAL.** The HAL exposes services tailored to software, not registers, GPIO bits or flash bytes (p. 245-246).
- **Burying SQL in application code.** It is writing firmware without knowing it (p. 238), and locking oneself into a vendor (p. 321-322).
- **Leaving types `public` by default.** Packages become simple folders, and the four architecture styles become syntactically identical (p. 286-289).
- **Relying on discipline alone to hold a boundary.** Brown prefers the compiler; reviews and post-compilation static analysis are fallible and late (p. 284).
