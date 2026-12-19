# Chapters 12 to 14 — Component principles (p. 105-140)

A component is "the granule of deployment" (p. 105): the jar file, the gem, the DLL, the aggregate of binaries or source files deployed together. This apparently technical definition governs everything else. What is deployed together is versioned together (REP), reused together (CRP), and cannot form a cycle with what it depends on (ADP).

The six principles fall into two families:

- **cohesion** — which classes go into which component: REP, CCP, CRP (p. 112);
- **coupling** — which relations to allow between components: ADP, SDP, SAP (p. 119, 126, 132).

These are not rules but **tensions**. Martin says so in three ways: the cohesion principles "tend to fight each other" (p. 116); the balance is "almost always dynamic" and the split valid today may no longer be valid next year (p. 118); coupling is subject to forces that are "technical, political, and volatile" (p. 119). Finally, the metrics of chapter 14 are not verdicts: "a metric is not a god; it is merely a measurement against an arbitrary standard" (p. 139).

Consequence for an agent: there is no universal component diagram to produce. There are **decision criteria** and **signals of drift**.

---

## 1. What is a component? (p. 105-111)

> "Components are the units of deployment." (p. 105)

They are "the smallest entities that can be deployed as part of a system" (p. 105). The form varies: jar in Java, gem in Ruby, DLL in .NET, an aggregation of binary files in compiled languages, an aggregation of source files in interpreted languages. The criterion is constant: it is the **granule of deployment**.

Three deployment modes coexist (p. 105):

| Mode | Example | Consequence |
|---|---|---|
| Linked into a single executable | components linked at build time | the component remains a unit of design, not of release |
| Aggregated into an archive | `.war` | deployment is collective, release is collective |
| Deployed separately | `.jar`, `.dll`, `.exe`, plugins | independent release and adoption |

The property that matters is not the actual mode, but the **ability**: "well-designed components always retain the ability to be independently deployable" (p. 105), and therefore *independently developable*. A component that cannot be deployed alone also freezes its development: every change forces everything else to be redeployed.

### Why history matters

Chapter 12 is a technical narrative, not nostalgia. It explains why the component became the unit of release.

| Era | Constraint | Mechanism | What it settles | Page |
|---|---|---|---|---|
| Beginnings | expensive memory, non-relocatable programs | `origin` / `*200`: the program is loaded at a fixed address; the library is copied **as source** | nothing: everything is recompiled together, for hours | 106-107 |
| Separation | multi-pass compiler, insufficient memory | library compiled separately, loaded at a known address (2000 octal); symbol table | compilation time; but the application must fit between 0000 and 1777 octal | 107-108 |
| Overflow | application and library too large | split into two segments, library moved to 7000 octal | nothing durable: fragmentation starts again | 108 |
| Relocatability | permanent fragmentation | relocatable binary + loader that adds the load address | loading at the chosen address, only the useful functions | 108-109 |
| Linking | many libraries, magnetic tapes | *external references* / *external definitions*, then linking loader | symbol resolution at load time | 109 |
| 1970s | linkers too slow (over an hour) | separation of link / load: the linker produces a linked relocatable | slow link once, fast load afterwards | 109 |
| 1980s | C, `.c` → `.o` → linker | separate compilation, final link | turnaround back to an hour or more | 109-110 |
| Mid-1990s | Moore: fast disks, cheap RAM, 1 MHz → 100 MHz | link in a few seconds | Active-X, shared libraries, beginnings of `.jar`; birth of the plugin | 110 |

Murphy's law as formulated by Martin summarizes the period: "Programs will grow to fill all available compile and link time" (p. 110). Moore eventually wins the race, but only for a time: the book's footnote recalls that the law held until around 2000, then stopped "cold" for clock frequencies (p. 111).

Today, a Minecraft mod is a `.jar` dropped into a folder, a Resharper plugin is a DLL copied into Visual Studio (p. 110). What was an engineering feat has become "the casual default" (p. 110-111).

### What history teaches

