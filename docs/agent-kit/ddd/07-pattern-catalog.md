# Pattern catalog

One row per pattern. **The "refrain" column is the most important**: Evans devotes more text to precautions than to recipes, and most DDD damage comes from patterns applied outside their condition.

Columns: **Question** = the symptom that should trigger the search; **Use** = the necessary condition; **Refrain** = the stop signal.

---

## Part I — Language and model

| Pattern | Page | Question | Use | Refrain |
|---|---|---|---|---|
| **UBIQUITOUS LANGUAGE** | 25 | Two people use the same word for two things, or two words for the same thing | The model exists and the team is multidisciplinary | Never. It is the only pattern without a condition |
| **MODEL-DRIVEN DESIGN** | 38 | The model lives in a document, the code lives its own life | The domain has real complexity to master | Trivial domain, CRUD, or team with no access to experts |
| **HANDS-ON MODELERS** | 47 | The modeler does not code, the coder does not model | Always, in a team practicing DDD | Organization where code is subcontracted out of reach |

---

## Part II — Building blocks

| Pattern | Page | Question | Use | Refrain |
|---|---|---|---|---|
| **LAYERED ARCHITECTURE** | 52 | Business code knows HTTP, SQL, or the framework | There is domain logic to isolate | Data-entry/display application with rare rules → accepted SMART UI |
| **SMART UI** *(accepted anti-pattern)* | 57 | — | Simple project dominated by presentation, team untrained in objects | As soon as rules contradict one another: "most of this book does not apply" |
| **ENTITY** | 65 | Must this object be tracked through time, despite attribute changes? | Identity has business meaning (account, order, customer) | When only attributes matter, or identity is a database artifact |
| **VALUE OBJECT** | 70 | Are two interchangeable instances equivalent? | The object describes a measure, amount, range, address in a given context | When the object has a life cycle or continuity to preserve |
| **SERVICE** | 75 | The operation belongs neither to an ENTITY nor to a VALUE OBJECT | Three cumulative criteria: domain concept, interface in model terms, stateless | When behavior can live in an object; never as a procedure dump |
| **MODULES** | 79 | You no longer know where to look, or concepts are scattered | Conceptual cohesion is identifiable and tells a story | Splitting by technical layer (`controllers`, `helpers`) or by file type |
| **AGGREGATE** | 89 | Two concurrent modifications can break a rule without anyone knowing | A real invariant must hold at commit | To "group what goes together" with no invariant; boundary wider than actual contention |
| **FACTORY** | 98 | Creation is complex, conditional, or hides a hierarchy | The client must not know concrete classes | A simple constructor suffices (no hierarchy, all attributes available) |
| **REPOSITORY** | 106 | An object must be found without traversing the whole graph | Global access is genuinely needed, on a **root** | Per entity, for internal objects, or as an SQL gateway |

---

## Part III — Deep model and supple design

| Pattern / technique | Page | Question | Use | Refrain |
|---|---|---|---|---|
| **Knowledge crunching** *(practice)* | 15 | The model has not been confronted with real scenarios | Always, before freezing a model | Never — but do not confuse with meetings without code |
| **Breakthrough** *(event)* | 136 | Unexpected requirements keep complicating the design | It is not provoked; push the levers (language, explicit concepts, supple design) | Seeking a breakthrough at all costs: "it is not a technique, it is an event" |
| **Implicit concepts** *(technique)* | 145 | A business word is missing from the code, or an area of code is painful | There is an accessible expert and time for several tries | When the awkwardness comes from a technical problem, not the model |
| **SPECIFICATION** | 158 | The same rule appears in validation, selection, and construction | A criterion must be tested on **another** object, or composed | Rule internal to a single object (invariant); need for a single `if` operator |
| **INTENTION-REVEALING INTERFACES** | 172 | You must read the implementation to use a class | Always, on public domain interfaces | Never — it is a standard, not an option |
| **SIDE-EFFECT-FREE FUNCTIONS** | 175 | Impossible to anticipate the effect of a call | Composable computations, returned value | When the operation **is** a state change: then a simple command |
| **ASSERTIONS** | 179 | A command delegates and nobody knows what it guarantees | There are useful post-conditions to state | When the assertion cannot be expressed without describing the procedure |
| **CONCEPTUAL CONTOURS** | 183 | The split follows existing code, not the domain | A refactoring revealed stable axes of change | Seeking uniform granularity "on principle" |
| **STANDALONE CLASSES** | 188 | A computation class drags ten dependencies | The delicate computation can be isolated behind few concepts | If isolation "levels the model down" to primitives |
| **CLOSURE OF OPERATIONS** | 190 | The client handles iterators, loops, accumulators | Operation on a VALUE OBJECT, whose result is of the same type | On an ENTITY whose life cycle has business meaning |
| **Declarative design** | 192 | Client code should read like a specification | As a target **style**, from intention-revealing interfaces and pure functions | Broad declarative framework: "a language not expressive enough" + "destructive generation" |
| **Analysis patterns** | 207 | A classic modeling problem arises (accounting, inventory) | As a source of ideas and vocabulary, to adapt | As a ready-made solution; as a model imported out of context |
| **STRATEGY** *(domain pattern)* | 219 | `if`s on a selection criterion are scattered in a service | The choice is a real, explicit business policy | If it is a purely technical variation, or if only one policy exists |
| **COMPOSITE** *(domain pattern)* | 223 | A whole-part hierarchy must be aggregated recursively | A real whole-part hierarchy **and** an abstraction common to leaves and containers | Convenient recursion without conceptual kinship; "a design pattern should only be applied when it is necessary" |
| **FLYWEIGHT** *(outside domain)* | 229 | An expensive VALUE OBJECT is instantiated en masse | Implementation option for VALUE OBJECTS only | Never as a domain pattern: no conceptual correspondence |

