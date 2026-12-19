# Appendix A — Architecture Archaeology (p. 294-334)

Martin ends with an archaeology of his own projects, from the late 1960s to the early 1990s, not with a recapitulation of principles. He warns: the appendix is partly autobiographical (p. 294). The choice is argued. The book's principles were not deduced from a theory; they were paid for by failures observed on machines that had neither an operating system, nor a file system, nor a high-level language.

What the archaeology proves, in three steps:

- the boundaries that held were not boundaries of **technology**, but of **policy**;
- the innovations Martin thought he was inventing — polymorphic dispatch, plugins, microservices, XML — already existed under constraint;
- the mistakes are always the same: coupling the business to hardware, to the database or to a framework; over-architecting; believing that a framework is reusable from its first application.

The journey deliberately stops in the early 1990s, Martin reserving the continuation for another book (p. 334).

---

## 1. The thread of projects (p. 294-334)

| Project | Period | Machine / context | Decision or lesson | Page |
|---|---|---|---|---|
| Union Accounting (ASC) | late 1960s-1971 | GE Datanet 30, 16K | replacement by a Varian 620/f | 294-299 |
| Minicomputer Orphanage | 1971 | Varian 620/f, 32K | overlay and supervisor; two boundaries | 299-301 |
| Laser Trim | 1973 | M365 (PDP-8), tapes | fuzzy boundaries; business DSL | 301-304 |
| Aluminum die-cast | mid-1970s | IBM System/7 | `SPI` = `Thread.yield()`; raw code | 304-305 |
| 4-Tel COLT/SAC | 1976- | M365, 300 baud | separation of measurement/analysis | 305-307 |
| 4-Tel Micro | late 1970s | 8085, EPROM | vectorization, deployable chips | 307-309 |
| SAC | 1976-1980s | M365, 60,000 lines | locked code; modem hack | 309-311 |
| Grand redesign | 1980s | 8086/80286, C/UNIX | failure of the Tiger Team; Europe fork | 311-313 |
| C, BOSS, pCCU | late 1970s-80s | PDP-11, 8085 | cross-compilation; minimal OS | 313-318 |
| DLU/DRU | early 1980s | 8085, 9600 bps | two equally effective architectures | 318-319 |
| VRS | 1980s | UNIX, C, UNIFY | SQL everywhere; vendor cancelled | 320-322 |
| Electronic Receptionist | 1983 | 80286, MP/M-86 | services through disk files | 322-324 |
| CDS | 1985 | MP/M-86, 3DBB | state machine, microservices, FLD | 324-326 |
| Clear Communications | 1988-1991 | Sun, C, C++ | no architecture; debts | 326-329 |
| ROSE | 1990-1991 | C++, object database | real layers, dependencies toward the database; over-architecture | 329-331 |
| Architects Registry | early 1990s | static C++ | reusable framework after several applications | 331-333 |

Two projects serve as pivots. The **Minicomputer Orphanage** invents dependency inversion without the vocabulary. **ROSE** shows the opposite: real layers, but dependencies directed toward the database, and an over-architecture that kills the product.

---

## 2. Hardware constraints

| Constraint | Figure | Architectural consequence | Page |
|---|---|---|---|
| Core memory, Datanet 30 | 16K × 18 bits, cycle ~7 µs | fit everything in 16K; recourse to overlay afterwards | 295, 298 |
| Memory, Varian 620/f | 32K × 16, cycle ~1 µs | overlay and preemptive swap | 299 |
| Disk | 20 MB, 36-inch platters, seek 0.5-1 s | access by track, platter and sector; no files | 295-296, 298 |
| No OS and no FS | one assembler, nothing else | write the disk, terminal and tape drivers, and the supervisor | 297, 299-300 |
| Terminals | 30 characters/s, 300-baud modems | output buffers, swap during waiting | 297, 300 |
| Magnetic tape | loop cartridge, no rewind, ~1 foot/s | linear editing, double write, 30-min compilation | 302-303 |
| ROM / EPROM | 30 chips of 1K per installation | changing an address forces replacing all 30 chips | 307-308 |
| Development memory | 64K of RAM, no ROM | binary downloaded into RAM for testing | 307 |
| MP/M partitions | no pointers between processes | 3DBB indexed by name; serialized FLD | 325-326 |
| Modem | 300 bps, then 9600 conditioned | DLU/DRU, homegrown protocol | 318 |
| GUI | nascent X-Windows, Macintosh five years old | choice of Sun, C, UNIX | 326 |

