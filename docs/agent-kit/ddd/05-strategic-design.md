# Part IV — Strategic design (p. 233-348)

When one model is no longer enough, what is missing is not modeling: it is **boundaries**, **priorities**, and **structure**. The three do not substitute for one another.

> "Most of these decisions must be made at the team level, or even negotiated between teams. These are the decisions where design and politics overlap." (p. 233)

**The initial dilemma**: a monolithic "spaghetti" model becomes unmanageable (subtle duplications, contradictions); a set of small subsystems glued together by ad hoc interfaces lacks the necessary power and lets consistency degrade at every integration point. Strategy must reduce interdependence **without** reducing interoperability.

---

## 1. BOUNDED CONTEXT (p. 238-241)

**Metaphor**: "Cells can exist because their membranes define what is inside and outside and determine what can pass" (p. 238).

**Definition**: "The context of a model is the set of conditions that must apply for the terms of a model to have a specific meaning" (p. 239). This can be part of the code, the work of a team, even a brainstorming session.

**Therefore (p. 239)**:
> Explicitly define the context in which a model applies. Set boundaries in terms of **team organization**, **usage in parts of the application**, and **physical manifestations** (code bases, database schemas). Keep the model strictly consistent inside; do not be distracted by what is outside.

**Double benefit**: inside, clarity (you know what must stay consistent); outside, freedom (others no longer walk in a gray zone). Any cross-boundary integration involves translation — which becomes **explicitly analyzable**.

### BOUNDED CONTEXT ≠ MODULE (sidebar p. 239)

This is the most frequent confusion. When two different models are recognized, they are typically put in separate MODULES — "but that is only an implementation mechanism." The problem is **upstream**: recognizing differences and deciding what to do about them. Moreover, MODULES also serve to organize the **inside** of a model, so they do not convey the intention to separate; their namespaces can even **mask** an accidental divergence. "Technical tools can help us communicate and implement conceptual questions; they do not solve our conceptual problems."

### The "Booking Context" example (p. 239-240)

| Element | Inside / outside | Reason |
|---|---|---|
| Booking application | Inside | Main consumer; the team controls the model |
| Database schema | Inside | "The schema is driven by the model" |
| Cargo-tracking legacy | Outside | The new model departs from it by decision |
| Translation mechanism | Outside | "It is not part of the BOUNDED CONTEXT; it is part of the boundary itself" |
| "Trip scheduling" team | Outside (disputed) | Occasional sharing of objects, nothing systematic — "they should stop trying to share code as long as nothing has changed" |

### The two damages of an unbounded model (p. 240-241)

| Damage | Description | Cost |
|---|---|---|
| **Duplicated concepts** | Two elements represent the same concept; every change must be propagated twice | Divergence of rules and data; two ways of learning the same thing |
| **False cognates** | Two people use the same term believing they are talking about the same thing | "A little less frequent, but more insidiously harmful" |

The early signal is **always a language confusion** — hence the central role of the UBIQUITOUS LANGUAGE in diagnosis.

---

## 2. CONTINUOUS INTEGRATION (p. 242-243)

**Problem**: as soon as there are several people in the same context, "there is a strong tendency for the model to fragment. The larger the team, the bigger the problem, but three or four people can run into serious trouble." Three mechanisms: misunderstanding of others' intent, involuntary duplication, duplication **out of fear** of breaking things.

**Therefore (p. 243)**:
> Institute frequent merging of all code and artifacts, with automated tests that signal fragmentation. Exercise the UBIQUITOUS LANGUAGE relentlessly to forge a shared view of the model **as concepts evolve in the minds of the different actors**.

Always two levels: integration of **concepts** and integration of the **implementation**. The second without the first produces a green repository containing three models.

**Criteria**: reproducible build; automated test suites; short maximum lifetime for unintegrated changes; constant exercise of the language. Frequency: at least daily, adjusted to the pace of change — "provided that no unintegrated change lingers long enough for other incompatible work to happen."

**Explicit limit**: "CONTINUOUS INTEGRATION is essential only ***within*** a BOUNDED CONTEXT. Questions involving neighboring contexts, including translation, do not have to be handled at the same pace." Scope: any context larger than a two-person task.

---

## 3. CONTEXT MAP (p. 244-250)

**Problem**: an isolated context leaves problems unresolved for lack of an overall view. Other teams ignore the boundaries, change things unknowingly, and "when connections must be established between different contexts, they tend to bleed into each other."

**Therefore (p. 244)**:
> Identify each model in play and define its BOUNDED CONTEXT — **including the implicit models of non-object-oriented subsystems**. Name each context and make those names part of the UBIQUITOUS LANGUAGE. Describe the points of contact, explicitly exposing the translation and highlighting any sharing. **Map the existing terrain. Deal with transformations later.**

**Map rules**:
- It **always represents the situation as it is** — "the real practice of teams, not the ideal organization" (p. 272).
- Free form (diagram, text, discussion), but **shared and understood by all**.
- Do not force a relationship into a pattern: "if they come close, you can use the name, but do not force it. […] Later, you can migrate toward more standardized relationships" (p. 245).
- Faced with a totally tangled, inconsistent model: "put a dragon on the map and finish describing everything." Fix only flagrant contradictions, without massive reorganization.
- **"Do not change the map before the change in reality is made"** (p. 245).
- Test the points of contact: it is the early warning system, "particularly reassuring in cases where you depend on details of a model you do not control" (p. 249).

**Vocabulary test**: do not say "George's team's thing changes, so we will have to change our thing that talks to it," but "the Transport Network model changes, so we will have to change the translator of the Booking context" (p. 250).

---

## 4. Relationships between contexts (p. 250-265)

The patterns "serve a dual purpose: providing targets for organizing development work, and providing a vocabulary for describing the existing organization" (p. 250). Three variables order them: **control over the other model**, **the level and type of cooperation between teams**, **the degree of functional and data integration**.

