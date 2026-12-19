# Clean Architecture — reading map

Working reference for agents that **decide on a code structure**: dependencies, boundaries, components, and what must remain a detail.

**Source**: Robert C. Martin, *Clean Architecture: A Craftsman's Guide to Software Structure and Design*, Prentice Hall, 2017. PDF of **429 pages**. This copy has **no printed folio**: all references (`p. 197`) refer to the **PDF page**, not the paper edition page.

## What this kit contains

| File | Chapters | Content | Pages |
|---|---|---|---|
| `01-design-and-values.md` | 1-2 | Cost of mess, "signature of a mess", behavior vs structure | 27-42 |
| `02-paradigms.md` | 3-6 | The three paradigms as withdrawals of power | 43-74 |
| `03-solid.md` | 7-11 | SRP, OCP, LSP, ISP, DIP — Martin's version, not the mnemonic | 75-104 |
| `04-component-principles.md` | 12-14 | REP, CCP, CRP, ADP, SDP, SAP; instability metrics | 105-140 |
| `05-architecture-and-boundaries.md` | 15-19 | Four dimensions, independence, drawing lines, anatomy, policy and level | 141-184 |
| `06-clean-architecture.md` | 20-25 | Business rules, Screaming Architecture, **the Dependency Rule**, Humble Object | 185-218 |
| `07-details-and-cases.md` | 26-34 | Main, services, tests, embedded, database, web, frameworks, case study, Simon Brown's chapter | 219-292 |
| `08-appendix-archaeology.md` | A | Archaeology of systems from the 1960s-70s | 294-334 |
| `09-quick-reference.md` | 7-34 | Summary written by the kit, **not a chapter**: cost of boundaries, components, SOLID, Screaming Architecture, Humble Object, details, warning signs, checklist, refusals. Loaded on demand by the `clean-architecture` skill | — |

## The chapters and what they settle

| Ch. | Title | Question it answers | Page |
|---|---|---|---|
| 1 | What Is Design and Architecture? | Why does mess cost more than bugs? | 27 |
| 2 | A Tale of Two Values | Behavior or structure: which do we defend as a last resort? | 36 |
| 3 | Paradigm Overview | What does a paradigm actually change? | 43 |
| 4 | Structured Programming | Why did `goto` disappear, and what did that leave behind? | 46 |
| 5 | Object-Oriented Programming | Which promise of OO actually holds? | 52 |
| 6 | Functional Programming | Why is immutability an architectural constraint? | 65 |
| 7 | SRP | One class, how many reasons to change? | 75 |
| 8 | OCP | Where to place abstraction without anticipating it? | 82 |
| 9 | LSP | When a subtype breaks the architecture, not the code | 89 |
| 10 | ISP | Why an unnecessary dependency is debt | 95 |
| 11 | DIP | Who owns the interface: the stable or the unstable? | 99 |
| 12 | Components | What is a unit of deployment? | 105 |
| 13 | Component Cohesion | REP, CCP, CRP: which one to sacrifice? | 112 |
| 14 | Component Coupling | Cycles, stability, abstraction | 119 |
| 15 | What Is Architecture? | What is architecture for, if not to make the system work? | 141 |
| 16 | Independence | Which independences must be preserved? | 151 |
| 17 | Boundaries: Drawing Lines | Where to draw a line, and when not to draw it | 161 |
| 18 | Boundary Anatomy | How much a boundary costs depending on its physical form | 174 |
| 19 | Policy and Level | Which way the arrows point | 180 |
| 20 | Business Rules | ENTITIES and USE CASES: two rules, two levels | 185 |
| 21 | Screaming Architecture | What does your project structure scream? | 191 |
| 22 | The Clean Architecture | The concentric-circle model and the single rule | 195 |
| 23 | Presenters and Humble Objects | How to make testable what is not | 202 |
| 24 | Partial Boundaries | Is a complete boundary always required? | 206 |
| 25 | Layers and Boundaries | How many layers, and where abstraction stops | 210 |
| 26 | The Main Component | Where the composition of the system lives | 219 |
| 27 | Services: Great and Small | Are services an architecture? | 224 |
| 28 | The Test Boundary | Are tests components? | 233 |
| 29 | Clean Embedded Architecture | Can firmware stay clean — by James Grenning | 237 |
| 30 | The Database Is a Detail | Is the database a model? | 255 |
| 31 | The Web Is a Detail | Is the web an architecture? | 261 |
| 32 | Frameworks Are Details | What does a framework cost? | 265 |
| 33 | Case Study: Video Sales | The rule applied end to end | 269 |
| 34 | The Missing Chapter | Another code organization — by Simon Brown | 275 |
| A | Architecture Archaeology | What survives forty years | 294 |