Constraint does not explain everything, but it explains the **meaning** of decisions. When memory is expensive, one splits to fit; when the disk is slow, one buffers; when ROM is the only medium, one makes chips independent. The principle remains, the mechanism changes.

---

## 3. Architecture decisions

### 3.1 Minicomputer Orphanage: two boundaries, two directions (p. 299-301)

32K of memory, no operating system, no file, one assembler. Rather than making everything fit, the team writes an **overlay**: applications are loaded into a reserved block, executed, then preemptively swapped with their local RAM. A program fills its output buffer, then yields its place. At 30 characters per second, waiting for the terminal finances the swap.

The supervisor manages interrupts and input-output; applications and the disk, terminal and tape drivers come from the same team. "There was not a single bit in that system that we did not write." (p. 300). This autonomy makes the architecture readable: only two boundaries.

| Boundary | Dependency direction | Mechanism | What it hides | Page |
|---|---|---|---|---|
| Character output | applications → supervisor, in the direction of control | write calls and buffers | the 30 cps terminal and the swap | 300-301 |
| Application startup | supervisor → applications, inverted dependency | jump to a fixed address in the overlay | the identity and code of applications | 301 |

The second boundary is a dependency inversion without the vocabulary. The polymorphic interface holds in one convention: "Every application was started by jumping to the exact same memory address within the overlay area." (p. 301). The supervisor knows only the entry point of applications. The mechanism — a fixed address — would die with the machine; the direction of dependencies, for its part, is definitive.

### 3.2 COLT/SAC: the boundary that paid off (p. 305-307)

COLT units are in telephone exchanges, the SAC at the service center, connected by 300-baud modems. At first, the COLT does everything, including menus and reports; the SAC is only a multiplexer. Two costs appear: 30 cps is painful for the tester, and core memory is expensive for a large program.

The separation is economic before being technical: **dialing and measurement** stay in the COLT, **analysis and reports** migrate to the SAC. Fast screens, reduced COLT memory footprint. "The boundary was very clean and highly decoupled." (p. 306). Exchanges are short packets, a primitive DSL: `DIAL XXXX`, `MEASURE`.

It is the best boundary in the portfolio, and the one whose absence will cost the most. When copper shortens down to the local distribution point, dialing must stay at the exchange and measurement must come out: "We could have saved ourselves a fortune had we recognized that obvious architectural boundary a few years earlier!" (p. 316). A boundary right for one era can be incomplete for the next; it must be drawn on policy, not on the topology of the moment.

### 3.3 Vectorization: chips as plugins (p. 307-309)

The COLT program fits in a 30K binary, burned onto 30 EPROMs of 1K spread across three boards. Any modification shifts all addresses: all 30 chips must be replaced at every site. Labels fall off, engineers pick the wrong slot, break a pin, and must carry 30 spares.

The solution takes three months and six gestures:

1. split the program into 32 independent source files, each under 1K;
2. fix the load address of each file (`ORG C400` for slot C4);
3. place at the head of each file a fixed table of 40 bytes, at most 20 subroutine addresses;
4. reserve 32 tables of 40 bytes in RAM, the **vectors**;
5. transform each call into an indirect call through the RAM vector;
6. at boot, copy the table of each chip into the vectors, then jump to the main program.

