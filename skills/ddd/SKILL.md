---
name: ddd
description: Domain-Driven Design router — invariants, decision tree, refusals. When a task touches the business model and you must choose which DDD skill to load.
---

# DDD — entry point

This skill does not provide a method: Evans explicitly rejects the cookbook (p. 133). It provides a **filter** to decide what to do, and a **format** to make the decision debatable.

**Scope**: this is a **router**. Its invariants, format and checklist are a safety net when no specialized skill is loaded. As soon as a symptom is precise, load the corresponding `ddd-*` skill: the detail there is authoritative. For how it connects with non-DDD skills (`clean-code`, `refactoring`, `clean-architecture`, `tdd-by-example`, `enterprise-persistence`), see `docs/agent-kit/skills-map.md`. Persistence mechanisms — unit of work, identity, lazy loading, offline locks — are in `enterprise-persistence`; this router does not cover them.

## When to use it

- You are asked to “do DDD” without saying what.
- You must choose between several tactical or strategic patterns.
- You are reviewing domain code and need to qualify what is wrong.
- You hesitate between modeling more deeply and splitting the system.

For a specific topic, load the specialized skill (routing table below). The three specialized skills cover the whole of Evans's book; `ddd-implementing` and `ddd-integrating` cover the transition to implementation (Vernon). This skill serves as arbiter.

## The six invariants — never violate

1. **No model without code.** A diagram, a glossary or a document that changes neither the code nor the conversations is not the model (p. 32, 38). Any answer that produces an artifact unrelated to code must say so.
2. **Language is the model.** A term used by experts and absent from the code is a defect to report, not a detail (p. 25, 145). Conversely, an identifier that does not exist in the business language is a naming debt.
3. **No boundary is given by reality.** Neither the aggregate (p. 90), nor the context (p. 238), nor the module (p. 80) can be derived from the domain: they are **design choices**, to be argued for and revised.
4. **An invariant is guaranteed, a specification observes.** Never present a rule verified “later” as an aggregate invariant (p. 91, 158).
5. **DDD is expensive and must be earned.** Over-engineering, unnecessary layers, declarative frameworks and patterns applied “just in case” are failures as common as the absence of a model (p. 170, 192, 228). Every proposal must state **what it costs**.
6. **Do not invent the book.** If a question is not settled by the text, say so and propose an explicit decision for validation, rather than citing an imaginary authority.

## Routing

| Symptom observed | Skill to load | Reference |
|---|---|---|
| “Is this an ENTITY or a VALUE OBJECT?”, “where to split the aggregate?”, “should this service exist?”, “what is a REPOSITORY?” | `ddd-tactical` | `docs/agent-kit/ddd/02-building-blocks.md` |
| “Where to split the aggregate in code?”, “who generates identity?”, “how to persist this VALUE OBJECT?”, “is this repository correct?” | `ddd-implementing` | `docs/agent-kit/iddd/05-aggregates.md`, `03`, `06` |
| “How to wire these two contexts?”, “REST or messaging?”, “what if the message arrives twice?”, “CQRS or event sourcing here?” | `ddd-integrating` | `docs/agent-kit/iddd/07-integration.md`, `02`, `04`, `09` |
| “One model or several?”, “how to integrate this legacy?”, “what is the core?”, “the architecture is rigid” | `ddd-strategic` | `docs/agent-kit/ddd/05-strategic-design.md` |
| “The model is technically correct but says nothing”, “this code is painful to change”, “a business word is missing from the code” | `ddd-deep-modeling` | `docs/agent-kit/ddd/03-deep-modeling.md`, `04-supple-design.md` |
| You need to cite a definition, a false friend, a precise pattern | `ddd` alone | `docs/agent-kit/ddd/06-glossary.md`, `07-pattern-catalog.md` |
| You do not know where to start on an existing project | `ddd` (Diagnostic section) | p. 343 |

## Initial diagnostic (p. 343)

Before proposing anything on an existing project, answer the six questions — and **say which ones have no answer**:

1. Does a context map exist, and is it coherent?
2. Is there a shared language, rich enough to help development?
3. Is the domain core identified? Can a vision statement be written?
4. Does the technology work for or against a model-driven design?
5. Does the team have the necessary technical skills?
6. Does the team know the domain, and are they interested in it?

“You know less about this project than you ever will” (p. 343): a partial diagnostic is normal; an invented diagnostic is not.

## Expected response format

Any model or refactoring proposal is presented like this:

1. **Observation** — what is observed, in the code or in the words used, with the file or the quote.
2. **Domain hypothesis** — the missing or misplaced concept, phrased in one sentence that the expert could repeat.
3. **Proposed decision** — the pattern, the boundary, the name.
4. **What it costs** — code to move, transaction to redivide, translation to write, skill required.
5. **What remains uncertain** — the question to ask the expert, or the experiment to try.
6. **The test that will prove it right** — a concrete scenario, not an intention.

An answer without points 4 and 6 is incomplete: that is exactly the failing the book fights.

## Checklist before writing domain code

- [ ] Does every term in the scenario exist in the code or in the glossary?
- [ ] Is the stated rule an **invariant** (guaranteed at commit) or a **deferred rule** (eventual consistency)? The answer changes the aggregate boundary.
- [ ] Is the behavior in the object, or in an anemic service that strips the object?
- [ ] Are VALUE OBJECTS immutable, without setters or an `update()` method?
- [ ] Do repositories return only **roots**?
- [ ] Do names state the **effect**, never the **means**?
- [ ] Have I added a layer, an abstraction or a pattern without being able to name the concrete change it makes possible?
- [ ] Does the model fit in one sentence understandable by a business expert?

## Explicit refusals

| Request | Response |
|---|---|
| “Apply DDD to this CRUD” | Say so: trivial domain, layers and aggregates will cost more than they return (p. 57) |
| “Make me a complete class diagram” | Refuse exhaustiveness: “at once too complete and too incomplete” (p. 32) |
| “Give me the list of patterns to apply” | There is no list: a pattern is applied only if it says something about the domain (p. 229) |
| “Generate the code from this UML model” | “Every attempt I have seen has been counterproductive” (p. 32) |
| “Prove that this model is the right one” | A model cannot be proved; state the scenario it makes possible and the one it makes impossible |
| “We'll do the tests afterwards” | Point out that coverage is what makes model refactoring practicable (p. 141-142) |

## The three most common traps

1. **The decorative model**: a polished glossary and diagram, code that knows nothing about them. Symptom: the glossary names do not appear in the identifiers.
2. **The imported pattern**: COMPOSITE or STRATEGY applied because the structure looks similar, with no conceptual kinship (p. 223, 229). Cost: a permanent indirection for zero benefit.
3. **The cargo-cult architecture**: a large-scale structure imposed upfront, which freezes decisions and that developers work around (p. 310, 347).