## Where to look for what

| Concrete question | File | Page |
|---|---|---|
| "Why is this code increasingly slow to change?" | `01` | 30-35 |
| "Should we ship the feature or preserve the structure?" | `01` | 38-40 |
| "Does this framework impose its structure?" | `02`, `07` | 65-71, 265-268 |
| "Does this class have a single responsibility?" | `03` | 75-81 |
| "Why is this component impossible to change?" | `03`, `04` | 99-104, 126-136 |
| "How to break a dependency cycle?" | `04` | 119-125 |
| "Where to draw the boundary between domain and infrastructure?" | `05`, `06` | 161-184, 195-200 |
| "Which way should a dependency point?" | `06` | 197 |
| "Does my structure tell the business story?" | `06` | 191-194 |
| "How to test what is glued to the UI or the database?" | `06` | 202-205 |
| "Should the database be replaceable?" | `07` | 255-260 |
| "One service = one independent component?" | `07` | 224-232 |

## Three reading paths

**Agent creating a project** — `06` (the rule and the circles), `05` (drawing the lines), `04` (components). The rest on demand.

**Agent reviewing an existing architecture** — `01` (the cost), `03`/`04` (violated principle), `06` (Dependency Rule) then the chapter on the suspected detail (`07`).

**Agent who must decide on a framework, a database or a split into services** — `07` first, `05` next to evaluate the cost of the boundary.

## What the book repeats

1. **Design and architecture are the same thing**: "The goal of software architecture is to minimize the human resources required to build and maintain the required system" (p. 28).
2. **Paradigms withdraw powers**, they do not add any: `goto`, function pointer, assignment (p. 43-44).
3. **Structure must be defended, even against functionality**: "fight for the architecture" (p. 40).
4. **The Dependency Rule is the only rule**: "Source code dependencies must point only inward, toward higher-level policies" (p. 197).
5. **Architecture is passive**: it does not make the system work, it keeps open the options for development, deployment, operation and maintenance (p. 142).
6. **The database, the web, frameworks and `Main` are details**: "The Main component is the ultimate detail—the lowest-level policy" (p. 219).

## What the book does not provide

- **No migration method.** The principles say what to preserve, not how to split an existing monolith.
- **No empirical measurement.** The "signature of a mess" in chapter 1 is an illustrative figure, not a study; the book presents it as an argument, not as proof.
- **No reusable code.** The examples (Java, C++, Ruby) illustrate reasoning; they are not meant to be copied.
- **Two chapters are not by Martin** — ch. 29 by James Grenning (p. 237), ch. 34 by Simon Brown (p. 275) — and the second proposes an organization different from his own: it is the only acknowledged internal divergence.
- **Nothing on distributed data consistency.** The book deals with the boundary between services, not transactions between them.
- **The appendix is a technical autobiography**: it sheds light on period decisions, it does not provide a rule.

## Provenance

PDF of 429 pages (converted EPUB), extractable text, without printed pagination. Figures are images and do not appear in the extraction: the digests flag this and describe only what the text says about them. No text gaps detected in chapters 1 to 34 and the appendix.