1. A component is defined neither by its size nor by its function, but by its **unit of deployment** (p. 105).
2. The reason for splitting is economic: reduce cycle time, allow one team to deliver without blocking others (p. 109-110).
3. A component must be **replaceable** without rebuilding the world: this is the property that the coupling principles protect.
4. Component structure is historical and contingent; it is not deducible from the functional organization chart (p. 126).

---

## 2. Cohesion — which classes go together (p. 112-118)

The question is asked up front: "Which classes belong in which components?" (p. 112). For a long time the answer was ad hoc, based "almost entirely on context". The three principles do not give a formula, but three forces to balance.

### 2.1 REP — Reuse/Release Equivalence Principle

> "The granule of reuse is the granule of release." (p. 113)

The starting observation is that of module management tools — Maven, Leiningen, RVM — and the age of reuse (p. 113). A component that is not **tracked by a release process** and given a version number is not reused. The reason is not only compatibility:

- developers must know **when** a new release arrives and **what it changes**;
- it is normal to be alerted of a release and to decide, given the changes, to **stay on the old one**;
- the process must therefore produce notifications and release documentation to allow an informed decision (p. 113).

On the design side, REP requires that the classes of a component form a coherent group, with a common theme or purpose, and that they be **releasable together**: same version number, same tracking, same documentation (p. 113).

Martin acknowledges the weakness of the statement: saying that this must "make sense" to the author and users is "waving your hands in the air" (p. 113-114). But violations are easy to detect: they do not make sense to users, and users know it (p. 114). CCP and CRP define the principle **negatively**, by saying what must be separated.

### 2.2 CCP — Common Closure Principle

> "Gather into components those classes that change for the same reasons and at the same times." (p. 114)
>
> "Separate into different components those classes that change at different times and for different reasons." (p. 114)

This is SRP transposed to components: a component must not have several reasons to change (p. 114). The justification is an explicit trade-off: "For most applications, maintainability is more important than reusability" (p. 114). If the code must change, it is better that all changes fall into **a single** component:

- only the modified component is redeployed;
- components that do not depend on it need neither be revalidated nor redeployed (p. 114);
- the burden of release, revalidation and redeployment is minimized.

The practical criterion: if two classes are so tightly bound, physically or conceptually, that they **always** change together, they belong in the same component (p. 114).

CCP is also the "closure" side of OCP. Since 100% closure is impossible, it must be **strategic**: classes are closed to the most frequent, expected or already experienced changes (p. 114-115). CCP amplifies this choice by gathering classes closed to the **same types** of changes, so that a new requirement remains confined to a minimal number of components (p. 115).

Formula common to SRP and CCP: "Gather together those things that change at the same times and for the same reasons" (p. 115) — and separate what changes at different times or for different reasons.

### 2.3 CRP — Common Reuse Principle

> "Don't force users of a component to depend on things they don't need." (p. 115)

Classes and modules that are reused together belong to the same component (p. 115). Classes are rarely reused in isolation: they collaborate with other classes of the same reusable abstraction, and many dependencies **internal** to the component are expected. The canonical example is the container class and its iterators (p. 115).

CRP mainly says what must **not** be put together. As soon as a component uses another, the dependency exists at the component level: using a single class of a component is enough to depend on the whole component (p. 115). Therefore:

- with every change to the used component, the using component will probably have to adapt;
- even without adaptation, it will have to be recompiled, revalidated and redeployed;
- this holds even if it does not care about the change (p. 115-116).

Hence the criterion of **inseparable** classes: one wants to depend on every class of the component, or on none. "The CRP says that classes that are not tightly bound to each other should not be in the same component" (p. 116). CRP is more prescriptive about separations than about groupings.

The link with ISP is explicit: "The CRP is the generic version of the ISP" (p. 116). ISP says not to depend on a class of which one does not use all the methods; CRP says not to depend on a component of which one does not use all the classes. Both come down to: "Don't depend on things you don't need" (p. 116).

### 2.4 The tension triangle

```
                    REP
                   /   \
             (a)  /     \  (b)
                 /       \
              CCP ------- CRP
                    (c)
```

- (a) **REP–CCP**: abandon CRP → too many unnecessary releases (p. 117).
- (b) **REP–CRP**: abandon CCP → too many components affected by a simple change (p. 117).
- (c) **CCP–CRP**: abandon REP → consequence not spelled out in the text; figure 13.1 is an image, this edge remains [texte illisible].

