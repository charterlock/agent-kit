# Chapters 15 to 19 — Architecture and boundaries (p. 141-184)

An architecture is not judged by what it imposes, but by what it leaves open. This is the thesis of the five chapters, and it is counter-intuitive: it takes away from architecture its most flattering role — making the system work — to assign it a more modest and more difficult role — making it possible to change it.

> "The architecture of a software system is the shape given to that system by those who build it." (p. 142)

The shape, Martin specifies, consists of three things: the division into components, their arrangement, their modes of communication. The purpose of this shape is to facilitate **development, deployment, operation and maintenance** (p. 142). The strategy is unique: "leave as many options open as possible, for as long as possible" (p. 142).

The course of the chapters is coherent: chapter 15 defines the purpose, 16 draws the independences from it, 17 shows where to draw the lines, 18 classifies the physical forms of those lines, 19 gives the criterion that decides the direction of the arrows.

---

## 1. What architecture is (p. 141-150)

### The architect remains a programmer

The first point is not technical: "a software architect is a programmer; and continues to be a programmer" (p. 141). Martin explicitly targets the idea that the architect withdraws from code to think about "high-level questions": "Never fall for the lie" (p. 141). The reason is not moral, it is cognitive: the architect who no longer experiences the problems they create for other programmers can no longer do their job (p. 142).

### The role of architecture is passive

The precision is the heart of the chapter. Many systems have a deplorable architecture and work very well: their troubles are not in operation, but in deployment, maintenance and day-to-day development (p. 142). Hence the formula: the role of architecture in behavior is "passive and cosmetic, not active or essential".

Direct consequence: "The primary purpose of architecture is to support the life cycle of the system." The ultimate goal is to minimize lifetime cost and maximize productivity (p. 142). A good architecture makes the system easy to understand, develop, maintain, deploy.

### The four dimensions and what stiffens them

| Dimension | Question asked | What makes it rigid | Page |
|---|---|---|---|
| **Development** | Can teams move forward without getting in each other's way? | architecture dictated by the organization chart: one component per team, unstabilized interfaces; or the opposite, a monolith without boundaries in a small team | 143 |
| **Deployment** | Does the system ship in **a single action**? | deployment strategy never considered at the start: countless microservices, initialization order, configuration | 143-144 |
| **Operation** | Does the system handle load and response time? | monolithic structure the code depends on: impossible to move to several processes, threads or services | 144, 152-153 |
| **Maintenance** | Where to add the feature, with what risk? | *spelunking*: digging through the code to find where to put the change; coupling that propagates regressions | 145 |

The imbalance is acknowledged. Operation weighs less: "Almost any operational difficulty can be resolved by throwing more hardware at the system" (p. 144), because hardware is cheap and people are expensive. But architecture has a second operational role, more subtle: **revealing** operation.

> "Architecture should reveal operation." (p. 144)

Concrete translation: use cases, features and required behaviors must be first-class entities, visible landmarks for the developer. This announces chapter 21.

On maintenance, the cost breaks down into two parts: *spelunking* (time spent searching for the right place) and **risk** (probability of breaking something else while modifying it). The remedy is the same as everywhere: separate into components, isolate through stable interfaces, "illuminate the pathways for future features" (p. 145).

### Keeping options open: policy and details

Software has two values: that of its behavior and that of its structure; the second is superior because it makes software *soft* (p. 145). Yet this flexibility depends on shape. Every system breaks down into **policy** and **details**:

- policy carries the business rules and procedures: "The policy is where the true value of the system lives";
- details make policy accessible to humans, other systems and programmers, without affecting its behavior: IO, databases, web, servers, frameworks, protocols.

> "They are the details that don't matter." (p. 145)

The architect's goal is to make these details **irrelevant** to policy, and therefore to defer decisions. Four examples are given (p. 146):

| Deferred decision | Reason |
|---|---|
| The DBMS | high-level policy must not know whether it is relational, distributed, hierarchical or flat-file |
| The web server | it must not know that we deliver on the web — nor even **whether** we will deliver on the web |
| REST, microservices, SOA | it must be agnostic to the external interface |
| The dependency injection framework | it must not know how dependencies are resolved |

