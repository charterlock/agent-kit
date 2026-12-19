---
name: architecture-practice
description: System architecture (HLD) — drivers, quality scenarios, views, rationale, ATAM. When writing a high-level design, choosing views or reviewing an architecture.
---

# Architecture in practice — Bass, Clements, Kazman

Full reference: `docs/agent-kit/architecture-practice/` (`02-quality-attributes-and-requirements.md` for drivers, `03-designing-and-evaluating.md` for ADD and ATAM, `04-documenting.md` for views and rationale). Pages of the printed edition (4<sup>th</sup> ed., 2021).

**Scope**: this skill owns the **production and defense of an architecture document** — which structures, which views, which decisions, how to evaluate them. It does not own dependency direction in code (`clean-architecture`), the business model (`ddd-*`), resilience mechanisms (`resilience`), or the breakdown of requirements (`user-stories`, `use-cases`).

**Reading premise**: an architecture is “the set of structures needed to reason about the system” (p. 2). A document that allows reasoning about no quality is not an architecture document, it is an illustration.

## 1. Hard rules

1. **An architecture is a set of structures**, not a single diagram (p. 2).
2. **Functionality does not justify architecture**: it is qualities that shape it (p. 40).
3. **Every quality is expressed as a six-part scenario**, with a measure (p. 43).
4. **Architectural drivers (ASRs) are sought**, not assumed: documents, interviews, business goals (p. 277-282).
5. **Each view answers a question** and exposes certain qualities; a view without a question is decorative (p. 332).
6. **Each view has a cost**: document only what returns more than it costs (p. 332).
7. **Every decision records the rejected alternative and the assumption** (p. 346-347).
8. **Design in iterations**, with an explicit goal per iteration (p. 291-292).
9. **Evaluate against scenarios**, not against tastes (p. 309).
10. **Name risks**, not a “good architecture” verdict (p. 314).
11. **The correspondence between views holds the whole together** (p. 345).
12. **Documentation is versioned and published** like code (p. 351).

## 2. Decision tree — producing an HLD

```
Someone asks me for an HLD. Where do I start?
├─ are the drivers known?
│   ├─ no → seek the ASRs (documents, interviews, business goals)
│   │        then write them as quality scenarios (six parts)
│   └─ yes → prioritize them in a utility tree (business value, technical risk)
├─ which structures must be shown?
│   ├─ code breakdown, work allocation ......... module view
│   ├─ execution, flow, availability, performance ... C&C view
│   └─ machines, environments, teams ............ allocation view
├─ is a quality cross-cutting?
│   └─ yes → dedicated quality view (security, errors, performance)
├─ is the documentation complete?
│   └─ add view correspondence, context, rationale, glossary
└─ can the choices be defended?
    └─ lightweight evaluation (internal) or ATAM (external)
```

## 3. Quality scenarios

| Part | Question |
|---|---|
| source | who produces the stimulus? |
| stimulus | what event arrives? |
| artifact | which part of the system is targeted? |
| environment | in which state (overload, nominal, test)? |
| response | what must the system do? |
| response measure | which measure proves it is done? |

A scenario without a **measure** is not a scenario, it is a wish (p. 43). A **general** scenario is for brainstorming; a **concrete** scenario serves as a criterion (p. 43-44).

## 4. The views to produce

| View | Elements | What it proves |
|---|---|---|
| modules | modules, layers | maintainability, impact of a change (p. 333) |
| C&C | components, connectors | performance, availability, flow (p. 335) |
| allocation | software → environment | deployment, security, operating cost (p. 337) |
| quality | cross-cutting excerpt | security, errors, performance (p. 338) |

A module view **says nothing** about runtime behavior (p. 334). A C&C view **carries the protocols**: ordering, control, errors, timeouts (p. 335).

## 5. Warning signs

| Signal observed | Diagnosis | Action |
|---|---|---|
| a single deployment diagram as “architecture” | missing structures | add modules and C&C (p. 7) |
| qualities cited without a measure | absent scenarios | rewrite as six parts (p. 43) |
| an HLD that lists technologies without a question | unjustified decisions | add rationale and the rejected alternative (p. 346) |
| views that never intersect | no correspondence | correspondence table (p. 345) |
| a class diagram to talk about performance | wrong notation | choose the notation according to the question (p. 331) |
| a review that scores the architecture out of 10 | unfounded evaluation | evaluate through scenarios, name risks (p. 309, 314) |
| a pattern applied without target qualities | decorative pattern | start again from the drivers (p. 45) |
| documentation never published | it will be outdated | version and publish before milestones (p. 351) |

## 6. Review checklist

- [ ] Architectural drivers are named and prioritized (utility tree).
- [ ] Each driver is a quality scenario with a measure.
- [ ] At least one structure from each relevant category is documented.
- [ ] Each view states the question it answers.
- [ ] Interfaces and protocols are documented, not just boxes.
- [ ] Correspondence between views exists.
- [ ] Each major decision has its rationale and its rejected alternative.
- [ ] Risks and trade-offs are named.
- [ ] Documentation is versioned and dated.
- [ ] An evaluation took place (ATAM or lightweight evaluation).

## 7. Explicit refusals

| Request | Response |
|---|---|
| “Make me an HLD, we'll see requirements later” | Refuse the order: drivers precede structures (p. 277, 292). |
| “A class diagram is enough” | Refuse: it says nothing about execution or performance (p. 331, 334). |
| “Document everything, in depth” | Refuse: each view has a cost, document what serves (p. 332). |
| “Score the architecture out of 10” | Refuse the metric: name risks, sensitivities and trade-offs (p. 314-315). |
| “Apply pattern X, it's the best” | Refuse: a pattern answers drivers, not fashion (p. 45). |
| “We'll do the evaluation when it's finished” | Point out that evaluation reduces risk before construction (p. 309, 313). |
| “Copy the architecture of this known system” | Check the drivers: a different context justifies another structure (p. 290). |
| “Rationale is a waste of time” | Refuse: without it, the future architect will not know why (p. 346-347). |

## 8. Response format

1. **The drivers** — ASRs and quality scenarios, with their priority.
2. **The context** — what is inside the system, what is outside.
3. **The proposed structures** — by category, with the question each answers.
4. **The views to produce** — and those set aside, with the reason.
5. **The decisions and their alternatives** — rationale, assumptions, trade-offs.
6. **The risks** — what remains uncertain, and what would reveal it.
7. **The evaluation** — which scenario, which result, which risk confirmed or lifted.

An HLD without drivers is an opinion. An HLD without rationale is a drawing.
