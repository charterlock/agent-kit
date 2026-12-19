# Limits of the guide and place in the kit

## 1. An immutable, deliberately incomplete framework

The guide ends with a sentence that forbids partial compromises:

> "The Scrum framework, as outlined herein, is immutable. While implementing only parts of Scrum is possible, the result is not Scrum. Scrum exists only in its entirety and functions well as a container for other techniques, methodologies, and practices." (p. 13)

But it begins by acknowledging that it does not say everything:

> "As Scrum is being used, patterns, processes, and insights that fit the Scrum framework as described in this document, may be found, applied and devised. Their description is beyond the purpose of the Scrum Guide because they are context sensitive and differ widely between Scrum uses." (p. 1)

The two limits go together:

- **Immutable**: one cannot remove an event, an accountability, or an artifact and call the result "Scrum" (p. 13).
- **Incomplete**: the guide does not provide the tactics. They are elsewhere, because they depend on context (p. 1, 3).

**Consequence for an agent**: "Scrum" is not a label to put on a partial organization. If a piece is missing, say so — and name what is missing — rather than completing the guide by invention.

## 2. What the guide does not define

| Question | What the guide says — or does not say | Where to look for it in the kit |
|---|---|---|
| **Estimation, points, velocity** | Nothing. It mentions burn-downs, burn-ups, and cumulative flow as useful forecasting practices, but subordinate to empiricism (p. 8). | `user-stories` (Cohn, ch. 8) for story estimation; no skill covers velocity as a Scrum rule. |
| **Backlog item format** | Nothing. The PO creates and communicates the items (p. 6), the Developers estimate them (p. 10-11), but the form is not defined. | `user-stories` for the story; `use-cases` for the scenario. |
| **Readiness beyond one Sprint** | An item is ready if it can be finished within one Sprint (p. 10-11). Nothing more. | `user-stories` (INVEST, readiness) — to be presented as an addition of the kit. |
| **Acceptance criteria** | Nothing. | `outside-in-tdd` for the acceptance test; `user-stories` for the story scenarios. |
| **Engineering practices** | Nothing. Scrum surrounds existing practices or makes them unnecessary (p. 3). | `tdd-by-example`, `outside-in-tdd`, `refactoring`, `clean-code`, `clean-architecture`, `resilience`. |
| **Product discovery** | Nothing. The guide does not say what to build or how to choose a problem. | `framing-outcomes`, `mapping-opportunities`, and the digests `docs/agent-kit/continuous-discovery/` and `docs/agent-kit/jtbd/`. |
| **Measuring value** | The word *value* is not defined; the PO is accountable for maximizing it (p. 5-6). | `framing-outcomes` to formulate a measurable outcome. Do not invent a "Scrum" score. |
| **Scaling** | One sentence: a team that is too large should reorganize into several cohesive teams sharing the same Product Goal, backlog, and PO (p. 5). No framework. | No skill: the kit covers neither SAFe, nor LeSS, nor Nexus. |
| **Stakeholder management** | Collaboration is named (p. 5, 9), never instrumented. | `conducting-weekly-customer-interviews` for customer contact; otherwise, outside the kit. |
| **Conflict resolution** | "Trying to convince the Product Owner" (p. 6). Nothing else. | Outside the kit. Do not invent a procedure. |
| **Contracts, budgets, HR, product lifecycle** | Nothing. | Outside the kit: these are organizational decisions, not Scrum rules. |
| **Architecture** | Nothing. | `architecture-practice`, `clean-architecture`. |
| **Behavior under failure** | Nothing. | `resilience`. |

**Reading rule**: whenever a question leaves this table, the agent must say "the guide does not say so" before proposing a practice. A practice may be good; it is not Scrum.

## 3. Place in the kit