Two arguments justify waiting: the longer one waits, the more information one has to decide; and one can **experiment** — plug the same policy onto several databases, several frameworks, compare (p. 146). And what if the decision has already been made by the company?

> "A good architect pretends that the decision has not been made" (p. 146)

Hence the maxim to remember, the most compact of the chapter: "A good architect maximizes the number of decisions not made."

### Device independence: three stories

**PDP-8 (p. 147-148).** In the 1960s, code talked directly to peripherals. The `PRTCHR` routine loops on `TSF` until the Teletype is ready, then `TLS` sends the character. It worked perfectly — and it was a mistake, invisible as such. Punched cards get lost, mixed up, duplicated; data integrity becomes a problem. Magnetic tape solves that, but all the software had to be rewritten. In the late 1960s, operating systems abstract devices into services over *unit records*; the operator chooses the connection. The same program reads cards or tapes "without any change". Martin's comment: "The Open–Closed Principle was born (but not yet named)."

**Junk mail (p. 148-149).** Printing personalized mailings: clients sent tapes of *unit records*, the company printed over rolls of 500 pounds. A leased IBM 360 costing tens of thousands of dollars a month printed a few thousand letters per shift. By redirecting the OS to the tape, the 360 produced a tape in ten minutes, then mounted on five offline printers running 24/7, hundreds of thousands of pieces per week. "The value of device independence was enormous!" (p. 149). The policy was the formatting of the name and address; the detail was the device.

**Physical addressing (p. 149-150).** An accounting system for a truckers' union, on a 25 MB disk. The first cylinders were formatted to the size of `Agent` records, then `Employer`, then `Member`; the code knew 200 cylinders, 10 heads, the number of sectors, and the location of each index. A `Member` also carried the physical coordinates of the previous and next ones in a doubly linked list. Changing disks required a coordinate conversion program **and** redoing all the hard-wiring: "that hard-wiring was everywhere". All business rules knew the cylinder/head/sector schema in detail (p. 150). A more experienced colleague advised relative addressing: a linear array of sectors, a conversion routine, and a policy agnostic to the physical structure.

Conclusion of the chapter (p. 150): the two stories are the miniature version of an architectural principle. Carefully separate details and policy, then decouple so completely that policy **knows** nor **depends on** any detail. "Good architects design the policy so that decisions about the details can be delayed and deferred for as long as possible."

---

## 2. Independence (p. 151-160)

### The four supports, and the first

A good architecture must support: use cases and operation, maintenance, development, deployment (p. 151). Chapter 16 adds use cases at the top, which chapter 15 had not isolated.

Architecture barely weighs on behavior, but it can **clarify and expose** it: "A shopping cart application with a good architecture will look like a shopping cart application" (p. 152). Behaviors are first-level elements, clearly named — not things to dig out.

### Operation

If the system must handle 100,000 clients per second, the architecture must make that possible, use case by use case (p. 152). Four arrangements are possible: an array of small parallel services, a profusion of lightweight threads in one process, a few isolated processes, or a simple monolith. The essential point: **this choice too is an option to keep open**.

A monolith *depending on its monolithic structure* will not be able to become multi-process, multi-threaded or microservices when the need arises. Conversely, an architecture that isolates its components without presuming their means of communication easily crosses the spectrum threads → processes → services (p. 152-153).

### Development: Conway

> "Any organization that designs a system will produce a design whose structure is a copy of the organization's communication structure." (p. 153)

The practical consequence is an imperative of partitioning: well-isolated components, independently developable, assignable to teams that do not block each other. Chapter 15 had shown the risk: five teams of seven spontaneously produce five components, one per team — an architecture dictated by scheduling, not by deployment, operation or maintenance (p. 143).

### Deployment

The objective is "immediate deployment" (p. 153): no dozens of configuration scripts, no tweaks to property files, no manual creation of directory trees. A good architecture makes the system deployable right after the build, thanks to partitioning and isolation — including master components that start, integrate and supervise the others.

### The admission that matters