A fix now touches only one or two chips. Free sockets become feature slots: insert the chip, the menu appears, binding happens by itself. Remote patching becomes possible: redirect a vector to empty RAM and type the subroutine in hexadecimal (p. 309).

"We had made the chips independently deployable. We had invented polymorphic dispatch. We had invented objects." (p. 308). Martin immediately adds the limit: no knowledge of object principles, no separation between interface and business rules (p. 309). The pattern preceded the principle. The constraint — an EPROM that cannot be rewritten — imposed **late binding**, and late binding is the essence of architecture.

### 3.4 SAC: locked code and the modem hack (p. 309-311)

The SAC is a monolith of 60,000 lines of M365 assembly, on a homegrown non-preemptive polling scheduler, MPS. The M365 has no hardware stack: task variables are swapped at each context switch, shared variables are protected by locks and semaphores; reentrancy and races are permanent (p. 310). Device and interface control is isolated nowhere: modem code is spread throughout the business code, down to the bit level.

The code that decides which line of business to send — central office, cable, drop — is written by "someone who was very bright, but a terrible communicator" (p. 310). Nobody understands it; every evolution breaks it; it carries a major economic benefit. Management locks it: "That code became officially rigid." (p. 310). The lesson is not aesthetic. A module one no longer dares modify signals a boundary that has failed, and locking it is the admission that the product can no longer evolve there.

The second disaster is the modem. The team gets new hardware, but the designer ignores the plea: the new modem is "entirely, and completely, different" (p. 311). Old and new coexist, and hundreds of places in the code manipulate modems. For want of better, a single subroutine writing to the serial bus learns to recognize the patterns of the old modem and translate them into sequences of addresses, timings and bit positions for the new one. "It was the worst hack imaginable." (p. 311).

The hack is centralized, which gives it the appearance of an adapter; but it is placed too low, in transport, and must understand **sequences** of commands. The boundary is drawn after the fact, at the wrong level. The explicit lesson: isolate hardware from business rules and abstract interfaces (p. 311).

### 3.5 The grand redesign and the European fork (p. 311-313)

Homegrown minicomputers go out of fashion, and the SAC architecture is bad. Management launches a rewrite in C under UNIX on 8086. The first "Tiger Team" fails completely after two or three person-years and delivers nothing. The second attempt, around 1982, targets a homegrown 80286, "Deep Thought". The project lasts for years; Martin thinks he left the company before any deployment, and is not sure it ever happened (p. 312).

The reason is structural: "it is very difficult for a redesign team to catch up with a large staff of programmers who are actively maintaining the old system" (p. 312). Legacy moves while the rewrite advances; the target moves faster than the new system.

Europe adds a second divergence. Sales precede the rewrite; old M365s are deployed in the United Kingdom, where exchanges, the organization of lines of business and bureaucracies differ. Lacking a transatlantic network, a good programmer forks the code. Bugs are fixed on both sides, modules have diverged, fixes are no longer portable. A high-speed line is installed; reunification fails "the first, second, and third times" (p. 313), despite "remarkably similar" baselines. The Tiger Team must also manage the dichotomy.

A fork is not an architecture boundary: it is an organizational boundary that became a code boundary. It is paid in compound interest, and similarity is not enough to reunify what continuous divergence has separated.

### 3.6 DLU/DRU: two equally effective architectures (p. 318-319)

Terminals must be moved away from the SAC, which assumes a local proprietary serial bus; 300 bps modems are not enough, and fast modems require a conditioned line. The DLU impersonates a terminal management board in the SAC chassis and multiplexes characters onto a conditioned 9600 bps link; the DRU demultiplexes at the remote site. Homegrown protocol: communication standards were not freely available at the time.

Two developers, two styles. The DLU is a **dataflow**: each task does a narrow job and passes its output to the next through a queue; queues split and merge, like an assembly line. The DRU is the opposite: one task per terminal, no queues, each task does all the work for its terminal, like so many complete craftsmen. Both work.

