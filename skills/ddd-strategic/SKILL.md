---
name: ddd-strategic
description: Strategic design (Evans) — BOUNDED CONTEXT, CONTEXT MAP, context relations, CORE DOMAIN. When deciding to split a model or positioning yourself against a legacy system.
---

# Strategic DDD — boundaries, core, structure

Full reference: `docs/agent-kit/ddd/05-strategic-design.md`.

**Scope**: this skill owns the **choice of models and relations** (how many contexts, which relation, which core). Concrete wiring — transport, implementation ACL, events, sagas — is in `ddd-integrating`. Technical component boundaries and the Dependency Rule are in `clean-architecture`. A relation chosen here must be made explicit there, not inferred from the code.

**When this skill applies**: the problem is no longer “how to write this object” but “**how many models**, and which one governs what”. The decisions are conceptual **and political**: “these are the decisions where design and politics intersect” (p. 233).

## 1. First of all: map

A context map is drawn from what exists, without correcting it:

1. **Name** each model in play — including the **implicit** models of non-object-oriented subsystems (a SQL batch has a model).
2. **Delineate**: where the model applies, in terms of teams, parts of the application, codebases and schemas.
3. **Describe** the points of contact and the translation, underlining any sharing.
4. **Name the dragons**: a tangled and inconsistent model is drawn as it is. Do not reorganize before you have an unambiguous map.

> “Do not change the map before the change in reality is made.” (p. 245)

**Mistake not to make**: presenting the target map as if it described what exists. “Unification contexts must reflect the real practice of teams, not the ideal organization” (p. 272).

### BOUNDED CONTEXT ≠ MODULE

| | BOUNDED CONTEXT | MODULE |
|---|---|---|
| Nature | Conceptual and organizational decision | Implementation mechanism (package, namespace) |
| What it communicates | “This model does not hold beyond this point” | “These elements go together” |
| Risk | None if explicit | **Masking** a model divergence (p. 239) |

“Technical tools can help us communicate and implement conceptual questions, they do not solve our conceptual problems.”

### The two kinds of damage from an unbounded model

- **Duplicated concepts**: two implementations of the same concept, diverging in rules and data.
- **False cognates**: the same word for two things. “Somewhat less frequent, but more insidiously harmful” (p. 241).

The early signal is **always** a language confusion.

## 2. Choosing a relation between contexts

Three variables: **control over the other model**, **cooperation between teams**, **degree of functional and data integration** (p. 250).

| Situation | Pattern | Decisive criterion | Cost to state |
|---|---|---|---|
| One team < 10, highly interdependent features | **Single context** + CONTINUOUS INTEGRATION | Control of everything | Full coordination |
| Two teams share a part, close coordination | **SHARED KERNEL** | Compatible technologies, identified subset | Kernel with special status, consultation, cross-tests |
| One-way dependency + shared management | **CUSTOMER/SUPPLIER** | Shared goals; budget possible | Negotiation, acceptance tests on the upstream side |
| Upstream with no motivation, reasonable design, large interface | **CONFORMIST** | No shared direction | Non-ideal model, deep dependency |
| Upstream with no motivation, difficult design, small interface | **ANTICORRUPTION LAYER** | Large conceptual gap | A complex layer in its own right |
| No call, no interaction, no data sharing | **SEPARATE WAYS** | The three “none” (p. 261) | Options closed, future merge very difficult |
| Highly demanded subsystem, described in SERVICES | **OPEN HOST SERVICE** | Significant number of integrations | Protocol to design, others coupled to the host |
| Multi-party exchanges, need for stability | **PUBLISHED LANGUAGE** | Existing standard to evaluate first | Stable language, hence distinct from the host's model |

**Procedure**: start with SEPARATE WAYS (“yes, you would not have included them if you did not need integration — but be really sure”), then, if integration is indispensable, CONFORMIST or ACL.

**Cost rule**: “There is a overhead to any integration […] Integration can be very valuable, but it is always expensive. We should be sure it is really necessary” (p. 260).