### SHARED KERNEL (p. 251)

**Therefore**: designate a subset of the model that both teams agree to share, with its code or schema. What is shared **has a special status** and is not changed without consultation. Integrate frequently, but a little less than the pace of internal CONTINUOUS INTEGRATION; run **both teams' tests**.

**Costs**: the KERNEL is not freely changed; any decision involves consultation; test suites must be integrated. **Clear contraindication**: "SHARED KERNEL is difficult where different implementation technologies are used" (p. 253). Benefit: "some of the advantages of CONTINUOUS INTEGRATION while retaining some of the advantages of SEPARATE WAYS" (p. 274).

### CUSTOMER/SUPPLIER DEVELOPMENT TEAMS (p. 252-254)

**Situation**: one-way dependency (upstream → downstream), very different user communities, possibly incompatible tools.

**Therefore**: establish a clear **customer/supplier** relationship. In planning, downstream plays the customer. Negotiate and **budget** the tasks that meet its needs. Jointly develop **automated acceptance tests**, and add them to the upstream suite, executed in its continuous integration — "this will free upstream from fear of downstream side effects."

Two crucial elements (p. 253): the relationship must be **actually** customer/supplier (not a begging customer); and the shared test suite. "In a relay race, the lead runner cannot keep looking back."

**Success condition**: same management (shared goals) or real customer/supplier roles between companies. Evans's observation: it worked "about as well as the personal relationship between the two project leads."

### CONFORMIST (p. 255-256)

**Situation**: upstream/downstream relationship **not driven from the same source**. The cooperative pattern will not work, and "applying it naively will land the downstream team in embarrassment." "Whatever the reason, the reality is that downstream is on its own."

**Therefore**: "Eliminate the complexity of translation by **slavishly adhering** to the upstream team's model."

**Costs, stated plainly**: the model will not be ideal, the downstream designers' style is constrained, the dependency deepens, the application is limited to the upstream model's capabilities "plus purely additive enhancements." "It is very unattractive emotionally, which explains why it is chosen less often than it should be."

**Nuance of the commercial component (sidebar p. 256)**: with a component having a **large** interface and significant integration, following the component's implicit model is often the only possible unification — "otherwise, you should question the value of the component." Small interface → translation remains viable.

**Distinction from SHARED KERNEL**: same form of overlap, but the difference is **in the decision process**: SHARED KERNEL is close collaboration; CONFORMIST deals with a team **that does not wish to collaborate**.

### ANTICORRUPTION LAYER (p. 257-260)

**Problem**: integration with legacy or third parties carrying their own models, without sufficient control or communication. "When the other side of the boundary starts leaking through, the translation layer can take on a defensive tone." A large interface can "overwhelm the intent of the new model."

**Precise technical diagnosis, often missed**: the trap is to believe that what circulates between systems is primitive data with identical meaning on both sides. "This is generally false. Subtle but important differences in meaning arise from the way data is associated in each system." And making the interface work at a low level "removes from the other system the power of its model to explain the data and constrain their values and relationships, while loading the new system with the burden of interpreting primitive data that are not in the terms of its own model" (p. 257).

**Therefore (p. 258)**:
> Create an isolation layer that provides clients with functionality **in the terms of their own model**. The layer talks to the other system through its existing interface, requiring little or no modification. Internally, it translates in both directions.

**What the ACL is not**: a message-transport mechanism. It is "a mechanism that translates conceptual objects and actions from one model and protocol to another."

**Internal composition**:
- a **FACADE** for the bulky legacy interface — written strictly according to the other system's model, otherwise "you end up creating yet another model belonging neither to the other system nor to your own BOUNDED CONTEXT";
- an **ADAPTER** per SERVICE;
- a separate, lightweight, stateless **translator**: "the adapter's job is to know how to make a request; the actual conversion of conceptual objects is a distinct, complex task."

**Can be bidirectional**; the placement of communication links is a deployment decision with no conceptual scope. If integration requirements are massive, bringing the model closer to the external system is possible — "do it very carefully"; if that seems the natural solution for a large part of the problem, consider CONFORMIST.

**The Great Wall parable (p. 260)**: the Wall enabled regulated trade and defined a cultural boundary for two millennia, "but its construction was immensely costly and ruined at least one dynasty." "The benefit of isolation strategies must be weighed against their cost."

### SEPARATE WAYS (p. 261-262)

**Postulate**: "We must be ruthless when defining requirements. […] Integration is always expensive, and sometimes the benefit is small."

**Operational test — the three "no"s**:
1. no functionality calls between the two parts;
2. no interaction between objects touched by both;
3. no data sharing during the operation.

Then integration, even through translation, may be unnecessary. "Just because features are related in a use case does not mean they must be integrated."

**Consequence**: you close options. "It is difficult to merge models that developed in complete isolation"; if integration becomes necessary, translation layers will be complex.

### OPEN HOST SERVICE (p. 263)

**Situation**: the subsystem is in high demand; customizing a translator for each consumer burdens the team, and "the team may do the same thing over and over again."

**Therefore**: define a **protocol** that gives access to the subsystem as a set of SERVICES, open it to all who need to integrate, enrich it for common needs — and handle the idiosyncratic needs of a single team with a one-off translator, "so that the protocol stays simple and consistent."

**Conditions**: the resource must describe itself as a **coherent** set of SERVICES, and there must be a **significant number** of integrations. "Under these circumstances, it can make the difference between maintenance mode and ongoing development."

**Consequence**: other subsystems are **coupled to the host's model** and forced to learn its dialect — hence PUBLISHED LANGUAGE.

### PUBLISHED LANGUAGE (p. 264-265)

**Problem**: using one actor's model as the exchange language "essentially freezes it." For inter-company exchange, it is neither realistic nor desirable for one actor to adopt the other's model.

**Therefore**: "Use a shared language, well documented, capable of expressing the necessary domain information, as a common medium of communication, translating as needed to and from that language."

