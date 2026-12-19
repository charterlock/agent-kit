# Clean Architecture — quick reference

Summary written by the kit from parts III to VI of the book. **This is not a chapter of the book**: the cited pages (`p. 197`) refer to the **PDF page**, as in the other files of this folder (see `00-index.md`).

The `clean-architecture` skill loads this file on demand: it carries the detail (anatomy and cost of a boundary, component principles, SOLID, Screaming Architecture, Humble Object, details, warning signs, checklist, full refusals). The section numbering is that of the old `SKILL.md`, so that the `clean-architecture` § N references remain valid; sections 1, 2, 10 and 12 remain in the skill.

## 3. Anatomy — what a boundary costs

| Form | Cost | What it preserves | Page |
|---|---|---|---|
| Source code boundary | none at runtime, one `import` | substitution at compile time, isolated tests | 174-176 |
| Deployment component | build, versioning, deployment | independent replacement, separate deployment | 176 |
| Thread | concurrency, scheduling, debugging | parallelism, fault isolation | 177 |
| Local process | IPC, serialization, latency | memory isolation, independent restart | 178 |
| Service | network, discovery, supervision, eventual consistency | independent deployment and scaling | 179 |

**Rule**: never pay for a boundary more dearly than the option it protects. A service for an axis of change that fits in an interface is a permanent overhead (p. 174-179).

## 4. Components — three tensions, never three rules

**Cohesion** (p. 112-118):

| Principle | What it protects | What it costs |
|---|---|---|
| **REP** — the unit of reuse is the unit of release | independent versioning | larger components |
| **CCP** — gather what changes together, for the same actors | release stability | less reuse |
| **CRP** — do not depend on what you do not use | decoupling, build time | more releases |

The triangle is a **tension**: two sides are favored according to the project's maturity (start: CCP; mature product: REP and CRP) (p. 116-117).

**Coupling** (p. 119-136):

- **ADP**: no cycle in the dependency graph (p. 119). A cycle is broken by an interface owned by the stable side, or by a new component.
- **SDP**: depend in the direction of stability (p. 126). `I = Fan-out ÷ (Fan-in + Fan-out)`; `I = 0` = very stable, `I = 1` = very unstable. Dependencies must go toward decreasing `I` (p. 129).
- **SAP**: a component must be as abstract as it is stable (p. 132). `A = classes abstraites ÷ classes totales`.
- **Zones**: stable and concrete = *Zone of Pain* (p. 135); abstract with no dependent = *Zone of Uselessness* (p. 136).

## 5. SOLID — the review questions

**Level of reading**: here, SOLID serves to judge **components and dependency directions**. Class-level SRP — one class, one actor, one reason to change — is in `clean-code` § 9 (`docs/agent-kit/clean-code/10-quick-reference.md`). The two versions do not contradict each other: the class can be small and the component poorly split, or the reverse.

| Principle | Question to ask the code | Typical violation | Page |
|---|---|---|---|
| **SRP** | How many different **actors** request changes to this class? | a class modified by accounting, HR and IT | 75-81 |
| **OCP** | Can a case be added without modifying what exists? | a `switch` on a type that keeps growing | 82-88 |
| **LSP** | Does this subtype respect the parent's contract, including its invariants? | `Carre` inheriting from `Rectangle` | 89-94 |
| **ISP** | Does this client depend on methods it never calls? | a 20-method interface for a 2-method need | 95-98 |
| **DIP** | Does the abstraction belong to the stable side? | the entity imports the concrete repository | 99-104 |

**Martin's nuance on DIP**: the problem is not "depending on an interface", it is **who owns the interface**. The high-level side owns the abstraction; the implementation realizes it (p. 99-104).

## 6. Screaming Architecture — the ten-second test

Look at the directory tree and ask: **what does it scream?**

| What is seen | What it screams | Verdict |
|---|---|---|
| `controllers/`, `models/`, `repositories/` | Rails, Spring, a framework | fail: the framework screams louder than the business (p. 191-194) |
| `facturation/`, `abonnements/`, `livraison/` | the business | pass |
| `web/`, `db/` at the top level | details | move to the periphery (p. 261-268) |

**Complementary test**: remove the framework from the diagram. If nothing remains to describe, the architecture does not exist (p. 193-194).

## 7. Humble Object — making testable what is not

