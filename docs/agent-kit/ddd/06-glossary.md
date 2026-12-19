# Glossary

Two sections: first the definitions from **Evans's glossary** (p. 353-355), translated and accompanied by a usage note; then pattern terms defined in the body of the book, with their page.

## Author's definitions (p. 353-355)

**AGGREGATE** — "A cluster of associated objects that are treated as a unit for the purpose of data changes. External references are restricted to one member of the AGGREGATE, designated as the root, and a set of consistency rules applies within the AGGREGATE's boundaries."
*Usage*: the boundary is one of **invariants and contention**, not physical composition.

**analysis pattern** — "A group of concepts that represent a common construction in business modeling. It may concern only one domain or cross several."
*Usage*: a kit of model fragments, not a ready-made solution (p. 207, 217).

**ASSERTION** — "A statement of what a design element must do, independent of how it does it. Ideally, in a form implementable in the program."
*Usage*: post-conditions, pre-conditions, invariants. What describes a **state** can be analyzed; what describes a procedure cannot.

**BOUNDED CONTEXT** — "A delimited applicability of a particular model, so that team members have a clear and shared understanding of what must be consistent and how it relates to other models in other contexts."
*Usage*: it is **not** a MODULE (p. 239).

**client** — "A program element that calls the element being designed, using its capabilities."
*Usage*: the "client developer" is the one whose mental load must be preserved (p. 171).

**command** (also *modifier*) — "An operation that affects a change in the system (for example by affecting a variable). An operation that creates a side effect."
*Usage*: must remain trivial and return no domain data (p. 175).

**CONCEPTUAL CONTOUR** — "The scope of classes, operations, and AGGREGATES is dictated by a natural conceptual distinction, relying on the underlying coherence of the domain itself so that the design accommodates change more naturally."
*Usage*: the test is "domain contour" vs "stopgap of the current code" (p. 183).

**context** — "The setting in which a word or statement appears, which determines its meaning. See BOUNDED CONTEXT."

**CONTEXT MAP** — "A representation of the BOUNDED CONTEXTS involved in a project and the **actual** relationships between them."
*Usage*: describes what exists; does not prescribe the target organization (p. 245).

**cohesion** — "Logical agreement and dependence; as the cohesion of ideas." (Locke, via Merriam-Webster.)

**CORE DOMAIN** — "The distinctive part of the model, central to the user's goals, that differentiates the application and makes it valuable."
*Usage*: must be **small**, visible, and entrusted to the best people (p. 282).

**declarative design** — "A form of programming in which a precise description of properties actually controls the software. An executable specification."
*Usage*: target the declarative **style**, not the declarative framework (p. 192-193).

**deep model** — "An incisive expression of the primary concerns of domain experts and their most relevant knowledge, stripping away the superficial aspects of the domain and naive interpretations."

**distillation** — "A process of separating the components of a mixture to extract the essence in a form that makes it more valuable and more useful."

**domain** — "A sphere of knowledge, influence, or activity."

**domain expert** — "A member of a software project whose field is the application domain rather than software development. Not just any user: someone with deep knowledge of the subject."

**domain layer** — "The design and implementation of business logic constitute the domain layer. The domain model is a set of concepts. In model-driven design, software elements correspond directly to those concepts."

**design pattern** — "Descriptions of communicating objects and classes, customized to solve a general design problem in a particular context." [GHJV 1995, p. 3]

**ENTITY** — "An object not fundamentally defined by its attributes, but by a thread of continuity and identity."

**FACTORY** — "A mechanism for encapsulating complex creation logic and abstracting the type of the created object from the client's point of view."

**function** — "An operation that computes and returns a result without observable side effects."

**immutable** — "Never changing observable state after creation."

**implicit concept** — "A concept necessary to understand the meaning of a model or design, but never mentioned."
*Usage*: the four sources for making it explicit are language, awkwardness, contradictions, literature (p. 145-155).

**INTENTION-REVEALING INTERFACE** — "A design in which the names of classes, methods, and other elements convey the original purpose of the developer who created them, and their value to the client developer."

**invariant** — "An assertion that must always be true, except during specifically transient situations such as the middle of a method execution, or the middle of an uncommitted database transaction."
*Usage*: Evans's formulation founds the rule "every validated internal change leaves invariants satisfied" (p. 91-92).

**iteration** — "A process in which a program is improved repeatedly in small steps. One of those steps."

**large-scale structure** — "A set of high-level concepts and/or rules that establish a design pattern for an entire system. A language that allows discussing and understanding the system in broad strokes."
*Usage*: optional; a poorly fitted structure is worse than no structure (p. 311).

**LAYERED ARCHITECTURE** — "A system for separating the concerns of a system, isolating a domain layer among others."

**lifecycle** — "A sequence of states an object goes through between its creation and deletion, typically with constraints ensuring integrity when moving from one state to another."

**model** — "A system of abstractions that describes selected aspects of a domain and can be used to solve problems related to that domain."

**MODEL-DRIVEN DESIGN** — "A design in which a subset of software elements corresponds as closely as possible to elements of a model. A process of co-developing a model and an implementation that stay aligned."

**modeling paradigm** — "A particular style of carving concepts in a domain, combined with tools for creating software analogues of those concepts (for example object-oriented programming and logic programming)."

**REPOSITORY** — "A globally accessible object responsible for finding and retrieving a previously created and stored object."
*Note*: the glossary erroneously prints, under this name, the definition of *responsibility*; the definition above is the right one (p. 108).

**responsibility** — The glossary gives here: "a mechanism for encapsulating storage, retrieval, and search, which emulates a collection of objects" — that is in fact the definition of REPOSITORY. The notion of responsibility used in the book is that of **Responsibility-Driven Design**: an object answers for a coherent set of obligations.