---

## Part IV — Strategic design

### Boundaries and integration

| Pattern | Page | Question | Use | Refrain |
|---|---|---|---|---|
| **BOUNDED CONTEXT** | 239 | Two teams think they share a model and contradict each other | As soon as a model has limited applicability, on a large project | Never, in principle — but do not confuse it with a MODULE or make it a technical split |
| **CONTINUOUS INTEGRATION** | 243 | The model fragments within a team | Several people in the same context | Between contexts: translation does not have to keep the same pace |
| **CONTEXT MAP** | 244 | No one knows where each model ends | Always, on a project with several models — including implicit ones | Do not use it to prescribe the target organization, nor before reality has changed |
| **SHARED KERNEL** | 251 | Two teams duplicate and coordinate poorly | An identified common subset, compatible technologies, close coordination possible | Heterogeneous technologies; no integration process; unstable kernel |
| **CUSTOMER/SUPPLIER** | 252 | One-way dependency, downstream suffers upstream priorities | Same management or real customer/supplier roles; budget and acceptance tests possible | No common direction: the relationship will be fictitious |
| **CONFORMIST** | 256 | Upstream does not want to collaborate, its design is reasonably compatible | Broad interface, acceptable upstream model, indispensable dependency | Frankly bad upstream design or unusable paradigm → ACL |
| **ANTICORRUPTION LAYER** | 258 | The legacy model "leaks" into the new one | Wide conceptual gap, indispensable integration, small interface or poorly designed system | Clean and stable interface; cost disproportionate to benefit ("Great Wall") |
| **SEPARATE WAYS** | 261 | Is there really a need to integrate? | The three "no"s: no call, no object interaction, no data sharing | If a structuring future integration need is foreseen: merging will be very costly |
| **OPEN HOST SERVICE** | 263 | Each consumer asks for a custom translator | A coherent resource in SERVICES + a significant number of integrations | One or two integrators; overly idiosyncratic needs |
| **PUBLISHED LANGUAGE** | 264 | The exchange language is confused with one actor's model | Multi-party exchanges, need for medium stability | If an existing standard fits: use it rather than create one |

### Distillation

| Pattern | Page | Question | Use | Refrain |
|---|---|---|---|---|
| **CORE DOMAIN** | 282 | Everything seems equally important, and the core is entrusted to the least experienced | Always, on a system that must differentiate itself | Confusing core with "what is big" or "what is technical" |
| **GENERIC SUBDOMAINS** | 285 | A subdomain adds complexity without specialized knowledge | A cohesive, non-motivating concept, expressible without trace of the business | If the subdomain is actually a disguised differentiator |
| **DOMAIN VISION STATEMENT** | 290 | The system's value cannot be explained without studying the model | One-page document, early, revisable | Putting UI, infra, SLA in it: it is no longer a vision of the core |
| **HIGHLIGHTED CORE** | 293 | Every developer must mentally filter to know what is central | 3-7 page document + marking; governance by consultation | Multiplying information sources — "that defeats the very purpose" |
| **COHESIVE MECHANISMS** | 295 | A complex mechanism drowns the "what" under the "how" | A recognized formalism (graph, predicates, arithmetic) solves what the model states | A catch-all mechanism mixing business logic and computation |
| **SEGREGATED CORE** | 298 | A large critical context has its core drowned in support | Collective decision, several accepted refactorings | Uncoordinated team: "an individual cannot act unilaterally" |
| **ABSTRACT CORE** | 305 | Even the core is too detailed to be communicated | Polymorphic interfaces correspond to fundamental concepts | Mechanically moving the most-referenced classes: "a meaningless jumble" |

### Large-scale structure

| Pattern | Page | Question | Use | Refrain |
|---|---|---|---|---|
| **LARGE-SCALE STRUCTURE** | 308 | Modules exist but no one grasps the whole | A system large enough for the design to lose coherence | Simple system: "less is more"; a poorly fitted structure is worse than none |
| **EVOLVING ORDER** | 310 | Architecture is a straitjacket managers believe is finished | Always, as a discipline of revision | Never an architecture imposed upfront on the domain |
| **SYSTEM METAPHOR** | 312 | A concrete analogy clarifies the system and guides decisions | The analogy captures the imagination and proves right in use | A seductive but irrelevant analogy; "all metaphors carry baggage" |
| **RESPONSIBILITY LAYERS** | 315 | Some parts change at different paces and for different reasons | Natural strata telling a story of the domain, defined by user concerns | Beyond four or five layers; layering inferred from dependencies alone |
| **KNOWLEDGE LEVEL** | 326 | A meta-level would make the model configurable | The rare case where variability is truly meta in nature | "This pattern should be used sparingly" — indirection, skills, migrations |
| **PLUGGABLE COMPONENT FRAMEWORK** | 333 | Several mature applications of the same domain, need for interchangeable components | ABSTRACT CORE within a SHARED KERNEL, very mature model | "Neither the first structure of the project, nor the second" — refinement is frozen |

---

## The five import rules, to apply before using a pattern

1. **Does the pattern say something about the conceptual domain?** Otherwise it is technique, not DDD (p. 229).
2. **Is it a real conceptual kinship?** Otherwise COMPOSITE, STRATEGY, and the others become detours (p. 223).
3. **Is it necessary now?** "A design pattern should only be applied when it is necessary" (p. 228).
4. **What is the accepted cost, and is it written down?** Every pattern trades freedom for clarity (p. 260, 322).
5. **Is the pattern visible in the repository?** A structure that nothing shows is not operative (p. 304, 319).
