# Documenting an architecture

Chapter 22 (p. 329-354).

> Documentation is a love letter that you write to your future self. (p. 329)

Documenting is not a step that follows design: "design and documentation are, ideally, the same piece of work" (p. 329). The medium can be a wiki, not necessarily a printed document (p. 329).

## The four uses

| Use | Audience |
|---|---|
| **educate** | newcomers, analysts, the client discovering the solution (p. 330) |
| **communicate** | stakeholders, and above all the **future architect** — possibly you (p. 330) |
| **analyze and build** | implementers, evaluators (p. 330) |
| **investigate after an incident** | whoever looks for the immediate cause and the root cause (p. 330-331) |

Documentation is both **prescriptive** (what must be true) and **descriptive** (what is true) depending on the reader (p. 330).

## Three degrees of notation

| Notation | Property | Cost |
|---|---|---|
| informal | boxes and arrows, semantics in natural language | fast, not analyzable (p. 331) |
| semi-formal | UML, SysML: elements and rules, without complete semantics | syntactic analysis possible (p. 331) |
| formal | ADL, mathematical semantics | complete analysis, rare in practice (p. 331) |

> No UML class diagram will help you reason about schedulability, nor will a sequence diagram tell you very much about the system's likelihood of being delivered on time. (p. 331)

**Choose the notation according to the question**, not according to the tool (p. 331-332).

## The views principle

> Documenting an architecture is a matter of documenting the relevant views and then adding documentation that applies to more than one view. (p. 332)

A **view** represents a set of elements and relations of a given type; it is not the whole architecture (p. 332).

The choice of views depends on the **uses** and the **qualities** to be exposed (p. 332): a module view serves maintainability, a deployment view serves performance and reliability. Each view has a cost; it must be lower than its benefit (p. 332).

### Module view

- elements: modules (classes, packages, layers);
- relations: *is-part-of*, *depends-on*, *is-a*;
- uses: build plan, impact analysis, incremental planning, work assignment (p. 333).

Properties to document per module (p. 334): name, responsibilities, implementation information (files, tests, schedule, constraints), revision history.

**Limitation**: a module view says nothing about runtime behavior; it is not used to analyze performance or reliability (p. 334).

### Component-and-connector view

- elements: components (processes, services, clients, servers, stores) and connectors (calls, queues, publish-subscribe, pipes);
- relation: attachment;
- uses: show how the system works, reason about performance and availability (p. 335).

A connector **carries a protocol**: order of interactions, locus of control, error and timeout handling. That protocol must be documented (p. 335).

Useful properties: reliability, performance, resources, functionality, security, concurrency, runtime extensibility (p. 335-336).

### Allocation view

- elements: software elements and environment elements (processor, disk, folder, team);
- relation: *allocated-to*;
- uses: performance, availability, security, safety, distributed development, installation (p. 337).

An allocation view compares the properties **required** by the software and **provided** by the environment (p. 337). It can be static or dynamic (process migration, scaling) (p. 338).

### Quality views

When a quality is cross-cutting, structural views scatter it. A **quality view** extracts and groups the relevant elements (p. 338):

- security view;
- communication view;
- error and exception view;
- reliability view;
- performance view.

This is the philosophy of ISO/IEC/IEEE 42010:2011: views driven by stakeholder concerns (p. 339).

## Combining views

A **combined view** overlays two or three views whose elements are strongly associated (p. 339). Natural combinations (p. 339-340):

- C&C views with one another;
- deployment + a C&C process view;
- decomposition + work assignment, implementation, uses or layers.

Do not overload a combined view with too many mappings (p. 339).

## Documenting behavior

Two families (p. 341):

- **traces**: sequences for a given stimulus (use cases, sequence, communication, activity diagrams);
- **complete models**: state machines, for example (p. 344).

| Notation | Use | Limitation |
|---|---|---|
| use case | overview of actors and behaviors | the diagram does not convey the text (p. 341) |
| sequence diagram | ordered interactions, interface definition | makes concurrency poorly explicit (p. 341) |
| communication diagram | check functional coverage | useless for concurrency (p. 342) |
| activity diagram | branches and parallelism | less precise about instances (p. 342) |
| state machine | complete behavior of an element | one diagram per element (p. 344) |

## Beyond views

A complete documentation adds (p. 345-346):

| Element | Content |
|---|---|
| **view mapping** | tables "is implemented by", "implements", "is included in" (p. 345) |
| **documented patterns** | the pattern used, **why** it was chosen (p. 345) |
| **context diagrams** | the system and its environment, per view (p. 345) |
| **variability guide** | how to exercise variation points (p. 346) |
| **rationale** | why the design has this shape (p. 346) |
| **glossary** | terms and acronyms (p. 346) |
| **document control** | version, date, status, history, change procedure (p. 346) |

## Documenting the rationale

Four decisions to record (p. 346):

1. the concept retained among alternatives;
2. the structures instantiated from that concept;
3. the relations and interfaces defined;
4. the resources allocated.

> If you leave it until later, you will not remember why you did things. (p. 347)

The minimum fits in a table (p. 347):

| Decision and location | Rationale and assumptions (alternatives rejected) |
|---|---|
| introduce concurrency in the connector | receive several events simultaneously |
| add a message queue | performance cost accepted to satisfy QA-3 |

Questions to ask if documenting further: what evidence justified the decision? who did what? what shortcuts were taken? what trade-offs? what assumptions? (p. 347).

## Stakeholders and their views

| Stakeholder | Views of interest |
|---|---|
| project manager | decomposition, uses, layers; deployment, work assignment; context (p. 347-348) |
| developer | decomposition, uses, generalization; C&C of their components; deployment, implementation; interfaces (p. 348-349) |
| tester, integrator | decomposition, uses, data model; all C&C views; deployment; interfaces and behavior (p. 349) |
| end user | C&C flow; deployment; context (p. 349-350) |
| analyst | everything that makes it possible to evaluate qualities (p. 350) |
| operations | decomposition, uses; C&C; deployment and installation; variability guide (p. 350) |
| future architect | everything, particularly the rationale (p. 350) |

## Practical considerations

- **modeling tools**: versioning, consistency, traceability, generation; their price is compared with the cost of doing it oneself (p. 351);
- **online documentation**: short pages, links, wiki; distinct read and write permissions (p. 351);
- **publication strategy**: version the documentation, publish it before milestones, leave developers time to use it (p. 351).

## What this chapter requires of a HLD

1. **A HLD is a set of chosen views**, not a single document (p. 332).
2. **Each view answers a question** and exposes certain qualities (p. 332).
3. **The rationale is mandatory**: decision, alternative rejected, assumption (p. 346-347).
4. **The mapping between views** is what holds the whole together (p. 345).
5. **Documentation is published and versioned** like code (p. 351).