The goals are poorly known and will change: use cases, operational constraints, team structure, deployment requirements. "The goals we must meet are indistinct and inconstant. Welcome to the real world" (p. 154). Hence the recourse to inexpensive principles that partition into isolated components and leave options open.

> "A good architecture makes the system easy to change, in all the ways that it must change, by leaving options open." (p. 154)

### Decoupling layers

The architect does not know all the use cases, but knows the system's intent — cart, catalog, order processing. They then apply SRP and CCP: separate what changes for different reasons, gather what changes for the same reasons (p. 154).

| What changes separately | Why |
|---|---|
| User interface / business rules | reasons foreign to each other, even if a use case touches both |
| Input validation / interest calculation, inventory | one is tied to the application, the others to the domain; different rhythms |
| Database, query language, schema / rules and UI | technical details, independent rhythms |

Result: decoupled **horizontal layers** — UI, application-specific rules, application-independent rules, database (p. 155).

### Decoupling use cases

Use cases also change independently of one another: `addOrder` and `deleteOrder` do not evolve at the same pace or for the same reasons. They are **vertical slices** crossing the horizontal layers; each consumes a little UI, application rules, domain rules and database. Hence the rule: separate the UI of `addOrder` from that of `deleteOrder`, and do the same for rules and database (p. 155). The benefit is cumulative: adding a use case no longer interferes with old ones.

### Decoupling mode

The decoupling obtained for use cases also serves operation: the UI and the database can run on other servers, be replicated. But this requires the right **mode**: components that do not presume shared address space, hence services communicating over the network (p. 156). Martin names services or microservices, with an explicit caveat: he does not say SOA is the best architecture nor that microservices are the future. He says that sometimes one must decouple down to the service — and that "the decoupling mode is one of those options" (p. 156).

### Independent development and deployment

Decoupling layers and use cases makes the architecture compatible with any team organization: by feature, by component, by layer (p. 156). And it makes deployment flexible enough to allow **hot-swap** of layers and use cases in a running system: adding a use case amounts to adding a few jars or services (p. 157).

### Duplication: real and false

The trap is named: the fear of duplication. The operational definition is clear:

| Type | Criterion | Treatment |
|---|---|---|
| **Real** | any change to one forces the same change to all copies | reduce and eliminate |
| **False / accidental** | the two sections evolve on different paths, at different paces and for different reasons | do not unify; separate them |

Two screens that look alike, two neighboring algorithms, two similar queries: the probability of divergence is high, and unification makes later separation costly (p. 157). The same logic applies horizontally: a database record resembles a view, it is tempting to pass it as is to the UI. That is almost certainly accidental duplication; creating a *view model* costs little and keeps the layers decoupled (p. 158).

> "Make sure the duplication is real." (p. 157)

### The modes, again: source, deployment, service

| Mode | What is controlled | Communication | Typical cost |
|---|---|---|---|
| **Source** | dependencies between source modules; a change does not force recompiling the others | function calls, same address space, a single executable | the cheapest; no runtime isolation |
| **Deployment** | dependencies between deployable units (jar, DLL, Gem, shared library) | function calls or IPC, depending on the case | rebuild/redeploy per unit; dynamic linking |
| **Service** | dependencies reduced to data structures, in network packets | network only | development time and resources; coarse decoupling |

Choosing the service level by default is criticized for two reasons: it is expensive and it encourages **coarse** decoupling — "No matter how "micro" the micro-services get, the decoupling is not likely to be fine-grained enough" (p. 159); and it pays for boundaries where none are needed.

Martin's preference is a progressive shift: push decoupling to the point where a service **could** be formed, then keep components in the same address space for as long as possible (p. 159). A good architecture makes it possible to be born a monolith, grow into deployable units, reach services, then **go back** if operational needs decrease (p. 159-160).

Conclusion: the decoupling mode is not a trivial configuration option — sometimes it is — but something that changes over time, which the architect anticipates and facilitates (p. 160).

---

## 3. Boundaries: drawing lines (p. 161-173)

> "Software architecture is the art of drawing lines that I call boundaries." (p. 161)