### ANTICORRUPTION LAYER — the three mistakes to avoid

1. **Passing primitives around.** “This is generally false”: subtle differences in meaning arise from the way data is associated in each system (p. 257). A low-level interface removes from the other system the power of its model and burdens ours with interpreting foreign primitives.
2. **Confusing ACL and message transport.** The ACL translates **conceptual objects and actions**.
3. **Mixing responsibilities.** A FACADE written strictly according to the other system's model; an ADAPTER per SERVICE; a separate, lightweight, stateless translator. Otherwise “you end up creating yet another model that belongs neither to the other system nor to your own BOUNDED CONTEXT”.

**Cost safeguard**: the Great Wall parable (p. 260) — effective isolation, ruinous construction. “The benefit of isolation strategies must be weighed against their cost.”

### Unifying two models (p. 266-268)

- “**Unifying several models almost always means creating a new model**”: no participant will abandon their own.
- **Minimalism**: “An elephant's trunk is both more and less than a snake's, but the ‘less’ is probably more important than the ‘more’. Better to miss the ability to spray water than to have an incorrect feature of venomous fangs.”
- “Deep integration between different BOUNDED CONTEXTS is impractical.”

## 3. Transformations

Separating is easy; merging is hard. Never present a merge as ordinary refactoring.

| From → to | First step | Trap |
|---|---|---|
| SEPARATE WAYS → SHARED KERNEL | Install the **process** (weekly integration, tests, conventions) before writing shared code; start with a small subdomain **outside the core** | Wanting to start with the core |
| SHARED KERNEL → CONTINUOUS INTEGRATION | Solid continuous integration in each team, then people rotation, then core merge | “Do not bite off more than you can chew” |
| Legacy → new | One feature removable **per iteration**, through the ACL, followed by removal of useless translations | Believing a poorly designed legacy can be dismantled easily |
| Ad hoc protocol → PUBLISHED LANGUAGE | Evaluate an existing standard, otherwise distill the host's core | **Assimilating the exchange language and the host model** |

In a merge, the alternative often preferable to the SHARED KERNEL is **responsibility transfer**: refactor applications to call the favored model, without permanent integration.

## 4. Distillation — finding the core

A **scale of increasing cost**. Do not skip steps.

| Step | Pattern | What it costs |
|---|---|---|
| 1 | **DOMAIN VISION STATEMENT** | One page |
| 2 | **HIGHLIGHTED CORE** | Marking + governance |
| 3 | **GENERIC SUBDOMAINS** | Package extraction |
| 4 | **SEGREGATED CORE** | Extensive refactoring, collective decision |
| 5 | **COHESIVE MECHANISMS** | Deep modeling |
| 6 | **ABSTRACT CORE** | Reorganization |

### CORE DOMAIN

> “Make the model smaller. Find the CORE DOMAIN […] **Keep the CORE small.** Assign the best talent to the CORE DOMAIN […] Justify any investment in another part by how it supports the distilled CORE.” (p. 282)

**The core is defined by the stories the model must tell**, not by the apparent centrality of a concept (p. 302), nor by “bottom line” concerns (p. 300). It depends on the **point of view**: a generic currency model elsewhere can be the core of a trading application.

**The most insidious risk in the book (p. 281)**: highly skilled developers gravitate toward infrastructure or “cleanly definable” problems — more interesting, more CV-enhancing. The core, “that part of the model that really differentiates the application”, is entrusted to the least experienced. Consequence: the application “never does anything compelling for users”.

**Immediate trade-offs**:
- in case of a time conflict, choose the refactoring that affects the core **the most**;
- what must remain secret is the core;
- keep everything else as generic as possible.

### GENERIC SUBDOMAINS

Four criteria: cohesive; not a motivator of the project; recognizable as a concept of general interest; **expressible without any trace of your business**.

Four options, to be decided explicitly: off-the-shelf, published model, outsourcing (with **written acceptance tests**), internal implementation.

> “**Generic doesn't mean reusable**” (p. 289): seeking reusability works against the motivation of distillation. The reusability that matters is that of the **model**.