At every hard boundary (UI, database, hardware), split in two:

1. a **humble** part: the minimum of logic, glued to the technology, not unit-tested;
2. a **testable** part: everything removed, expressed in simple data.

| Boundary | Humble part | Testable part | Page |
|---|---|---|---|
| View | rendering, controls | the Presenter / ViewModel | 202-203 |
| Database | the gateway that executes SQL | the interactor that decides | 204-205 |
| External service | the listener, the protocol mapper | the use case | 205 |

**Benefit**: the testable/non-testable separation **is** often the architectural boundary (p. 204). If a unit test requires a database or a browser, it is a sign of a missing boundary.

## 8. Details — what must be refused entry

| Detail | What not to do | What to do | Page |
|---|---|---|---|
| Database | a domain model derived from tables | a business model; persistence is a plugin | 255-260 |
| Web | controllers that contain use cases | the web as a delivery mechanism | 261-264 |
| Framework | inheriting framework classes in the domain | the framework at the periphery, behind a boundary | 265-268 |
| `Main` | logic in `main()` | composition only: instantiate, wire, launch | 219-223 |
| Tests | tests coupled to the internal structure | tests per stable boundary (testing API) | 233-236 |

**On frameworks**: the cost is not the license, it is the **marriage** — once the framework is in the domain, getting out costs more than the benefit (p. 265-268).

## 9. Warning signs

| Observed signal | What is probably broken | Page |
|---|---|---|
| An entity imports a framework, an ORM or an infrastructure annotation | Dependency Rule inverted | 197 |
| The directory tree starts with technology | Screaming Architecture | 191-194 |
| A unit test needs a database or a server | missing boundary, no Humble Object | 202-205 |
| Two components reference each other | ADP cycle | 119 |
| A stable component depends on an unstable component | SDP violated | 126-132 |
| A stable and concrete component concentrates changes | *Zone of Pain* | 135 |
| An interface exists without a second implementer or test | dead abstraction, or unacknowledged partial boundary | 206-209 |
| Splitting into services is presented as the architecture | "the architecture of a service is not an architecture" | 224-232 |
| Business logic is in the controller or the view | inverted Humble Object | 202-205 |

## 11. Review checklist

- [ ] Does every source code dependency point toward a higher-level policy (p. 197)?
- [ ] Is the axis of change protected by each boundary named?
- [ ] Is the form of the boundary the cheapest possible (source code before service) (p. 174-179)?
- [ ] Does the domain compile without the infrastructure?
- [ ] Is each port declared in the layer that uses it, and implemented by the adapter (not the reverse) (p. 99-104)?
- [ ] Does the core compile and test without the adapters, and not only without the network?
- [ ] Has the boundary gate (`design-gate`) been run on the diff, with its baseline?
- [ ] No cycle between components (p. 119)?
- [ ] Are stable components abstract, unstable ones concrete (p. 132-136)?
- [ ] Does the structure scream the business, not the framework (p. 191-194)?
- [ ] Does every unit test run without a database, without a network, without a browser (p. 202-205)?
- [ ] Are the database, the web and frameworks at the periphery (p. 255-268)?

## 13. Explicit refusals

| Request | Answer |
|---|---|
| "Put ORM annotations on the domain entities" | A detail leaking into policy (p. 255-260) |
| "Put the interface in the adapter, it's simpler" | The port belongs to the stable side (p. 99-104); the adapter imports it, never the reverse |
| "The test passes, so the boundary is respected" | A green test does not prove the direction of an import; run `design-gate` on the diff |
| "The boundary is clean, the diagram shows it" | A diagram is not proof; the proof is a command that fails on an inverted edge |
| "Start by splitting into microservices" | A service is not an architecture; start with the cheapest boundary (p. 174-179, 224-232) |
| "Add an interface everywhere, just in case" | An abstraction without a second implementer or test is debt (p. 206-209) |
| "The framework is our architecture" | The framework is a detail; adopting it in the domain is marrying it (p. 265-268) |
| "We'll write tests when the UI is stable" | Testability is an attribute of the architecture, not a step (p. 202-205) |
| "Refactor the architecture of this monolith" | The book gives no migration method: propose one axis of change and one boundary at a time |
| "Prove to me that this architecture is better" | An architecture is not proved; one names the changes it makes possible and those it makes costly |