| Question asked | Authority |
|---|---|
| Who owns this decision, and which artifact or event makes it inspectable? | `scrum` |
| Is this story ready, and how to slice it? | `user-stories` |
| Which product outcome to pursue, and how to measure it? | `framing-outcomes` |
| What job is the customer trying to get done? | `defining-core-functional-jobs` then `mapping-jobs` |
| How to structure and prioritize opportunities? | `mapping-opportunities`, `prioritizing-opportunities`, `generating-solutions` |
| How to write this behavior as a complete scenario? | `use-cases` |
| Which acceptance test proves it is done? | `outside-in-tdd` |
| Which unit test to write now? | `tdd-by-example` |
| Is the code readable and sound? | `clean-code`, `refactoring` |
| Where to draw a boundary, and which way do dependencies go? | `clean-architecture` |
| Which architecture structures to document and assess? | `architecture-practice` |
| What does the system do when a dependency goes down? | `resilience` |

**The guide provides the container, not the content.** It says who decides, when one inspects, and what makes work visible. It says neither which work to do (discovery), nor how to write it (story, use case), nor how to prove it (test), nor how to structure it (architecture).

## 4. What the agent must refuse

| Request | Response |
|---|---|
| "Give me the complete Scrum recipe, step by step." | Refuse: the guide is deliberately incomplete and leaves tactics to context (p. 1, 3). |
| "We apply the events but not the accountabilities." | Refuse: the framework is immutable; part of it does not make Scrum (p. 13). |
| "Cite a summary of the guide rather than the guide." | Refuse: the guide is short, free, and paginated; a summary does not allow checking a rule (p. 1-13). |
| "Use SAFe / LeSS and call it Scrum." | Refuse: the guide describes no scaling framework; it only says to reorganize into teams sharing objective, backlog, and PO (p. 5). |
| "Add a rule that is not in the guide, but works." | Present it as a practice, never as a Scrum rule (p. 1, 13). |
| "The Daily is a status report." | Refuse: 15 minutes for the Developers, structure chosen by them, plan for the next day (p. 9). |
| "The Review is a release gate." | Refuse: the Review is not a gate; an Increment may be delivered before the end of the Sprint (p. 12). |
| "The DoD is when the code is written." | Refuse: the DoD is a formal description of the state of the Increment meeting the quality measures (p. 12). |

## 5. How to cite this guide

- **Edition**: November 2020, 13 printed pages. The text uses *accountabilities* (p. 5), *Developers* (p. 5), and *Product Goal* (p. 11). Citing another edition with these pages would be unverifiable: the digest does not do it.
- **Pagination**: printed page = PDF page − 1. A citation `p. 5` refers to printed page 5, PDF 6.
- **License**: CC BY-SA 4.0 (notice on p. 1 and 13). The kit does not reproduce its full text; it quotes short, attributed, paginated sentences.
- **Authority**: the guide is the definition of the framework. An article, a blog, or a commercial framework does not complete it; it proposes a practice, which is not the same thing (p. 1, 13).

## 6. Named gaps

The following questions remain open after reading the guide. They are not oversights of the digest: the text does not address them.

| Question | Status |
|---|---|
| How to estimate an item? | Not addressed. Cohn (ch. 8) covers story estimation; it is not a Scrum rule. |
| How long should each event last for a two-week Sprint? | Not addressed: the guide only says "usually shorter" (p. 9, 10). |
| Who facilitates the Daily, Planning, Review? | Not addressed. The SM ensures that events take place and are productive (p. 6), with no defined facilitation role. |
| What to do with an item that does not meet the DoD? | Addressed: it returns to the Product Backlog (p. 12). |
| Can the DoD be changed during the Sprint? | Not explicitly addressed. The guide requires the Developers to conform to it (p. 12); lowering it to pass contradicts transparency (p. 3-4). That is an interpretation, not a quotation. |
| How to scale beyond one team? | One sentence (p. 5), no framework. |
| How to measure the value of an Increment? | Not addressed: *value* is not defined. |
| Can there be several Product Owners on one product? | Not addressed. The guide says "one Product Owner" per team (p. 5) and "one person, not a committee" (p. 6). The case of several teams sharing a product is handled by sharing the **same** PO (p. 5). |

A named gap is worth more than an invented rule: it is the same discipline as the rest of the kit.
