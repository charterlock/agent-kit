# Routing — which skill, agent or command?

Entry table, to read first. It fits on one page so it does not cost a whole context: `skills-map.md` (the full map) is read only to settle a collision, and only its "Hot boundaries" section.

**One skill = one question.** Two or three skills are enough; load only one as long as the question does not require a second.

## Skills

| Question | Skill |
|---|---|
| Who decides the next turn, and what proves that it is finished? | `agent-harness` |
| Are we shipping value, or just features? | `build-trap` |
| Which result should we pursue, and how should we measure it? | `framing-outcomes` |
| What job is the customer trying to get done? | `defining-core-functional-jobs` |
| How do we break it down into measurable outcomes? | `mapping-jobs` |
| How do we structure the opportunity space? | `mapping-opportunities` |
| Which opportunity should we work on now? | `prioritizing-opportunities` |
| How do we produce three candidate solutions? | `generating-solutions` |
| How do we keep a weekly customer touchpoint? | `conducting-weekly-customer-interviews` |
| Which assumption is riskiest, and what is the smallest test? | `testing-assumptions` |
| Which impact should change, for which actor, through which deliverable? | `impact-mapping` |
| Is this story ready, and how should it be sliced? | `user-stories` |
| This work is too big — where should we cut it? | `story-slicing` |
| How do we specify with executable examples? | `specification-by-example` |
| How do we write a scenario, and at what goal level? | `use-cases` |
| Who owns this Scrum decision? | `scrum` |
| Where do we start a feature, and when is it finished? | `outside-in-tdd` |
| Which test should we write now? | `tdd-by-example` |
| Is this code readable at the unit level? | `clean-code` |
| How do we change structure without changing behavior? | `refactoring` |
| How do we change code without tests? | `legacy-code` |
| Do my tests detect a defect? | `mutation-testing` |
| Where do we draw a boundary, and which way do dependencies point? | `clean-architecture` |
| How do we document and evaluate an architecture (HLD)? | `architecture-practice` |
| What does the system do when a dependency goes down? | `resilience` |
| Do we need an object model, and how do we persist without coupling? | `enterprise-persistence` |
| Where do we start in DDD? | `ddd` (router) |
| Is an object an ENTITY or a VALUE OBJECT, and what invariants does it carry? | `ddd-tactical` |
| How do we hold an aggregate together in real code? | `ddd-implementing` |
| The model is correct but says nothing? | `ddd-deep-modeling` |
| Should we split a model, and what relation holds between contexts? | `ddd-strategic` |
| How do we wire two contexts together? | `ddd-integrating` |

## Agents

| Agent | When to use it |
|---|---|
| `domain-modeler` | we need to settle a model or a context boundary |
| `tdd-pair` | we are implementing a US test-first with a human |
| `tdd-worker` | a graph delegates a single scenario or finding, without a human |
| `code-reviewer` | we are reviewing a diff without modifying it |
| `loop-engineer` | we are turning a goal into an orchestration graph |

## Commands

| Command | When to run it |
|---|---|
| `/start` | we do not know where to begin |
| `/setup` | the project has never been prepared for `tdd-pair`: test command, layers |
| `/discover` | we start from an outcome and customer stories |
| `/impact-map` | the goal → actors → deliverables chain is missing |
| `/backlog` | we are turning a feature or a spec into US |
| `/refine-us` | a US must pass the readiness gate |
| `/verify-us` | a delivered diff must be compared with the US scenarios |
| `/sync-docs` | a code pass may have invalidated some docs |
| `/survey` | existing code must be inventoried before touching it |
| `/graph` | for a human in the UI; the tooled agent call goes through `loop-engineer` |
| `/route` | we do not know which skill, agent or command applies |

Complete flow: `/impact-map` → PO validation → `/backlog` → PO validation → `/refine-us` → PO validation → `tdd-pair` → `design-gate` → `code-reviewer` → `/verify-us` → `/sync-docs` → PO validation. Upstream: `/discover`.

Bug, debt or adjustment without a business decision, without a US: `tdd-pair` (input B or D) → `design-gate` → `code-reviewer` → `/sync-docs`. A fix that changes a rule goes through the US.