"Software architectures can be wildly different, yet equally effective." (p. 319). The lesson concerns the local organization of components, not the direction of dependencies. The book does not say the dependency rule is optional; it says the shape of components is not unique.

### 3.7 ER and CDS: services, externalized state, FLD (p. 322-326)

ER, in 1983, is an automatic telephone receptionist: 80286 "Deep Thought", C, MP/M-86; voice boards are 80186s in assembly, one per line, linked by shared memory. The architecture is **service oriented** before the term: one listening process per line, one manager process per state, messages passing through disk files. Services are independently deployable, with their own domain of responsibility; high- and low-level processes, dependencies often in the right direction. Yet it is neither a plugin nor "clean" in the book's sense (p. 323). The patent application is abandoned; the competitor who filed three months after them takes it, and the voicemail market is lost.

CDS takes up ER for dispatcher scheduling. The state machine of a ticket is much richer: it is **externalized** in a text file, each transition starts a process, and the flow changes without code — the Open-Closed Principle in action. Martin sees hot-swapping and BPEL before its time (p. 325). Disk files being too slow, services exchange through shared memory indexed by name, the **3DBB**. Since each MP/M process lives in its own partition, data cannot contain pointers: only strings pass.

Tickets arrive in semi-free text, with thousands of `/` codes, typos and human formats. One must parse, correct and read the result over the phone. Martin invents on a plane the **FLD**, Field Labeled Data: binary trees associating names with data, hierarchical and recursive, queryable through a simple API and serializable into strings for the 3DBB (p. 326). "So, micro-services communicating through shared memory analog of sockets using an XML analog—in 1985." And the conclusion: "There is nothing new under the Sun." (p. 326).

The nuance counts: these services run on a single MP/M machine, not on a network. The analogy is structural — decomposition, externalized state, message exchange — and the constraints are those of partitions, not those of a distributed network. What has aged is transport; what remains is the split.

### 3.8 ROSE: layers are not enough (p. 329-331)

In 1990, Martin joins Rational for ROSE, the Booch diagram drawing tool. The product has a real architecture: genuine layers, controlled dependencies, a system deliverable, developable and deployable independently (p. 329).

But the rule is not the book's: "We did not point our dependencies toward high-level policies." (p. 330). Dependencies follow the flow of control — the graphical interface points to the representation, which points to manipulation rules, which point to the database. The database was supposed to be a detail; it becomes an **object-oriented** database, "a big, slow, intrusive, expensive third-party framework" (p. 330-331), which hampers the project at every level.

The main fault is over-architecture: too many layers, each with its communication overhead, and productivity collapsing. After person-years and two lukewarm versions, the tool is abandoned and replaced by a small application written by a Wisconsin team. "Great architectures sometimes lead to great failures." "Architecture must be flexible enough to adapt to the size of the problem." (p. 331).

ROSE is the indispensable counterexample. It proves that well-made layers are not enough: without the dependency rule, the hierarchy of layers becomes a hierarchy of causes, and the database becomes the policy. It also proves that an architecture must be sized to the problem, not to the imaginary enterprise.

### 3.9 Architects Registry: reusable after usable (p. 331-333)

ETS and NCARB want to automate the architect exam: 18 vignettes, each with a graphical design application and a grading application, 36 programs. The gestures of the 18 GUIs resemble each other, as do the mathematics of the 18 grading applications. Martin and Jim Newkirk promise a reusable framework: a long effort on the first application, then one every few weeks.

"Vignette Grande", the most complex, takes a year: 45,000 lines of framework and 6,000 lines of application. The framework is not reusable; there are "subtle frictions" (p. 332). Delivery is renegotiated. New attempt: the framework is set aside, four vignettes are written simultaneously, reusing ideas and code from the old one. Another year, another 45,000 lines of framework, plus four applications of 3,000 to 6,000 lines. Then the next four come out every few weeks, as promised.