A boundary separates elements and forbids those on one side from knowing those on the other. Some are drawn before the first line of code, to defer decisions and prevent them from polluting business logic. Others come much later.

The economic criterion of the chapter: the architect minimizes the human resources needed. What consumes them is **coupling** — "and especially coupling to premature decisions" (p. 161). A premature decision is a decision unrelated to business requirements: framework, database, web server, utility library, dependency injection (p. 162). A good architecture makes these decisions ancillary, deferrable, and above all **non-structuring**.

### The two sad stories

**Company P (p. 162-163).** A monolithic desktop application, successful in the 1980s-1990s, then the web fad. Java developers dream of *server farms* and adopt a three-tier "architecture": GUI servers, middleware, database. Early decision: every domain object exists in **three** instantiations, one per tier. Cross-tier invocations become objects serialized and marshalled over the network.

Martin's calculation is cruel and worth keeping as a unit of measure: adding **one field** to a record requires putting it in three classes and several messages; data flowing in both directions, four protocols; each protocol has a sender and a receiver, hence eight handlers; three executables to rebuild. For years, the team ran these three executables in three processes on a single machine, keeping all the serialization, all the marshalling, all the message building and all the sockets. P never sold a system requiring a server farm: every deployment fit on one server, which continued to perform the whole ritual.

The footnote is a lesson in itself: the word "architecture" is in quotes because the three-tier arrangement **is not an architecture, it is a topology** — exactly the kind of decision a good architecture strives to defer (p. 162, note 1).

**Company W (p. 163-164).** An "Architect" hired to take over an improvised software portfolio. Diagnosis: an *enterprise-scale service-oriented* "ARCHITECTURE" is needed. A gigantic domain model, a suite of services, and all developers on the road to hell. Adding a contact's name, address and phone to a sale requires querying the `ServiceRegistry` for the `ContactService` ID, sending `CreateContact` with dozens of fields the programmer does not have — hence **fabricating** data —, pasting the ID into the sale, then sending `UpdateContact` to the `SaleRecordService`. Testing requires starting the services one by one, the message bus, the BPel server; then waiting for propagation delays between queues.

The verdict is not against services: "There's nothing intrinsically wrong with a software system that is structured around services" (p. 164). The error is **premature** adoption and the imposition of a tool suite. The cost is counted in swallowed human-hours.

### FitNesse: the counterexample

2001, with Micah Martin. A simple wiki wrapping FIT. Design rule: "Download and Go" — a single jar to download (p. 164). Three decisions follow:

1. **Write their own web server**, minimal, so as not to choose a web framework. A bare server is simple; the framework will be chosen much later, and indeed replaced by Velocity years later (p. 164, note 2).
2. **Do not think about the database.** All data access goes through an interface, `WikiPage`: find, load, save. First stubs, with `MockWikiPage`; for three months, only the wiki → HTML rendering is developed (p. 165).
3. **Move to real storage in stages**: `InMemoryPage` on a hash table, which is enough to write features for a year — create pages, link, format, run FIT — except saving. Then `FileSystemWikiPage` on flat files. Three months later, the conclusion falls: flat files are enough, MySQL is abandoned — "We deferred that decision into nonexistence" (p. 165).

A client demands MySQL: they are shown the architecture of the `WikiPages`; the client comes back **the next day** with `MySqlWikiPage` and the system working (p. 165). Eighteen months of development without a database: no schema, no queries, no server, no passwords, no connection time — and fast tests, because no database slows them down (p. 166).

### Which lines, and when

One draws between what matters and what does not matter: the UI does not matter to business rules; the database does not matter to the UI; the database does not matter to business rules (p. 166).

The third statement is the one developers refuse most, often because they have been taught that the database **is** the expression of the rules. Martin corrects it: the database is a tool that the rules use **indirectly**. The rules need neither the schema nor the query language; only a set of functions to load and save. Hence the database behind an interface.

| Element | Content | Dependency direction |
|---|---|---|
| `BusinessRules` | rules; uses `DatabaseInterface` | does not know the database |
| `DatabaseAccess` | implements the interface, drives the database | depends on the rules |
| `Database` | database component | depends on the rules component |