"Publishing" simply means: readily available, sufficiently documented for independent interpretations to be compatible.

**The language does not always have to be created**: the example of the DB2 interface subset — "very complex, but narrowly specified and meticulously documented." Complexity is neutralized by the small subset, documentation consists of naming that subset, and the application already knows how to speak DB2. Counterexample from the same project: using object-persistence abstractions as the interface "drove their persistence model deeper, making refactoring much harder."

**Network effect**: CML (Chemical Markup Language), XML for chemical structures — tools become cost-effective because they serve all producers. Double advantage of XML as a published meta-language: short learning curve, commercial parsers, abundant documentation.

### Unifying an Elephant (p. 266-268) — what deep integration costs

The blind men of Saxony: "each partly right, and all in error." Thesis: with integration, "they do not really need to agree on what an elephant is, but they will get a lot of value from simply recognizing that they disagree."

**The decisive point**: "**Unifying several models almost always means creating a new model**" (p. 267). None of the participants will abandon their model — "the one who touched the tail knows the elephant is not like a tree."

**Rule of minimalism (p. 268)**: "An elephant trunk is both more and less than a snake, but the 'less' is probably more important than the 'more.' Better to lack the ability to spray water than to have an incorrect feature of venomous fangs."

**Realistic conclusion**: "Deep integration between different BOUNDED CONTEXTS is impractical. Translation is limited to the parts of a model that can be rigorously stated in the other's terms."

### Decision table

| Situation | Pattern | Decisive criterion | Accepted cost |
|---|---|---|---|
| One team < 10, highly interdependent features, control of everything | **Single context** + CONTINUOUS INTEGRATION | Smoother user flow in a unified model | Total coordination; more abstract model if scope grows |
| Two teams share a part, close coordination | **SHARED KERNEL** | Identified common subset; compatible technologies | Special status of the kernel, consultation, cross-team tests, sub-daily integration |
| One-way dependency + common management + need for commitments | **CUSTOMER/SUPPLIER** | Shared goals possible; planning and budget | Negotiation, upstream acceptance tests, downstream availability |
| One-way dependency, unmotivated upstream, reasonable design | **CONFORMIST** | No common direction; broad interface | Non-ideal model, deepened dependency, additive extensions only |
| One-way dependency, difficult upstream design or unusable paradigm | **ANTICORRUPTION LAYER** | Wide conceptual gap; indispensable integration | A complex layer in its own right; risk of "Great Wall" |
| No call, no interaction, no data sharing | **SEPARATE WAYS** | The three "no"s (p. 261) | Options closed; later merging very difficult |
| Subsystem in high demand, described in SERVICES, numerous integrations | **OPEN HOST SERVICE** | Coherence in SERVICES + number of integrations | Protocol hard to design; others coupled to the host |
| Multi-party exchanges, need for medium stability | **PUBLISHED LANGUAGE** | Existing standard to evaluate first | The language must be stable, hence distinct from the host's model |

---

## 5. Transformations (p. 273-278)

"In general, **separating** contexts is fairly easy, but **merging** them or changing their relationships can be difficult." These transformations are "far too big for a single refactoring, or even a single iteration."

### SEPARATE WAYS → SHARED KERNEL

Reasons: translation overhead too high, duplication too obvious. Even if the goal is a single context, **start with a SHARED KERNEL**.

1. Assess: is each context **already** unified internally?
2. Put the process in place **before** writing shared code — code sharing, naming conventions, weekly integration, mandatory test suite. "The suite will be empty, so it should pass easily!"
3. Choose a **small** subdomain, duplicated, **outside the CORE DOMAIN**, simple or non-critical: it is the process being installed, not the model.
4. Group of 2 to 4 developers from both teams: synonyms, untranslated terms, basic tests.
5. One team implements; if a model problem arises, the group is called again.
6. Each team integrates the KERNEL.
7. Remove the translations that have become useless.

Then repeat, tackling more complex subdomains. Two merging approaches: keep one model and refactor the other, or **find a new model, presumably deeper**. For parts carrying different communities' jargon, defer "unless a breakthrough toward a deep model has occurred."

**Often preferable alternative**: **transfer responsibility** for common subdomains from one context to the other, refactoring applications to call the favored model, with no permanent integration.

### SHARED KERNEL → CONTINUOUS INTEGRATION

"This is not only a matter of resolving model differences. You will change team structures and, ultimately, the language people speak."

1. Solid continuous integration **separately** in each team; harmonize procedures.
2. Rotate members: a pool of people who understand both models.
3. Clarify the distillation of each model.
4. Merge the core domain into the KERNEL, in iterations, with temporary translation layers. "Once in the core domain, it is better to go fairly fast. It is a high-overhead phase, full of errors, to be shortened as much as possible […] But do not bite off more than you can chew."
5. Increase frequency up to continuous integration.
6. When the KERNEL covers almost everything: one large team, or two small ones sharing a continuously integrated base.

### Retiring a legacy system

At each iteration: identify a legacy feature that can be added **in a single iteration**; identify the necessary additions in the ACL; implement; deploy. After deployment to production: remove useless parts of the ACL; excise dead modules.

Counterintuitive note: "Ironically, the better the legacy system is designed, the easier it will be to remove. But poorly designed software is hard to dismantle piece by piece" (p. 277).

### Formalizing OPEN HOST SERVICE / PUBLISHED LANGUAGE

1. If an industry standard exists, evaluate it and use it.
2. Otherwise, refine the distillation of the host model.
3. Use the distilled CORE DOMAIN as the basis of the exchange language, with a standard paradigm (XML) if possible.
4. Publish the language. 5. Publish the architecture if it changes. 6. Build the translation layers. 7. Switch over.

**Final rule (p. 278)**: "**Do not conflate the exchange language and the host model.** Keeping them close reduces translation overhead […] But keep the right to strengthen the translation layer and diverge if the cost/benefit trade-off favors it."