**SERVICE** — "An operation offered as an interface that stands alone in the model, without encapsulating state."

**side effect** — "Any observable change of state resulting from an operation, even a deliberate update."

**SIDE-EFFECT-FREE FUNCTION** — see **function**.

**STANDALONE CLASS** — "A class that can be understood and tested without reference to any other, except system primitives and base libraries."

**stateless** — "Any client can use any instance of a stateless element regardless of the instance's individual history. It may use globally accessible information, and even modify it (have side effects), but holds no private state affecting its behavior."
*Usage*: condition of SERVICE; also allows sharing STRATEGIES (p. 222).

**strategic design** — "Modeling and design decisions that apply to large parts of the system. Strategic design helps manage large systems. These decisions affect the whole project and must be made at the team level."

**supple design** — "A supple design puts the power inherent in a deep model into the hands of the client developer, to enable natural, clear, flexible expressions that reliably produce expected results. It relies on that same deep model to make the design easy for the implementer to mold and remold, to accommodate new insights."

**UBIQUITOUS LANGUAGE** — "A language structured around the domain model, and used by all team members to connect all the team's activities to the software."

**unification** — "Internal consistency of a model such that each term is unambiguous and no rule contradicts another."

**VALUE OBJECT** — "An object that describes a characteristic or attribute, but carries no concept of identity."

**WHOLE VALUE** — "An object that models a single, complete concept."

---

## Pattern terms defined in the body of the book

| Term | Operational definition | Page |
|---|---|---|
| **ABSTRACT CORE** | Factor the most fundamental concepts into interfaces, and place them in a core package that specialized packages reference | 305 |
| **ANTICORRUPTION LAYER** | Isolation layer that offers functionality in the terms of **our** model, and translates internally | 258 |
| **ASSERTIONS** | State post-conditions and invariants; test them if the language does not encode them | 179 |
| **CLOSURE OF OPERATIONS** | Operation whose return type is that of the arguments (or of the implementer) | 190 |
| **COHESIVE MECHANISMS** | Isolate a conceptually cohesive computation mechanism in a lightweight framework, behind an intention-revealing interface | 295 |
| **COMPOSITE** (domain pattern) | Whole-part hierarchy where leaves and containers answer the same questions, with rigorous symmetry | 223 |
| **CONFORMIST** | Adhere slavishly to the upstream model to eliminate translation | 256 |
| **CONTINUOUS INTEGRATION** | Frequent merging of code **and** concepts, with automated tests, within a context | 243 |
| **CUSTOMER/SUPPLIER** | Explicit customer/supplier relationship, with a budget and co-developed acceptance tests | 252 |
| **DOMAIN VISION STATEMENT** | One page on the core and its value proposition, without infrastructure or UI | 290 |
| **EVOLVING ORDER** | Let the large-scale structure evolve with the application; do not over-constrain detail | 310 |
| **GENERIC SUBDOMAINS** | Factor cohesive non-motivating subdomains, with no trace of the business | 285 |
| **HIGHLIGHTED CORE** | Make the core visible in the repository (distillation document, marking, governance) | 293 |
| **KNOWLEDGE LEVEL** | Meta-level describing and constraining the base model; use sparingly | 326 |
| **LARGE-SCALE STRUCTURE** | Pattern of rules covering the system, allowing a part to be located without knowing its detail | 308 |
| **OPEN HOST SERVICE** | Protocol of SERVICES open to all integrators, supplemented by one-off translators | 263 |
| **PLUGGABLE COMPONENT FRAMEWORK** | ABSTRACT CORE within a SHARED KERNEL, with a hub; neither first nor second structure | 333 |
| **PUBLISHED LANGUAGE** | Documented and stable exchange language, distinct from the host's model | 264 |
| **RESPONSIBILITY LAYERS** | Natural strata of the domain erected into broad responsibilities; at most four or five | 315 |
| **SEGREGATED CORE** | Refactor to separate the core from support, strengthening the core's cohesion | 298 |
| **SEPARATE WAYS** | Declare two contexts with no connection | 261 |
| **SHARED KERNEL** | Shared subset of the model, with special status, with cross-team tests | 251 |
| **SPECIFICATION** | VALUE OBJECT of predicate type, stating a constraint on the state of **another** object | 158 |
| **STRATEGY** (domain pattern) | Factor the variable part of a process into a separate object, to express a policy | 219 |
| **SYSTEM METAPHOR** | Concrete analogy adopted as a large-scale structure, revisable and abandonable | 312 |

## False friends and confusions to flag in review

| Confusion | Correction | Page |
|---|---|---|
| BOUNDED CONTEXT = MODULE | MODULE is an implementation mechanism; context is a conceptual and organizational decision | 239 |
| ENTITY = object with an `id` | Identity is a **meaning** overlaid because it is useful to the model | 67 |
| VALUE OBJECT = simple object | It can be complex, reference ENTITIES, and carry a lot of logic | 71 |
| AGGREGATE = transaction | The aggregate bounds invariants; it does not define the technical transaction | 91 |
| REPOSITORY = DAO | A repository exposes neither SQL nor arbitrary queries; it gives the illusion of a collection | 108 |
| SERVICE = `-Manager` | A service is a stateless operation, named in the domain language | 75 |
| SPECIFICATION = validation rule | It is also used for **selection** and **construction to order** | 159 |
| Invariant = ASSERTION | The invariant concerns **its own** state and is guaranteed; a specification **observes** a foreign state | 156, 158 |
| CONTEXT MAP = deployment diagram | It describes models and their actual relationships, not infrastructure | 244 |
| SHARED KERNEL = common library | Special status, mandatory consultation, tests from both teams | 251 |
| CONFORMIST = weakness | It is an explicit economic choice, often the right one, rarely chosen | 256 |