The dependencies conform to the rule, even in statically linked C++, where the notion of plugin does not exist in people's minds: the GUI vignettes are plugins of the framework, the high-level GUI policy is in the framework, the vignette code is only glue. For grading, the relationship is inverted: the grading policy is in the vignette, and the grading framework plugs into the vignette (p. 333). Direction counts, not the loading mechanism.

"You can't make a reusable framework until you first make a usable framework." And: "Reusable frameworks require that they be built in concert with several reusing applications." (p. 333). The first framework is not a pure waste: ideas and code were reused. It is tuition. Reusability is an empirical property, observed across several applications, not an intention declared on the first one.

---

## 4. What survived, what was thrown away

| Element | Project | Outcome | Reason | Page |
|---|---|---|---|---|
| Overlay and preemptive swap | Minicomputer | thrown away | memory ceases to be the constraint | 299-300 |
| Character output boundary | Minicomputer | survived | the principle, not the mechanism | 300 |
| Startup by fixed address | Minicomputer | thrown away | replaced by linkers and ABIs | 301 |
| Trim DSL | Laser Trim | survived as an idea | a business language is better than assembly | 303-304 |
| `SPI` assimilated to `Thread.yield()` | Aluminum | survived as an equivalent | reusable scheduling primitive | 305 |
| COLT/SAC separation | 4-Tel | survived | boundary of deployment and economics | 306 |
| Vector tables in RAM | 4-Tel Micro | survived | polymorphic dispatch and late binding | 308 |
| Plugin chips and dial-up patching | 4-Tel Micro | survived | independent deployment of features | 308-309 |
| Locked dispatch code | SAC | thrown away | incomprehensible, hence unmodifiable | 310 |
| Modem translation hack | SAC | thrown away | the lesson of hardware abstraction remains | 311 |
| 60,000-line monolith | SAC | thrown away | no isolation of hardware or UI | 309-311 |
| Tiger Team and "Deep Thought" | SAC | thrown away | nothing delivered, then years of delay | 312 |
| British fork | SAC | thrown away | reunification failed three times | 313 |
| Embedded UNIFY SQL | VRS | thrown away | coupling to vendor and its API | 321-322 |
| Services through disk files | ER | replaced | too slow for fast transitions | 323-325 |
| 3DBB | CDS | thrown away | partitions without pointers, strings only | 325 |
| FLD | CDS | survived | equivalent of XML or JSON before its time | 326 |
| ROSE layers | ROSE | thrown away | dependencies toward the database, over-architecture | 330-331 |
| Framework for the 36 vignettes | Architects Registry | survived after rewrite | reusable from four applications | 332-333 |

The divide is not between good and bad hardware. What survives is always a **direction** or a **design constraint**; what is thrown away is always a **mechanism tied to a machine, a vendor or a fad**. The "survived" and "thrown away" rows do not say the same thing: one keeps a direction, the other abandons a mechanism.

---

## 5. Decision table

| Decision of the time | Constraint | What made it right | What made it obsolete | Page |
|---|---|---|---|---|
| Write everything: supervisor, drivers, applications | neither OS nor file system | total control, system delivered in 8 or 9 months | standard OS, libraries and frameworks | 299-300 |
| Overlay and preemptive swap | 32K of memory | run several terminals in 32K | memory became abundant | 300 |
| Jump to a fixed address | no linker or ABI | dependency inversion without types | linkers, ABIs, dynamic loaders | 301 |
| Separate dialing/measurement from analysis/reports | 300 baud, expensive memory | fast screens, lighter COLT | fast CPUs and local networks | 306 |
| 32 chips under 1K and RAM vectors | 30 EPROMs to replace | fixing only one or two chips | flash, OTA updates | 307-308 |
| Lock the dispatch code | critical revenue, incomprehensible code | protect the existing function | the product can no longer evolve | 310 |
| Translate bits from the old modem | two modems coexist | avoid hundreds of flags | real hardware abstraction | 311 |
| Fork the code for Europe | no transatlantic network | deliver quickly to a new market | high-speed line and configuration | 312-313 |
| Services communicating through disk files | MP/M, no shared memory | simplicity and decoupling | latency of state transitions | 323 |
| 3DBB indexed by name | MP/M partitions without pointers | fast exchange of strings between processes | real shared memory, objects | 325 |
| Serialized FLD | 3DBB stores only strings | rich transportable structures | native JSON and XML | 326 |
| Object-oriented database | the object ideal of the time | transparent object persistence | slowness, cost, intrusion | 330-331 |
| One framework for 36 applications | 36 very similar applications | factor out gestures and mathematics | four applications are needed to make it reusable | 332-333 |