---

## 6. Distillation — finding and isolating the core (p. 279-306)

**Definition**: "Distillation is the process of separating the components of a mixture to extract the essence in a form that makes it more valuable and more useful" (p. 279). Four Maxwell equations express all of electromagnetism: that is the reference for the targeted compression level.

**Five benefits** (p. 279): grasp the overall design; facilitate communication around a central model of manageable size; guide refactoring; focus effort on value; guide outsourcing and assignments.

**A scale of increasing commitment** (p. 284), to be read as an order of priority with increasing cost:

| Step | Pattern | Cost |
|---|---|---|
| 1 | DOMAIN VISION STATEMENT | One page, no code |
| 2 | HIGHLIGHTED CORE | Marking, little or no refactoring |
| 3 | GENERIC SUBDOMAINS | Package extraction |
| 4 | SEGREGATED CORE | Extensive refactoring, collective decision |
| 5 | COHESIVE MECHANISMS | Deep modeling |
| 6 | ABSTRACT CORE | Extensive reorganization and refactoring |

"A knife sharpens as you hone its edge" (p. 284).

**Three immediate trade-offs**: invest in the core and keep the rest **as generic as possible**; if something must remain secret, it is the core — "there is no reason to waste effort hiding the rest"; in case of time conflict, **first choose the refactoring that most affects the CORE DOMAIN**.

### CORE DOMAIN (p. 281-282)

Two distinct risks:

1. **The cost of incomprehensibility**: a system hard to understand is hard to change; a developer outside their zone gets lost; hence forced specialization, silos, reduced knowledge transfer, duplication, complexity.
2. **Losing the big picture**: "The hard reality is that not all parts of the design will be refined equally. Priorities must be set." Highly skilled developers "tend to gravitate toward technical infrastructure or toward domain problems that can be precisely defined without specialized business knowledge. These parts seem interesting to computer scientists, […] and make better résumé items." The core — "that part of the model that actually differentiates the application" — ends up entrusted to less experienced developers, and the application "never does anything compelling for users."

**The lived case (p. 281-282)** is the book's most concrete warning: best talent on mapping layers and messaging interfaces; a brilliant developer ships an elegant but **peripheral** comment system; meanwhile, "an incompetent developer turned the mission-critical 'loan' module into an incomprehensible tangle from which the project almost did not recover."

**Therefore (p. 282)**:
> Make the model smaller. Find the CORE DOMAIN and provide a way to distinguish it from the mass of the model and support code. Highlight the most valuable and most specialized concepts. **Make the CORE small.** Assign the best talent to it, and recruit accordingly. Spend effort on a deep model and supple design there. Justify any investment elsewhere by how it supports the distilled core. Keep the rest as generic as possible, with commercial components where appropriate.

**Choosing the core depends on the viewpoint**: a generic currency model suffices for most applications; a currency trading application will treat it as core. "The CORE DOMAIN of one application is the generic support component of another application." And identification evolves: "objects that seemed obviously central at first may turn out to have supporting roles."

### GENERIC SUBDOMAINS (p. 285-289)

**Therefore (p. 285)**:
> Identify cohesive subdomains that **are not the motivation of the project**. Factor them into general models that **carry no trace of your specialties**, in separate packages. Consider off-the-shelf solutions or published models. Once separated, give them lower priority and **avoid assigning your core developers to them**.

**Four criteria**: cohesive; non-motivating; recognizable as a concept that "a wide variety of businesses" would need; **expressible without trace of your business** (most often missed).

**The four options, with their costs**:

| Option | Pros | Cons |
|---|---|---|
| **Off the shelf** | Less code, outsourced maintenance, often more mature | Costly evaluation; "you cannot count on its correctness and stability"; difficult integration, sometimes a distinct context |
| **Published model** | Mature, "reflects the insights of many people," quality documentation | Imperfect fit, possible overengineering |
| **Outsource** | Core team stays on the core; "forces an interface-oriented design" | Specification time; cost of bringing it back in-house; variable quality |
| **In-house** | Easy integration, "exactly what you want and nothing more" | Lasting maintenance and training; "it is easy to underestimate time and cost" |

**"Generic doesn't mean reusable" (p. 289)**: seeking reusability would go **against** the motivation of distillation — invest as little as possible in support. The reuse that matters is often that of the **model**, not the code. And the reverse discipline is strict: introducing business elements into a generic part has two costs — future extension becomes reconstruction, and above all "these specialized models are even more valuable than the generic ones."

**The two time zones (p. 287-288)** — decision test:
- **Project A** (maritime freight): **established** need, mature core, real iterations, no off-the-shelf solution → in-house build by a temporary contractor adapting a BSD base. Success.
- **Project B** (insurance): no iteration, unknown requirements, a brilliant junior and a senior build a model "flexible enough for anything." Code never validated by use; project failed. Storing local time labeled with the time zone would have sufficed.

In both cases, the **clean separation** of the time-zone model from the core succeeds: a business-specific time-zone model would have coupled the two.

**Project Risk Management (p. 289)**: the temptation is to build the first end-to-end system on a support subdomain, which is easier. "This can defeat the risk-management objective." Therefore: "unless the team has proven skills and the domain is very familiar, the first-cut system should include part of the CORE DOMAIN, even a simple one."

### DOMAIN VISION STATEMENT (p. 290-291)

A **one-page** document, not a code artifact.

**Therefore**: write a short description of the CORE DOMAIN and its **value proposition**. Ignore what does not distinguish this model from others. Show how it serves and balances diverse interests. Stay narrow. Write early, revise often.

**What is in / out** — the implicit rule: the document is about the **model and its distinctive value**; infrastructure, UI, and SLAs have no place in it, even if they are important. (Example: in, passenger priorities and booking policies; out, the UI, web access, the animated logo, confirmation in 5 seconds.)