The three statements of the triangle:

1. REP and CCP are **inclusive** — they make components grow — while CRP is **exclusive** — it makes them shrink; the triangle materializes this opposition (p. 116).
2. Each edge carries the **cost of abandoning the principle at the opposite vertex**, and the book explicitly documents only two of them (p. 117).
3. The right point is not fixed: it must answer the team's **current** concerns, while knowing they will change (p. 117).

### 2.5 Choosing according to maturity

The book gives a typical chronology, and it is perhaps its most operational advice:

- **Start of a project**: CCP dominates REP, because *develop-ability* — the ease of evolving the project while building it — matters more than reuse (p. 117).
- **Project maturing**: other projects begin to depend on it; the cursor slides toward REP (p. 117).
- **In practice**: projects start from the pole where the only sacrifice is reuse, then move toward REP as they are reused (p. 117).

Component structure therefore varies with time and maturity. It has "more to do with the way that project is developed and used, than with what the project actually does" (p. 117). Conclusion of the chapter: cohesion is no longer "a module does one thing"; it is a dynamic compromise between reusability and develop-ability, and the split "will likely jitter and evolve" (p. 117-118).

---

## 3. Coupling — which dependencies to allow (p. 119-139)

Three principles, one same goal: isolate volatility. The forces at play are "technical, political, and volatile" (p. 119), and the balance is between develop-ability and logical design.

### 3.1 ADP — Acyclic Dependencies Principle

> "Allow no cycles in the component dependency graph." (p. 119)

**The symptom** is told before the rule: work all day, go home, come back the next day and find that "your stuff no longer works" because a colleague who stayed later modified what you depend on (p. 119-120). Martin calls it the "morning after syndrome" (p. 120).

The phenomenon is benign on a small project; it becomes a nightmare as the team grows: weeks pass without a stable version being buildable, everyone modifying their code to follow the changes of others (p. 120).

**The first historical solution** is the *weekly build*: four days of isolation on private copies, integration on Friday (p. 120). Its advantage is real — four days out of five in an isolated world — and so is its cost: the Friday integration penalty. As the project grows, integration spills over into Saturday, then starts on Thursday, then slides to midweek; the development/integration *duty cycle* drops, efficiency drops, one moves to a biweekly build, then to crisis: lengthening the cycle increases risk and loses fast feedback (p. 120-121).

**The second solution** is ADP. The environment is partitioned into **releasable components**, units of work for a developer or a team:

- a team finishes a component, gives it a release number and deposits it in a shared directory;
- it continues to modify it in its private area; others use the **released** version;
- each team decides **when** to adopt a new release; nobody is at the mercy of others;
- integration happens in small increments, without a single rendezvous point (p. 121).

For this process to work, the dependency structure must be **managed**: "There can be no cycles" (p. 121). A cycle reintroduces the morning after syndrome.

**The healthy graph** is a directed acyclic graph (DAG): components = nodes, dependencies = directed edges (p. 121-122). Its properties are directly operational:

| Question | Answer in a DAG | Page |
|---|---|---|
| Who is affected by a release of `Presenters`? | follow the arrows upward: `View` and `Main` | 122 |
| Does a release of `Main` affect the others? | no: nobody depends on `Main` | 122 |
| Can `Presenters` be tested alone? | yes, with `Interactors` and `Entities` only | 122 |
| In what order should components be built and published? | from bottom to top: `Entities`, `Database`, `Interactors`, `Presenters`, `View`, `Controllers`, `Authorizer`, `Main` | 122-123 |

**What a cycle breaks.** A new requirement makes `User`, in `Entities`, use `Permissions`, in `Authorizer` (p. 123). Then:

- `Database`, which must be compatible with `Entities`, must also be compatible with `Authorizer`, which depends on `Interactors`: the release becomes much more difficult;
- `Entities`, `Authorizer` and `Interactors` effectively become **a single big component**, with the morning after syndrome for all their developers (p. 123);
- testing `Entities` requires building and integrating `Authorizer` and `Interactors` (p. 123);
- the build order becomes indeterminate — "there probably is no correct order" — with serious problems in languages like Java that read declarations from compiled binaries (p. 124);
- build problems grow "geometrically with the number of modules" (p. 124).