Each row is right in its context and wrong outside it. A decision is not condemned because it has aged; it is condemned when it outlives the constraint that justified it. That is why the useful question is not "what is the right architecture?" but "which constraint does this decision still serve?".

---

## Warning signs

- The boundary copies hardware, the service or the organization chart instead of separating policies (p. 300-301, 316).
- A module is "locked" because nobody understands it anymore (p. 310).
- Control of a device is repeated in hundreds of places, down to the bit level (p. 310-311).
- SQL and proprietary calls are spread through the body of the code (p. 321).
- Two codebases have diverged and one believes they can be reunified because they look alike (p. 313).
- A total redesign begins by failing completely, then lasts for years (p. 312).
- There are more layers than the problem requires, each with its communication cost (p. 331).
- A framework is declared reusable before having served several applications (p. 332).
- A boundary is discovered too late, when the topology of the product changes (p. 316).
- A technology is chosen because it is "cool" — SQL, object database — and not because it serves policy (p. 321, 330).

## What the appendix forbids

- Calling a simple separation of machines or technologies a "boundary".
- Letting hardware, the database or a vendor dictate business policy.
- Accepting that a module remains incomprehensible: locking it is a failure, not risk management.
- Launching a total rewrite to escape a legacy that keeps moving.
- Over-architecting a problem whose size only calls for a desktop tool.
- Promising the reusability of a framework before having tested it on several applications.
- Believing that a boundary drawn for today's topology will remain right when the topology changes.

## What the appendix teaches

1. **A boundary is a policy decision.** (p. 300-301) The two Minicomputer boundaries do not follow hardware: one follows the flow of control, the other goes against it. They are decisions about what each party is allowed to know.

2. **A missed boundary is paid for in years.** (p. 316) COLT mixed dialing and measurement as early as 1976; the separation becomes obvious when copper shortens. The cost is not the redesign, it is the time during which the wrong boundary was exploited.

3. **The direction of dependencies survives the mechanism.** (p. 301, 308) The fixed address and the RAM vectors are dead; inversion and late binding remain. The mechanism is a detail of its era, the direction is the architecture.

4. **Hardware and the database are details.** (p. 311, 322) The modem hack and UNIFY's embedded SQL show the same thing: coupling the business to a detail ends up giving the detail the role of policy. The bill arrives when the detail changes.

5. **Incomprehensible code become rigid.** (p. 310) Locking dispatch is not a security measure; it is the acknowledgment that the code has ceased to be modifiable. Code cleanliness is an economic property.

6. **A total redesign loses against maintenance.** (p. 312) The old system keeps moving forward with a large team; the new one must catch a moving target. Rewriting is not forbidden, but it must be faster than the drift of legacy.

7. **Over-architecture is a sizing failure.** (p. 331) ROSE had real layers, but dependencies turned toward the database and too many levels. An architecture must be flexible enough for the size of the problem, not for the dreamed-of enterprise.

8. **Reusable is observed after use.** (p. 333) Two frameworks of 45,000 lines, the second time with four applications written together. Reuse is not designed in the abstract; it is discovered by reusing.