### HIGHLIGHTED CORE (p. 292-294)

**Problem**: the vision statement remains vague. Every developer must mentally filter the model constantly; this sifting "guarantees neither convergence between two people nor consistency in the same person from one day to the next." And heavy structural refactoring is difficult "without the very view we lack" — hence a lightweight solution.

**Therefore (p. 293)**: mark the elements of the CORE DOMAIN **inside the main repository of the model**. "Make it effortless for a developer to know what is in the core or outside it."

Three techniques:
1. **Distillation Document** — 3 to 7 airy pages: the essential conceptual elements and their main interactions. It is not a complete design document, it is an **entry point**. Three risks: not being maintained, not being read, multiplying information sources — "defeating the very purpose of cutting through complexity." Remedy: absolute minimalism, focus on central abstractions (more stable, so the document ages better). It must be understandable by **non-technical** members.
2. **Flagged Core** — the story of the 200-page "domain model" bought from a consortium: manually identify the handful of essential sections and provide navigation. "Two books of recyclable paper turned into a business asset with a few tabs and a yellow highlighter." The medium does not matter (UML stereotype, Javadoc, IDE): "as long as a developer can effortlessly see what is in the CORE DOMAIN."
3. **Distillation Document as Process Tool** — the most useful contribution in trunk-based development. "Changes to the CORE DOMAIN must have a large effect. Changes to widely used generic elements may require updating a lot of code, but should not create the conceptual shift that core changes create." Hence the governance rule:
   - the modification requires no document update → **complete autonomy**;
   - it does (core elements or relationships, or boundary moves) → **consultation**, then **immediate notification to all** and a new version of the document.

### COHESIVE MECHANISMS (p. 295-297)

**Problem**: classical encapsulation has limits — "the conceptual 'what' is submerged by the mechanistic 'how'"; a proliferation of methods that solve the problem obscures those that express it. This proliferation "is generally the symptom of a problem in the model." But sometimes the insight reveals that **part of the mechanism is itself conceptually cohesive**.

**Therefore (p. 295)**:
> Partition a conceptually cohesive mechanism into a separate **lightweight framework**. Watch particularly for **formalisms** or well-documented categories of algorithms. Expose its capabilities with an INTENTION-REVEALING INTERFACE. Other domain elements then delegate the subtleties of the "how."

**Warning**: "we are not talking about some sort of catch-all 'calculator'." The mechanism must be **narrowly focused on computation**.

**Criterion**: look for a studied, documented formalism; check that the mechanism **solves** what an expressive model **states**. Benefit: "recognizing a formalism moves part of the design's complexity to a studied set of concepts."

**Example (p. 295-296)**: the org chart. The model answers "who has the authority to approve this?"; the real complexity is **traversing** a tree. The formalism is the graph. You implement a small sufficient subset, not "a fully general graph." Two costs avoided: coupling the model to a particular resolution method, and cluttering the model with organization. Gain: declarative style, isolated manipulation code, proven, testable.

**Difference from GENERIC SUBDOMAIN (p. 296)** — formula to remember:
> "An expressive model proposes; a COHESIVE MECHANISM disposes."

The GENERIC SUBDOMAIN is founded on an **expressive model** of the business, "just less central, less important, less specialized." The mechanism **does not represent the business**: it solves a computation problem posed by the expressive modules.

**When the mechanism belongs to the core**: rare exception — highly specialized, proprietary algorithms (logistics scheduling, risk rating "kept so tightly that even most core developers were not allowed to see them"). The decision remains a cost-benefit one.

**Full Circle (p. 297)**: a year later, the graph framework is reabsorbed into the ENTITIES for performance reasons, keeping the declarative interface. "These full circles are frequent, but they do not return to their starting point."

### SEGREGATED CORE (p. 298-304)

**Problem**: elements half serve the core and half serve support; the core's cohesion is weak or invisible. "All this clutter and entanglement suffocates the core."

**Therefore (p. 298)**:
> Refactor the model to **separate** core concepts from supporting actors, and **strengthen the core's cohesion while reducing its coupling** to the rest. Factor all generic or supporting elements into other objects and packages, **even if this means refactoring in a way that separates tightly coupled elements**.

"The same principle as for GENERIC SUBDOMAINS, but in the other direction": start from the core and push the rest out. **What is done with the residue is not the most important thing** — "in the short term, any easy solution will do, as long as focus on the SEGREGATED CORE is retained."

**Four steps**:
1. Identify a core subdomain.
2. Move the classes into a package **named after the concept that links them**.
3. Refactor to **carve away** data and features that are not direct expressions of the concept; make outgoing references **explicit and self-explanatory**; "do not spend too much time being perfect."
4. Refactor the remaining core to make relationships and interactions simpler — "this becomes a permanent refactoring goal."

**Accepted costs**: the separation may make some links **more obscure**; a nicely cohesive package may be **broken** — "it is a net gain, because the greatest added value of enterprise software comes from company-specific aspects"; and it is a lot of work, absorbing developers "in changes all over the system."

**When**: "a large BOUNDED CONTEXT critical to the system, but where the essential part of the model is obscured by a large amount of supporting capability."

**Evolving collective decision (p. 299)**: the whole team must migrate together. The challenge: "constrain everyone to the same definition of the core without freezing that decision." An individual or pair **cannot act unilaterally**.

**Freight case study (p. 299-304)** — the most concrete. The "bottom line" reflex would target pricing and invoices. But the vision statement decides: "increase visibility of operations and provide tools to satisfy customer requirements faster and more reliably." The application is for **front-line operators**: all monetary concerns are relegated to support, the focus is **cargo handling and delivery** → package `Delivery` marked `<<core>>`.