This explains a common phenomenon: why must so many libraries be included to test a single class? Because the graph contains cycles (p. 124).

**Breaking a cycle** is always possible; two main mechanisms (p. 124-125):

1. **Apply DIP**: create in `Entities` an interface containing the methods `User` needs, and have `Authorizer` implement it. The `Entities → Authorizer` dependency is inverted, the cycle disappears.
2. **Create a new component** on which `Entities` and `Authorizer` both depend, and move the shared class or classes there.

**Acknowledged consequence**: component structure is volatile. It "jitters and grows" with requirements; it must be monitored continuously, and each broken cycle may add a component (p. 125).

**A more radical consequence**: "The component structure cannot be designed from the top down" (p. 125). One intuitively expects a coarse-grained split to be a high-level functional decomposition; that is false. A component dependency diagram has very little to do with the description of the application's function: it is "a map to the buildability and maintainability of the application" (p. 126). At the beginning there is nothing to build or maintain, so no need for a map; the structure emerges as modules accumulate.

What drives this emergence:

- keep changes localized → SRP and CCP (p. 126);
- **isolate volatility**: cosmetic changes to the interface must not touch business rules, adding a report must not touch high-level policies (p. 126);
- when reuse becomes a stake, CRP influences composition (p. 126);
- when cycles appear, ADP breaks them and the graph deforms (p. 126).

Designing the structure before the classes would fail: one would ignore common closure, see no reusable element, and almost certainly create cycles (p. 126).

### 3.2 SDP — Stable Dependencies Principle

> "Depend in the direction of stability." (p. 126)

A design cannot be entirely static: some volatility is necessary for it to remain maintainable (p. 126). CCP creates components sensitive to certain changes and immune to others; some are **designed** to be volatile, and are expected to change. The rule follows:

- a volatile component must not serve as a dependency for a component **difficult to change**;
- otherwise, the volatile one also becomes difficult to change (p. 127).

This is the "perversity" of software: a module designed to be easy to change becomes hard to change as soon as someone "simply hangs a dependency on it", without a single line of its code changing (p. 127).

**Stability does not mean frequency of change.** A coin standing on its edge does not change, but it is not stable: the slightest shock knocks it over (p. 127). Stability is measured by the **work required to change**: a table is stable, a coin on its edge is not. In software, the factor retained is the number of components that depend on the component: many incoming dependencies = much work to reconcile a change = high stability (p. 127).

| Component | Dependents | Outgoing dependencies | Qualifier | Page |
|---|---|---|---|---|
| `X` | 3 | 0 | *responsible* and *independent*: very stable | 127-128 |
| `Y` | 0 | 3 | *irresponsible* and *dependent*: very unstable | 128 |

**Positional metrics** (p. 128-129):

- **Fan-in**: number of classes **outside** the component that depend on classes **inside** the component.
- **Fan-out**: number of classes **inside** the component that depend on classes **outside** the component.
- **I** (instability): `I = Fan-out ÷ (Fan-in + Fan-out)`, in `[0, 1]`.

`I = 0`: maximally stable component (many dependents, no outgoing dependency). `I = 1`: maximally unstable (no dependents, outgoing dependencies) (p. 129). The book's example: `Cc` has a fan-in of 3 and a fan-out of 1, so `I = 1/4` (p. 129). In C++, one counts `#include`; in Java, `import` and qualified names; the calculation is simpler with one class per file (p. 129).

**The rule**: the `I` of a component must be **greater** than the `I` of the components it depends on; `I` values must **decrease** in the direction of dependencies (p. 130).

**Not everything must be stable.** A system whose components were all maximally stable would be unchangeable (p. 130). The ideal configuration places changing components at the top and the stable component at the bottom; by convention, any arrow pointing **upward** violates SDP — and, later, ADP (p. 130).

**The typical violation**: `Flexible` is designed to be easy to change, hence unstable; a developer of `Stable` adds a dependency from `Stable` to `Flexible`. Since the `I` of `Stable` is much smaller than that of `Flexible`, the latter loses its ease of change (p. 131).