The boundary is drawn **on the inheritance relation**, just below the interface (p. 167-168). The arrows start from the implementation and are known to nobody: no class knows that `DatabaseAccess` exists. At the component level, `Database` knows `BusinessRules`, the reverse is false — because the code translating calls into the query language knows the rules (p. 169). Consequence: Oracle, MySQL, Couch, Datomic or flat files, the rules make no difference.

### And input-output?

> "The IO is irrelevant." (p. 169)

The misunderstanding is commonplace: the client sees the GUI and thinks they see the system; so they want the GUI to work right away. The video game counterexample is effective: the experience is dominated by the screen, mouse and sounds, but behind it there is a model that does not need the interface and would continue running its events without any display (p. 169). Same boundary, same direction: `GUI` depends on `BusinessRules`, never the reverse; the interface is replaceable without the rules noticing.

### Plugin architecture

The two decisions — database and GUI as plugins — draw a general model: keep the business core separate and independent of everything that is optional or implementable in several ways (p. 170). This is the model of third-party plugin systems. The UI can be web, client-server, SOA, console; the database can be SQL, NoSQL, files. Replacement is not free — a web UI to client-server requires reworking communications — but it becomes **practicable** (p. 171).

**The plugin argument (p. 171-172).** ReSharper is produced by JetBrains, in Russia, Visual Studio by Microsoft, in Redmond. Which team can harm the other? The source code of ReSharper depends on that of Visual Studio: the ReSharper team can do nothing that disturbs Visual Studio; the reverse is possible. It is a **profoundly asymmetric** relation, and it is exactly the one wanted in one's own systems: that business rules do not break when a web page changes format or the database schema evolves.

Boundaries create firewalls that change does not cross. And the tracing criterion is explicit:

> "Boundaries are drawn where there is an axis of change." (p. 172)

Components on either side change at different paces and for different reasons. GUI and rules, rules and injection framework: two boundaries. "This is simply the Single Responsibility Principle again" — SRP says where to draw (p. 173).

Conclusion: partition into components, distinguish business core and plugins, arrange the arrows in **one single direction**, toward the core. That is the Dependency Inversion Principle and the Stable Abstractions Principle: the arrows go from low-level details toward high-level abstractions (p. 173).

---

## 4. Anatomy of a boundary (p. 174-179)

The architecture of a system is a set of components and the boundaries separating them. These boundaries take different physical forms, and the chapter classifies them by increasing strength.

### The crossing

> "nothing more than a function on one side of the boundary calling a function on the other side and passing along some data" (p. 174)

A boundary crossing carries data. What is difficult is not the call, it is **managing source code dependencies**: when one module changes, others must be modified, recompiled, redeployed. Boundaries are firewalls against this propagation.

### The "threaded" monolith

The simplest form has no physical representation: a disciplined segregation of functions and data in a single processor and a single address space — the **source** decoupling mode. Deployment is a single executable. The fact that boundaries are invisible in deployment does not mean they are absent or useless: being able to develop and assemble components independently keeps its value (p. 175).

These architectures almost always rely on **dynamic polymorphism** to manage their internal dependencies — one of the reasons for OO's success. Without it, function pointers are needed, considered too risky by most architects, which leads to abandoning all partitioning (p. 175). The note specifies the limit of static polymorphism (generics, templates): it does not protect against the need to recompile and redeploy.

Two call configurations, not to be confused:

| Configuration | Flow of control | Code dependencies | Where the data structure is defined | Figure |
|---|---|---|---|---|
| Low-level client → high-level service | left → right | same direction, toward the high level | on the **callee** side | 18.1, p. 175-176 |
| High-level client → low-level implementation | left → right | **opposite** direction, toward the high level | on the **caller** side | 18.2, p. 176 |

The second case is dependency inversion: the interface belongs to the client, the implementation obeys. This is the pattern that makes the rest of the book possible.

In a monolith, communications are function calls: very fast, so the dialogue can be chatty. Components are generally delivered as source, since deployment recompiles and links (p. 177).

### Deployment components