Two model changes, not just moves:
- `Customer Agreement` now **constrains** `Handling Step` — "typical of insights that tend to emerge when the team segregates the core";
- the agreement is attached directly to `Cargo` instead of going through `Customer`: at the moment of actual delivery, it is the agreement that matters, and the important scenarios become direct;
- `Customer` leaves the core: the basic model of a customer is fairly generic;
- `Leg`: there is a strong argument to keep it, but cohesion is stronger with `Transport Schedule`, `Routing Service`, and `Location`, outside the core. "If many of the stories involved Legs, I would move it into Delivery and suffer the awkwardness of its separation."

**Decision criterion to retain**: **the core is defined by the stories the model must tell**, not by the apparent centrality of a concept.

### ABSTRACT CORE (p. 305-306)

**Problem**: even the core has too much detail. Splitting into subdomains works, but "sometimes creating separate packages can obscure or even complicate interactions."

**Idea**: "Cut **horizontally** rather than vertically." Factor the abstract types that most interactions cross. Warning: "we are not looking for a technical trick here" — the technique is only worth it if polymorphic interfaces correspond to **fundamental domain concepts**.

**Therefore**: identify the most fundamental conceptual elements, factor them into abstract classes or interfaces, design that abstract model to express **the essence of the interaction** between significant components, place it in its own package; specialized classes go into per-subdomain packages and reference the core, **not other specialized packages**.

**Realism criterion**: "The process of factoring the abstract core is not mechanical." Simply moving the most-referenced classes would produce "a meaningless jumble." It requires "some redesign" — a case of refactoring toward deeper insight. The ABSTRACT CORE should look much like the Distillation Document, "of course, the ABSTRACT CORE will be code, so more rigorous and more complete."

### Where to put refactoring effort (p. 306)

Evans **rejects both XP answers**:
1. "start anywhere, everything must be refactored" — impractical outside teams made 100% of very good programmers;
2. "where it hurts, I refactor what is needed to finish my task" — "tends to peck at the edges, treat symptoms while ignoring root causes, avoid the worst tangles."

**The two replacement rules**:
1. In pain-driven refactoring, check whether the **root** involves the CORE DOMAIN or its relationship to a supporting element; if so, "grit your teeth and fix that first."
2. When you can refactor freely, focus on **better factoring of the CORE DOMAIN**, on its segregation, and on purifying supporting subdomains.

### Who does the work (p. 283-284)

**The vicious circle**: the strongest developers are diverted from the core to support; without domain knowledge, they are of little use there, which reinforces the tendency. "Lack of knowledge keeps them away from the work that would build domain knowledge."

**The way out**: a team of solid developers, **committed over the long term**, custodians of domain knowledge, paired with one or more business experts. Two clear exclusions: no short-term external expertise on core mechanics ("a temporary member is a leak in the bucket"); and **the CORE DOMAIN cannot be bought** — business frameworks have not convinced, except as PUBLISHED LANGUAGES. "No shortcuts. No silver bullets."

---

## 7. LARGE-SCALE STRUCTURE (p. 307-347)

### The original problem (p. 307-308)

A satellite communications simulator: the model is good, but developers no longer know **where to look**, where to put a new class, what the small packages mean. Diagnosis:

> "A key domain concept was missing. But this time it was not one or two classes missing from the object model, it was **a missing structure for the model as a whole**." (p. 307)

The solution: impose a layered structure, then **refactor to conform the code**; layers, modules, and objects **co-evolve**. Crucial point: these layers "were neither modules nor a code artifact," but "an overarching set of rules constraining the boundaries and relationships of any particular module or object."

### The pattern (p. 308-309)

> "Design a pattern of rules or roles and relationships that covers the whole system and allows understanding the place of a part in the whole, even without knowing the details of that part's responsibility."

A large-scale structure is **a language** for talking about the system in broad strokes. It "can guide design as much as aid understanding." "You cannot represent most large-scale structures in UML, and you do not need to."

**It is optional**: on a small team and a simple model, well-named MODULES, a little distillation, and informal coordination suffice.

### EVOLVING ORDER (p. 310-311)

**The double critique**, the chapter's core argument:
- on one side, imposed architectures "can strip application developers of the familiarity and technical power of the programming language itself" and **freeze many decisions upstream**, becoming a "straight jacket" — and "your managers think the architecture is finished";
- on the other, the "design free-for-all" produces systems no one grasps as a whole.

> "The problem is not the existence of guiding rules, but the **rigidity** and the **source** of those rules. If the rules governing the design truly correspond to the circumstances, they will not hinder but will push development in a useful direction." (p. 310)

**Therefore**: "Let that large-scale conceptual structure evolve with the application, possibly changing to a completely different type of structure along the way. Do not over-constrain the detailed design and model decisions that must be made with detailed knowledge."

**The accepted trade-off**: "Choosing to use a large-scale structure privileges the manageability of the model as a whole over the optimal structuring of individual parts." Mitigated by a well-fitted, minimally constraining structure.

**Validity constraints**: applicable across contexts; it will lose traits tied to a particular model and develop those corresponding to deep insights; it must accommodate external systems over which there is no control.

**Dosage**: "Since a poorly fitted structure is worse than no structure, it is better not to aim for exhaustiveness, but for a minimal set that solves the problems that have appeared. **Less is more.**" Exceptions must be **flagged**; if they multiply, change or abandon the structure.

### SYSTEM METAPHOR (p. 312-313)

"A SYSTEM METAPHOR is a loose large-scale structure, easily understood, and harmonious with the object paradigm." Because it is only an analogy, different models can project onto it approximately — hence its possible use in several contexts.

**The firewall example is also the warning**: the metaphor shaped an entire product category, understood by novices, "but it is an inaccurate analogy, and its power cuts both ways" — insufficiently selective barriers, no protection against internal threats (WLAN). "The firewall's clarity was a blessing, but all metaphors carry baggage."

**Therefore**: adopt the analogy when it "captures the imagination" and guides thinking; organize the design around it, absorb it into the UBIQUITOUS LANGUAGE. "As all metaphors are inaccurate, continually reexamine the metaphor […] and be ready to abandon it if it gets in the way."