**The fix** also goes through DIP: if `U` (in `Stable`) needs `C` (in `Flexible`), one creates an interface `US` in a component `UServer`, declaring the methods `U` needs, and `C` implements it (p. 131-132). Both components then depend on `UServer`, whose `I = 0`, and `Flexible` regains `I = 1`. All dependencies go in the direction of decreasing `I` (p. 132).

**Abstract components**: a component that contains only an interface, with no executable code, may surprise; yet it is a "very common, and necessary" tactic in Java or C# (p. 132). These very stable components are ideal targets for less stable components. In Ruby or Python, they do not exist — nor do the dependencies that would target them: dependency inversion there requires neither declaration nor interface inheritance (p. 132).

### 3.3 SAP — Stable Abstractions Principle

> "A component should be as abstract as it is stable." (p. 132)

The problem SAP solves is that of high-level policies. They must not change often; they are therefore placed in stable components (`I = 0`). But a stable component is difficult to change: how to remain flexible? The answer is in OCP — abstract classes, extensible without modification (p. 133).

- A **stable** component must be **abstract**, so that its stability does not prevent its extension.
- An **unstable** component must be **concrete**, since its instability makes it easy to change the concrete code it contains (p. 133).

**SDP + SAP = DIP for components** (p. 133). SDP says that dependencies go toward stability; SAP says that stability implies abstraction; therefore dependencies go toward abstraction. Nuance: DIP speaks of classes, and a class is abstract or it is not; the SDP/SAP pair speaks of components, which can be **partially** abstract and **partially** stable (p. 133).

**Metric A** (p. 134): `Nc` = number of classes in the component, `Na` = number of abstract classes and interfaces, `A = Na ÷ Nc`, in `[0, 1]`. `A = 0`: no abstraction; `A = 1`: only abstractions.

**The Main Sequence.** Plotting `A` on the ordinate and `I` on the abscissa, the two good extremes are `(0, 1)` — stable and abstract — and `(1, 0)` — unstable and concrete (p. 134). Not all components are at the extremes: an abstract class that derives from another abstract class is maximally abstract but not maximally stable, since it has a dependency (p. 134-135). One therefore infers a **line of reasonable positions** by first identifying the zones to avoid (p. 135).

| Zone | Position | Defect | Example | Page |
|---|---|---|---|---|
| **Zone of Pain** | near `(0, 0)`: stable and concrete | rigid: neither extensible (not abstract) nor modifiable (too stable) | database schema; concrete utility library | 135-136 |
| **Zone of Uselessness** | near `(1, 1)`: abstract with no dependent | useless: abstractions nobody implements | abandoned abstract classes | 136 |

Important nuance on the Zone of Pain: it hurts only if the component is **volatile**. A concrete utility library can have an `I` of 1 and remain non-volatile; `String` is the example: all its classes are concrete, but it is so commonly used that changing it would create chaos (p. 135-136). Nobody wants to change it, so it is harmless at `(0, 0)`. Volatility is an implicit third axis; the figure shows only the most painful plane, where volatility = 1 (p. 136).

The **Main Sequence** is the line joining `(1, 0)` and `(0, 1)`, the locus of points farthest from the two zones (p. 136). A component on it is neither "too abstract for its stability", nor "too unstable for its abstraction": others depend on it to the extent that it is abstract, and it depends on others to the extent that it is concrete. Good architects place most of their components at the extremes; a small fraction remains in the middle, and must be **on** or **near** the line (p. 136-137).

**Metric D**: `D = |A + I – 1|`, in `[0, 1]`. `D = 0`: on the Main Sequence; `D = 1`: as far as possible (p. 137). A component whose `D` is not close to zero deserves re-examination. One can also analyze the distribution: mean and variance close to zero for a compliant design; the variance provides control limits and flags "exceptional" components (p. 137).

The book gives two readings of the same tool:

- **the scatter plot**: most components follow the line, a few are more than one standard deviation away (`Z = 1`) — either very abstract with few dependents, or very concrete with many dependents (p. 137);
- **the time series**: plot `D` per component over releases. The `Payroll` example shows strange dependencies accumulating; with a control threshold at `D = 0.1`, the point `R2.1` exceeds the limit and deserves investigation (p. 138).