The first physical representation of a boundary is the dynamic library: .NET DLL, Java jar, Ruby Gem, UNIX shared library. Deployment no longer compiles: components are delivered as binaries, and deploying consists in gathering them — war, directory (p. 177). Apart from this difference, everything is like the monolith: same processor, most often same address space, same segregation strategies, communications by function calls, one-time cost of dynamic linking.

### Threads

Important negative point: threads **are not** an architectural boundary nor a unit of deployment. They are a means of organizing scheduling and execution order; they can be contained in one component or cross several components (p. 177).

### Local processes

A much stronger physical boundary. A local process is born from a command line or a system call; it shares the processor (or the multicore) but lives in a separate address space, protected by memory — except shared partitions. Communication by sockets, mailboxes, message queues (p. 177-178).

A local process is an "uber-component": it contains lower-level components managed by dynamic polymorphism, and it can be a statically linked monolith or an assembly of dynamic components. The dependency rule does not change: the source code of the high-level process must contain **neither the names, nor the physical addresses, nor the directory keys** of the low-level processes (p. 178). Low-level processes must be plugins. Cost: system calls, marshalling, context switches — moderately expensive, so chatter must be limited.

### Services

The strongest boundary. A service is a process, generally launched from the command line; it does not depend on its physical location, and **assumes** that all communication goes through the network (p. 178). Response times range from a few tens of milliseconds to seconds: chatter must be avoided, latency handled. For the rest, same rules: low-level services plug into high-level services, whose code must contain no physical knowledge — for example a URI — of a lower service (p. 179).

### Table of boundary modes

| Mode | Cost | What is preserved | Page |
|---|---|---|---|
| **Source** (monolith) | the lowest: function calls, no component administration | independence of development and testing; not deployment independence | 175-177 |
| **Deployment component** (jar, DLL, Gem) | dynamic linking, version and release management | no recompilation on the client side; separate deployment | 177 |
| **Thread** | scheduling, synchronization | nothing in the architectural sense: it is not a boundary | 177 |
| **Local process** | system calls, marshalling, context switches | address space and memory protection; chatter remains possible but costly | 177-178 |
| **Service** | network, latency from tens of ms to seconds, development and resources | independence from physical location; the strongest boundary | 178-179 |

Conclusion (p. 179): most non-monolithic systems combine several modes. A service is often the facade of a set of local processes, themselves monoliths or assemblies of components. The boundaries of a system therefore form a mix of chatty boundaries and boundaries dominated by latency.

---

## 5. Policy and level (p. 180-184)

> "Software systems are statements of policy." (p. 180)

A program is the detailed description of the policy that transforms inputs into outputs. In any non-trivial system, this policy breaks down: calculation of business rules, formatting of reports, validation of inputs.

The architect's art consists in separating these policies and **grouping them according to their mode of change**: same reasons and same times → same level, same component; different reasons or times → different levels, different components (p. 180-181). Components then form a directed acyclic graph: nodes = policies of the same level, edges = compilation dependencies between levels (`import`, `using`, `require`).

Direction rule: "In every case, low-level components are designed so that they depend on high-level components" (p. 181).

### What "level" means

> "The distance from the inputs and outputs" (p. 181)

The farther a policy is from inputs and outputs, the higher its level. Policies that manage input-output are the lowest.

The example is an encryption program: read characters, translate them through a table, write the characters. `Translate` is the highest component, the farthest from IO (p. 181-182). And the crucial point: **data flows and code dependencies do not point in the same direction**. This is the art of architecture.

> "We want source code dependencies to be decoupled from data flow and coupled to level." (p. 182)

The faulty version is shown in four lines: an `encrypt()` loop that directly calls `readChar()` and `writeChar()`. The high-level function then depends on low-level functions: incorrect architecture. The correct version places `Encrypt` behind a boundary, with `CharReader` and `CharWriter` as interfaces; all dependencies crossing the boundary point inward. `ConsoleReader` and `ConsoleWriter` are concrete and low, because close to IO (p. 182-183).

### The pace of change