**When it harms**: two symmetrical risks — the design takes on undesirable aspects of the analogy, or "the analogy, though seductive, is not relevant."

**Critique of the "naïve metaphor"**: Evans rejects the term applied to the domain model. "A mature domain model is nothing naïve"; "payroll processing is like an assembly line" is far more naïve than a model born of knowledge-crunching iterations. "The term 'naïve metaphor' should be dropped." Final position: among XP's twelve practices, "the role of SYSTEM METAPHOR could be filled by the UBIQUITOUS LANGUAGE."

### RESPONSIBILITY LAYERS (p. 314-319)

**Problem**: "When every individual object has artisan responsibilities, there are neither guidelines, nor uniformity, nor ability to handle large portions of the domain together."

**Idea**: some domains have a **natural stratification** — "some concepts and activities take place against the background of other elements that change independently and at a different pace, for different reasons." But **ad hoc layering**, inferred from dependency direction, "although it makes dependencies easier to trace […] does not give much insight into the model nor guide modeling decisions. We need something more intentional."

**Therefore (p. 315)**:
> Look at conceptual dependencies and the **rhythms and sources of change** of different parts of the domain. Identify the natural strata and erect them into **broad abstract responsibilities**. These responsibilities must **tell a story** of the high-level purpose and design of the system. Refactor so that the responsibilities of each object, AGGREGATE, and MODULE fall into **a single** layer.

Adapted variant: the **RELAXED LAYERED SYSTEM**, which allows access to any lower layer.

**The routing example (p. 315-319)** — the book's best case of structure/model co-evolution.

First stratification, born from observing the domain: you can talk about **transport schedules** without referring to the cargo on board, whereas it is hard to track a cargo without referring to the transport carrying it.

| Layer | Content | Criterion |
|---|---|---|
| **Operations** | Past, present, planned activities: `Cargo`, `Route Specification`, `Itinerary` | The focus of daily activity |
| **Capability** | Resources the company relies on: `Transit Leg` | Ships are scheduled; their capacity may or may not be used |

**Decisive nuance**: "if we were focused on operating a fleet, Transit Leg would be in Operations. But the users of this system do not care about that problem." **The layer is defined by the concerns of the system's users, not by an essence of the business.**

**The `Customer` case**: transient in a parcel service for individuals → operational; in a business living on recurring business → **Capability**. "As you can see, it was not a technical decision. It was an attempt to capture and communicate domain knowledge" (p. 317).

**Feedback effect on the design**: since the `Cargo → Customer` association can only be traversed in one direction, the `Cargo` REPOSITORY must offer `byCustomerId(trackingId)`. "There were good reasons to design it that way anyway, but with the imposition of the large-scale structure, it is now a requirement." **A structure does not only describe: it imposes contracts.**

**Second stratification**: after a few weeks, a third layer — the `Router` "is not part of operational realities nor of current plans. It helps make decisions about changing those plans" → **Decision Support**.

**The discordant element**: the `is preferred` attribute on `Transport Leg` exists to bias the Router (preference for its own ships). "This attribute has nothing to do with 'Capability.' It is a policy driving decision-making." Hence extraction of a **`Route Bias Policy`** on the Decision Support side, and refocusing `Transport Leg` on transport capacity. "A large-scale structure founded on deep understanding of the domain will often push the model in directions that clarify its meaning" (p. 318).

**Tooling rule**: the UML diagram only communicates the layering; "the diagram is not the model. It is not the LARGE-SCALE STRUCTURE either." For every situation where layers must be distinguished, you must **invent a way to see them** — layer navigation, or at minimum a report. **A structure invisible in the repository is not operative**, even if it is right.

**Three qualities to preserve (p. 323)**:
- **Storytelling** — the layers tell the domain's realities or priorities; choosing a structure is "less a technical decision than a business modeling decision";
- **Conceptual dependency** — high concepts make sense against the background of lower layers, which remain meaningful on their own;
- **CONCEPTUAL CONTOURS** — the layer absorbs the cleavage between objects that change at different paces or for different reasons.

**Recurring families**: **Potential** ("what can be done?"), **Operation** ("what is being done?" — operational objects can reference Potential objects, never the reverse), **Decision Support**, **Policy**, **Commitment**. **Firm limit: four, possibly five layers.** Beyond that, "the complexity problems the structure was supposed to solve come back in another form. The large-scale structure must be distilled fiercely" (p. 325).

### KNOWLEDGE LEVEL (p. 326-332)

Separates a **describing and constraining meta-level** from the structure and behavior of the base model. Two departures from RESPONSIBILITY LAYERS: dependencies go both ways (it is not a layer), and the pattern does not aim for generality. It coexists with other structures as "an additional dimension of organization."

**Severe warning**: "like all powerful ideas, REFLECTION and KNOWLEDGE LEVELS can intoxicate. This pattern should be used sparingly." Indirection reintroduces obscurity, configuring eventually requires meta-level programming skills, and data migration does not disappear. "It is not strictly necessary" and may fall away when it no longer "pulls its weight."

### PLUGGABLE COMPONENT FRAMEWORK (p. 333-335)

The most demanding structure. It appears in a "very mature, deep, and distilled" model, often after several applications of the same domain: an ABSTRACT CORE of interfaces and interactions plus a central hub — "an ABSTRACT CORE within a SHARED KERNEL" — with components possibly spanning several contexts.

**Two costs**: interface precision and model depth; and above all **loss of freedom** — changing the model means changing the protocol of all components, so "the continuous refinement process, refactoring toward a deeper vision, is more or less frozen."

**Rule**: "A PLUGGABLE COMPONENT FRAMEWORK should not be the first large-scale structure applied to a project; nor the second" (p. 333). AIDS Memorial Quilt metaphor: few constraints, very explicit, freeing local expression.

### The right dosage (p. 322, 336-337)

