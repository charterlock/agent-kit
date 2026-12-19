# Quality attributes and architectural requirements

Chapters 3 (p. 39-50) and 19 (p. 277-287).

## Functionality does not determine the architecture

> Given a set of required functionality, there is no end to the architectures you could create to satisfy that functionality. (p. 40)

If functionality were the only criterion, a monolithic block would suffice. The system is decomposed for **other reasons**: these are the quality attributes (p. 40).

The book prefers to speak of **responsibilities** rather than "features": "what timing constraints on these responsibilities?", "what changes are anticipated?", "which users can execute them?" are actionable questions (p. 41).

## Quality attribute

> A quality attribute (QA) is a measurable or testable property of a system that is used to indicate how well the system satisfies the needs of its stakeholders beyond the basic function of the system. (p. 39)

Two families (p. 42):

- **at runtime**: availability, performance, security, usability;
- **at development time**: modifiability, testability, deployability.

### Three problems with usual definitions

1. they are **not testable**: "the system will be modifiable" means nothing without saying modifiable *for which change* (p. 41);
2. the **classification** of topics is debatable: is a denial-of-service attack availability, performance, security or usability? (p. 41);
3. each community has its own **vocabulary**: event, attack, fault, user input sometimes designate the same phenomenon (p. 42).

The answer to the first two problems: the **quality scenario**. The answer to the third: a common form for all attributes (p. 42).

## The six-part quality scenario

| Part | Content |
|---|---|
| **stimulus** | the event that arrives at the system or the project (p. 42) |
| **source** | the entity that produced it; a trusted source is not treated like a hostile source (p. 42-43) |
| **response** | the expected activity in reaction (p. 43) |
| **response measure** | the measure that makes the scenario testable (p. 43) |
| **environment** | the state of the system: overload, normal operation, development, test (p. 43) |
| **artifact** | the target: the whole system, a subset, a data store (p. 43) |

The first four parts are the core; the last two are often forgotten and change the interpretation (p. 43).

**General scenario**: independent of the system, used for brainstorming. **Concrete scenario**: specific to the system, used as a criterion (p. 43-44).

## Tactics and patterns

> A tactic is a design decision that influences the achievement of a quality attribute response. (p. 45)

A **pattern** is a recurring solution to a design problem in a context; it often groups several decisions and **several tactics** (p. 45).

Why reason in tactics rather than patterns (p. 46-47):

1. no pattern covers the need exactly; tactics fill the gaps;
2. without a pattern, they make it possible to build a design fragment "from first principles";
3. they make design and analysis more systematic.

A tactic is **refined** according to context: "introduce an intermediary" becomes a layer, broker, proxy or tier depending on the case (p. 47).

### The debt trap

An architecture degrades through "death by a thousand cuts": feature additions and bug fixes erode qualities (p. 46). This is **architecture debt**, to be addressed through refactoring — at the code level as well as the architecture level (p. 46).

## Architecturally significant requirements (ASR)

> An architecturally significant requirement (ASR) is a requirement that will have a profound effect on the architecture. (p. 277)

Without ASRs, no successful architecture is possible (p. 277). ASRs often take the form of quality scenarios, but not always.

### Why requirements documents disappoint

| Problem | Consequence |
|---|---|
| most of the document deals with features | what shapes the architecture least (p. 278) |
| quality requirements are poorly captured | "the system must be modular" is not falsifiable (p. 278) |
| many drivers are not observable | business goals, team assumptions, acquisition constraints (p. 278-279) |

### Where to look for ASRs

The book gives categories to search in a requirements document (p. 279):

usage and roles, time and coordination, external elements and protocols, network, orchestration, security, data, resources (time, memory, concurrency, energy), project management and teams, hardware choices, flexibility and configuration, named technologies.

**The evolution of each of these elements is itself architectural** (p. 279).

### Interviewing stakeholders

Stakeholders often do not know their quality requirements (p. 280). The architect helps establish them, explaining the cost of a requirement ("24/7, here is what that costs") and proposing better than requested when possible (p. 280).

Useful technique: **play dumb** to obtain an order of magnitude. "24 hours, would that work? — No! — An hour? — No! — Ten seconds? — Okay, let's say that." (p. 281-282).

### The Quality Attribute Workshop (QAW)

Facilitated workshop, before the architecture is finished (p. 280-281):

1. presentation of the business and the mission;
2. presentation of the architecture plan, if one exists;
3. identification of architectural drivers;
4. brainstorming of scenarios by stakeholders;
5. consolidation of similar scenarios;
6. prioritization by vote (30% of the number of scenarios per participant);
7. refinement of the retained scenarios into the six-part format.

Outputs: list of drivers, prioritized scenarios, justification for later decisions, prototype guidance, development order (p. 281).

## The utility tree

When stakeholders are not available, the architect builds a **utility tree**: a top-down representation of what they believe are the critical ASRs (p. 284).

```
Utility
├─ Performance
│   ├─ response time    → scenario (H, H)
│   └─ throughput       → scenario (M, M)
├─ Modifiability
│   └─ routine change   → scenario (H, L)
└─ Security
    └─ confidentiality  → scenario (H, M)
```

Each scenario is rated on two axes (p. 284-285):

- **business value**: H = essential, M = important but not vital, L = nice to have;
- **technical risk**: H = "this keeps me awake at night", M = concerning, L = under control.

The tree is used to **choose what to design and what to evaluate first** (p. 285). It is also the input to ATAM (p. 317).

## What this chapter requires of a HLD

1. **Every quality is a six-part scenario**, with a measure (p. 43).
2. **Functional requirements are not enough** to justify the architecture (p. 40).
3. **ASRs are identified, not assumed**: document, interviews, business goals (p. 278-282).
4. **The utility tree makes priorities explicit** and is revised (p. 284-285).