### HIGHLIGHTED CORE — the most useful part in practice

- Distillation document: **3 to 7 airy pages**, understandable by non-technical people, focused on central abstractions. Three risks: not maintained, not read, multiplies sources of information.
- Marking in the repository: “Make it so that it makes no difference to a developer to know what is in the core” — free support (stereotype, annotation, IDE).
- **Governance**: if the change does not require updating the document → full autonomy. If it does → **consultation**, then notification to all and a new version of the document.

### SEGREGATED CORE and ABSTRACT CORE

SEGREGATED CORE: start from the core, push support outward, **even if that separates tightly coupled elements**. Four steps; the residue does not matter in the short term. Accepted cost: breaking a cohesive package, obscuring some links. **Collective** decision: “an individual cannot act unilaterally”.

ABSTRACT CORE: cut **horizontally** — factor out the interfaces most interactions cross. Valuable only if those interfaces correspond to **fundamental concepts**. “The abstract core factoring process is not mechanical”; moving the most-referenced classes produces “meaningless disorder”.

### Where to put effort (p. 306)

Reject the two XP answers: “start anywhere” and “refactor just enough to finish the task” (which “nibbles at the edges”). Two rules:
1. If the root of the pain involves the core, “grit your teeth and fix that first”.
2. Otherwise, improve the factoring of the core, its segregation, and purify the generics.

## 5. LARGE-SCALE STRUCTURE — with caution

**Optional.** “Since a poorly fitting structure is worse than no structure at all, it is better not to aim for exhaustiveness, but for a minimal set that solves the problems that have appeared. **Less is more.**” (p. 311)

**EVOLVING ORDER**: “The problem is not the existence of guiding rules, but the **rigidity** and the **source** of those rules” (p. 310). Let the structure evolve; do not over-constrain details.

| Structure | Strength | When |
|---|---|---|
| **SYSTEM METAPHOR** | Very loose | A concrete analogy really guides decisions — and remains revisable |
| **RESPONSIBILITY LAYERS** | Medium | Natural strata, defined by **users' concerns**; **at most 4-5 layers** |
| **KNOWLEDGE LEVEL** | Strong, in homeopathic doses | Genuinely meta variability; “can go to one's head” |
| **PLUGGABLE COMPONENT FRAMEWORK** | Maximum | Very mature model only; “neither the first structure of the project, nor the second” |

**Three qualities of a good layer (p. 323)**: storytelling (it tells the domain), conceptual dependency (the top has meaning on the foundation of the bottom), CONCEPTUAL CONTOURS (it absorbs a shear in rhythm or cause).

**Recurring families**: Potential (“what can be done?”), Operation (“what is done?” — operational objects reference Potentials, never the reverse), Decision Support, Policy, Commitment.

**Fit test**: a good structure **changes the model**. Canonical example: an `is preferred` attribute on a `Transport Leg` turns out to be a policy → extraction of a `Route Bias Policy` on the Decision Support side (p. 318). And the `Cargo → Customer` association being traversable in only one direction, the repository must expose `byCustomerId`: “with the imposition of the large-scale structure, it is now a requirement”.

**Failure test**: if the structure forces “many awkward choices”, “it should be evaluated and perhaps modified, or even abandoned” (p. 322).

**Tooling rule**: a structure that nothing in the repository makes visible is not operative. “The diagram is not the model. It is not the LARGE-SCALE STRUCTURE either.” (p. 319)

## Strategic checklist

- [ ] Does each model have a name, a boundary and a distinct reason to exist?
- [ ] Does the map describe what exists, with its dragons, rather than an ideal?
- [ ] Is each inter-context relation named, with its cost written down?
- [ ] Does any integration pass raw untranslated data? (classic ACL mistake)
- [ ] Is the core small, named, visible, entrusted to the best people?
- [ ] Do generic subdomains still carry traces of the business?
- [ ] Is the large-scale structure optional, minimal, with exceptions flagged?
- [ ] Does each structural rule make development **easier**? If not, remove it.