The scale runs from the "very loose" SYSTEM METAPHOR to the "restrictive" PCF. Within a single pattern, the degree of constraint remains a choice: RESPONSIBILITY LAYERS can simply factor concepts and dependencies, or also impose communication patterns.

> "The more restrictive a structure is, the more it increases uniformity […] If the structure is well fitted, the rules will probably push developers toward good designs." But "the most important contribution of the large-scale structure is the conceptual coherence and domain intelligence it provides. Every structural rule should make development easier."

The HazMat example (p. 320-322) gives the test of "too much": a conceptually correct design is rejected because an operational object would depend on a Decision Support object — the dependency goes **up** instead of down. The alternative design "is not necessarily better": it is **collective coherence** that decides. "And if the structure forced many awkward design choices, then, in accordance with EVOLVING ORDER, it should be evaluated and perhaps modified, or abandoned."

### The four levers of structural refactoring (p. 337)

Against the accusation of returning to waterfall: "the only way to find a useful structure is a very deep understanding of the domain and the problem, and the practical path to that understanding is an iterative development process." Since the final structure is not available at the start, four levers:
1. **Minimalism** — a loose, minimal structure already prevents chaos.
2. **Communication and self-discipline** — the structure must enter the UBIQUITOUS LANGUAGE and be exercised relentlessly, otherwise "structures tend to decay," being in neither code nor tests.
3. **Transformation** — a structured design restructures more easily than an unstructured one.
4. **Distillation** — fewer mechanisms in the core, hence less to restructure; it applies to the structure itself.

### LSS and the other two principles (p. 339-343)

- **Within a context**: the meaning of layer names is restricted there; this "raises the complexity ceiling" a unified context can bear.
- **On the CONTEXT MAP**: the structure organizes the map, its terminology holding for the whole project.
- **Legacy**: saying that its SERVICES are confined to a few layers concisely describes its scope; via a FACADE, fit each SERVICE into a layer.
- **Limit**: one structure per context, another at the neighbor's, a third for the map — "but going too far down that road erodes the value of the large-scale structure as a unified set of concepts."
- **With distillation**: the structure illuminates relationships in the CORE DOMAIN and between generic subdomains; distinguishing potential, operations, policy, and decision support **distills a fundamental intuition of the business**.

---

## 8. Assessment First — where to start (p. 343-346)

The answer to "what to do first?" is a **diagnosis**, not a pattern: "strategically, the most important thing is to start from a clear assessment of the current situation."

Six questions:
1. A **CONTEXT MAP**: can it be arrived at coherently, or are there ambiguous situations?
2. **Language**: is there a UBIQUITOUS LANGUAGE? Is it rich enough?
3. What is **important**: is the CORE DOMAIN identified? Does a VISION STATEMENT exist? Can one be written?
4. Does **technology** work for or against MODEL-DRIVEN DESIGN?
5. Do developers have the necessary **technical skills**?
6. **Do they know the domain**? Are they interested in it?

"You know less about this project than you ever will" — but the answers show what is urgent. Then refine, especially the map and the vision.

### Who decides (p. 344-347)

**"Traditionally handed-down" architecture**, developed before the project by a more powerful team, "generally does not work very well."

Two styles that have value:
- **structure emerging from application development** — a disciplined team arrives at shared principles through EVOLVING ORDER; a person in a lookout role keeps unity — "less the source of all those decisions than an arbitrator and communicator";
- **client-oriented architecture team** — paired with application teams. "On an org chart, it can look exactly like the traditional architecture team, but it is in reality distinct in each of its activities."

**Four requirements**: reach the whole team (otherwise it is pointless); absorb feedback from the field (depth exists only among application developers); allow evolution (decisions carved in stone remove options); **do not siphon off the best people** — "that is a failure scenario."

**Minimalism and humility**: "almost everything gets in something's way, so it had better be worth it." And "one good idea calls for another and you end up with an oversized and counterproductive architecture."

**Specialist objects, generalist developers**: narrow responsibility applies to objects, not teams — "a good project has plenty of people poking their noses into other people's business… It is effectively chaotic." Over-specialization "cuts the steam to DDD."

**Technical frameworks**: same dosage, same traps. Otherwise "they either stifle the creativity of application development, or they get bypassed, in practice leaving application development with no architecture at all." Hence the stigmatized formula: "do not write frameworks for idiots."

---

## Table of strategic failure signals

| Signal | What it indicates | Page |
|---|---|---|
| Two teams use the same word for two things | False cognate — unbounded context | 241 |
| The same concept is implemented twice | Duplicated concepts | 240 |
| A context map embellishes reality | The map must describe, not prescribe | 245, 272 |
| Layers exceed four or five | Oversized structure | 325 |
| The structure forces "many awkward choices" | Poorly fitted structure; evaluate, modify, abandon | 322 |
| Configuring the system requires programming skills | KNOWLEDGE LEVEL overused | 330 |
| A PCF applied early | Refinement is frozen | 333 |
| No one knows anymore what is in the core | HIGHLIGHTED CORE absent or outdated | 292 |
| The core is entrusted to the least experienced developers | The book's most insidious risk | 281 |
| The framework is bypassed | No architecture in practice | 347 |
| The legacy cannot be dismantled piece by piece | It was poorly designed | 277 |

## Checklist — strategic review

- [ ] Does every model have a name, a context, and a written boundary?
- [ ] Does the map describe reality, or the dreamed organization?
- [ ] Does every inter-context relationship match a **named** pattern, with its accepted cost?
- [ ] Is there any integration that does not go through explicit translation?
- [ ] Is the CORE DOMAIN small, named, visible in the repository, and entrusted to the best?
- [ ] Does a change touching the core trigger consultation and a document update?
- [ ] Do generic subdomains still carry traces of the business?
- [ ] Is the large-scale structure optional, minimal, with flagged exceptions?
- [ ] Does a structural rule make development **easier**? If not, remove it.