Conclusion of the chapter, to keep as a safeguard: these metrics measure conformity to a "good" pattern of dependencies and abstractions, based on experience, but they remain imperfect. "A metric is not a god" (p. 139).

---

## Table of the six principles

| Acronym | Name | What it protects | What it costs | Page |
|---|---|---|---|---|
| **REP** | Reuse/Release Equivalence | the user's informed decision: versions, changes, compatibility | a full release process: numbers, notes, notifications | 113-114 |
| **CCP** | Common Closure | localization of changes; a single component to redeploy | larger components, hence less reusable | 114-115 |
| **CRP** | Common Reuse | absence of unnecessary dependencies and redeployments | smaller and more numerous components, hence more releases | 115-116 |
| **ADP** | Acyclic Dependencies | testability, build order, team autonomy | work to break cycles and additional components | 119-125 |
| **SDP** | Stable Dependencies | ease of change of volatile components | abstractions and interface components to invert | 126-132 |
| **SAP** | Stable Abstractions | extensibility of stable components | abstraction to maintain; risk of abstractions without implementation | 132-139 |

## Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| A component is a folder of classes with no theme or version | REP violation; users cannot decide to adopt it | 113-114 |
| Two classes always change together but live in two components | CCP requires gathering them | 114 |
| A simple requirement touches five components | CCP did not play its role; closure is not strategic | 115, 117 |
| A component forces its clients to include unused classes | CRP violation; unnecessary redeployments | 115-116 |
| Two teams block each other on the same releases | Morning after syndrome; cycle or absence of releasable components | 120 |
| Testing a component requires building three others | Cycle in the dependency graph | 123-124 |
| The build order cannot be determined | Cycle; problem aggravated in Java | 124 |
| The component graph has been frozen since the start of the project | The structure cannot be designed top-down | 125-126 |
| A stable component depends on a volatile component | SDP violation; the volatile one becomes hard to change | 131 |
| All the arrows in the graph point upward | Inverse of the ideal configuration; SDP and ADP violated | 130 |
| A stable and concrete component (`I = 0`, `A = 0`) | Zone of Pain, if the component is volatile | 135-136 |
| An abstract component with no dependent (`I = 1`, `A = 1`) | Zone of Uselessness; dead abstractions | 136 |
| `D` above 0.1, or drifting over several releases | Component off the Main Sequence; to be re-examined | 137-138 |
| The metrics are used to rank teams | "A metric is not a god"; they measure, they do not judge | 139 |

## What the book forbids

- **Treating a component as a mere grouping of classes**, without theme, version or release documentation (p. 113).
- **Sacrificing maintainability to reuse at the start of a project**: CCP then takes precedence over REP (p. 117).
- **Leaving a cycle in the dependency graph**: it reintroduces the morning after syndrome (p. 119, 121).
- **Designing the component structure top-down, before the classes**: it emerges and must be monitored (p. 125-126).
- **Making a stable component depend on a volatile component** (p. 127, 131).
- **Making all components stable**: the system would become unchangeable (p. 130).
- **Placing high-level policies in unstable components** (p. 133).
- **Creating an interface component by reflex in a dynamic language**: the tactic is specific to static languages and has no object there (p. 132).
- **Taking the `I`, `A`, `D` metrics as verdicts**: they are "imperfect, at best" (p. 139).

## Extraction note

- p. 135: "Figure 11.13" — read **14.13** (wrong numbering in the file).
- p. 129: "depenencies" (read *dependencies*) and "Fan-ou t" split by the layout.
- p. 132: "since it its instability" — read *since its instability*; the text alternates "UServer" (component) and "UService" (same component) — read `UServer`.
- p. 126: "have very little do to do" — read *very little to do*.
- p. 139, note 1: `Fan-out` / `Fan-in` were previously called `Ce` / `Ca` (*Efferent* / *Afferent*); note 3: `D` was called `D′`.
- p. 111, note 3: Moore's law held until around 2000, then stopped for clock frequencies — a nuance by the author, not a correction.
