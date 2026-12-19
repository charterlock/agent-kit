# Pattern 2 — Specifying collaboratively (ch. 6)

## Why collaborate

Specification by Example **does not work** if documents are written in isolation, even when all the other patterns are applied (p. 77). Collaboration builds a shared understanding and ensures that the different aspects of the system are covered.

- Specs written alone let details get lost in translation (p. 19).
- At LMAX, lack of collaboration was the first cause of failure: "people don't realize the value of a conversation" (Jodie Parker, p. 78).
- Testers who write acceptance tests alone produce FitNesse tables that developers can neither understand nor automate; conversely, developers who write alone produce specs too tightly coupled to software design (p. 78-79).
- Lisa Crispin: "I should have paired with developers to design the tests; I was writing too many specs, poorly automated" (p. 78).

**Consequence**: a lack of collaboration on defining specs and writing acceptance tests guarantees costly-to-maintain tests (p. 78).

## Collaboration models

From heaviest to lightest (p. 79-85):

- **Large all-team workshops** — *when starting out*. Intensive scope and domain exploration exercises that ensure shared understanding (p. 79).
- **Small workshops ("Three Amigos")** — a business representative, a developer, a tester (p. 79-81). This is both the most frequently cited model and the one closest to the gap in "modern BDD" that this book fills.
- **Pair-writing** — a pair writes the spec (p. 81).
- **Frequent review of tests by developers before the iteration**, **informal conversations**, **introduction meetings** (p. 81).
- **Detailed upfront preparation**, **early story review**, **only initial examples** (p. 81).

The choice depends on context (p. 82-85): a domain that requires frequent clarification → workshops; a mature product → lighter; analysts who write the tests → another model; available business stakeholders → yet another.

## Preparing collaboration

- **Involve stakeholders**, even remotely (p. 87-89).
- When analysts/domain experts are a bottleneck, do not let them block (p. 90).
- **Do not hinder discussion by over-preparing**: prepare only the initial examples, not a complete spec to be validated (p. 92). Over-preparation freezes the discussion instead of opening it up.

## Choosing a model

The chapter summary (p. 93): there is no single model; teams combine them according to their context, maturity and stakeholder availability. The non-negotiable point, whatever the model, is **the joint presence of business, development and testing** when the spec is defined.