Grouping by SRP and CCP takes on its full meaning here: high-level policies change **less often** and for **more important** reasons; low-level policies change frequently, urgently, for less important reasons (p. 183). Peripherals will change much more probably than the encryption algorithm — and if the algorithm changes, it will be for a more substantial reason.

Separating these policies, with all dependencies directed upward, reduces impact: a trivial but urgent change at the lowest level does not reach the upper levels. Seen by components, the rule becomes: low-level components are **plugins** of high-level components; `Encryption` ignores `IODevices`, which depends on `Encryption` (p. 184).

Conclusion: the discussion has mobilized SRP, OCP, CCP, DIP, SDP and SAP. Martin leaves it to the reader to identify where and why each was used (p. 184) — a useful reading exercise, and a good test of understanding of the chapter.

---

## Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| The architect no longer codes and no longer experiences their own decisions | They can no longer do their job correctly | 141-142 |
| Architecture is justified by the fact that "it works" | The role of architecture in behavior is passive; the troubles are elsewhere | 142 |
| The architecture diagram reproduces the organization chart | Architecture by team, dictated by scheduling, not by the life cycle | 143, 153 |
| Deploying requires scripts, properties, directories to create | The objective is immediate deployment, in one action | 143, 153 |
| A small feature crosses three executables and eight message handlers | Cost multiplied by an early decision; company P case | 162-163 |
| Choosing the database, web server or DI framework before the rules | Premature decision: it has nothing to do with the use cases | 146, 162 |
| Business policy knows the schema, cylinders, heads, sectors | Hard-wiring everywhere; policy must be agnostic | 150 |
| The same data is copied identically between database and screen, without a view model | Almost certainly accidental duplication; keep decoupling | 158 |
| Two use cases share code because their screens look alike | Probably accidental duplication; do not unify by reflex | 157 |
| The default decoupling is service, everywhere | Expensive, and too coarse whatever one does with "micro" services | 159 |
| A thread is presented as an architectural boundary | Threads organize scheduling, nothing more | 177 |
| High-level code names a URI, an address or a directory key | Physical knowledge of a lower service is forbidden | 178-179 |
| Code dependencies follow data flows | They must be decoupled from flow and coupled to level | 182 |
| Low-level policies change often and break the high level | The direction of the arrows is inverted | 183-184 |
| A duplication is eliminated "just in case" | "Make sure the duplication is real" | 157 |

## What the book forbids

- **Believing that architecture makes the system work**: its role in behavior is passive and cosmetic (p. 142).
- **Withdrawing the architect from code**: they remain a programmer, otherwise they no longer feel the problems they create (p. 141-142).
- **Choosing early the database, web server, REST, SOA, microservices or DI framework**: high-level policy must not depend on them (p. 146).
- **Letting policy know the details of a device**: tying code to IO, or to cylinders/heads/sectors, is the error chapter 15 tells twice (p. 147-150).
- **Adopting a topology as an architecture**: three-tier is not an architecture (p. 162, note 1).
- **Imposing a service suite before needing it**: the evil is not the service, it is premature adoption and imposition (p. 164).
- **Eliminating all duplication by reflex**: accidental duplication must be **preserved**, not removed (p. 157).
- **Decoupling by default at the service level**: expensive, and decoupling remains coarse (p. 159).
- **Treating threads as a boundary** (p. 177).
- **Letting high-level code name a low-level implementation, address or URI** (p. 169, 178-179).
- **Making dependencies follow the flow of control or the flow of data**: they follow level (p. 182).

## Note on figures

The figures in these chapters (17.1 to 19.3) are **images** in the source file. They are not described here beyond what the text says about them: 17.1 the database behind an interface, 17.2 the boundary drawn on inheritance, 17.3 the rules/database components, 17.4 the GUI/rules boundary, 17.5 the plugging of plugins, 17.6 ReSharper depending on Visual Studio, 18.1 and 18.2 the two crossing directions, 19.1 to 19.3 encryption and its components.

A vocabulary point not to confuse: the "threaded monolith" of chapter 18 designates a monolith in **source** decoupling mode, not a system organized around threads. Chapter 15, for its part, speaks of "junk mail" as a case of device independence, not as an architecture pattern.
