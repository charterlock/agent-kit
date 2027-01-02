# Agent kit — from idea to first proven increment

This folder is the documentation **shipped with the kit**. It is installed into `docs/agent-kit/` of your project. It does not replace your project's `README.md`: at install time, the kit does not touch it. `/sync-docs` may update it, but only for a diff that invalidates it.

The kit does not decide for you. It provides four things:

- **skills**: one method per question, with its hard rules and its refusals;
- **agents**: a role, a response format and limits;
- **commands**: named steps that produce hypotheses to validate;
- **book digests**: the reference, with quotations and page numbers.

In total: **32 skills, 5 agents, 11 commands and 21 digests**.

## Getting started

1. Open your project in OpenCode.
2. If you do not know where to start: `/start <your situation>` to choose a path, or `/route <your question>` to route a specific question.
3. Otherwise, choose one of the four paths below.
4. Once per project, before the first `tdd-pair`: `/setup`. It detects the test command, the tests folder and candidate layers, and leaves `to be provided` whatever it does not find.

The source repository's maintenance scripts are **not** shipped, except `scripts/graph_check.py`: it ships beside the docs so a delivered bundle can check graph proposals without the kit repository.

## Four paths

### 1. An idea, a new product

`/discover` → PO validation → `/impact-map` if the goal → actors → impacts → deliverables chain is missing → `/backlog` → PO validation → `/refine-us` → PO validation → `tdd-pair` → `design-gate` → `code-reviewer` → `/verify-us` → `/sync-docs`.

### 2. A feature in an existing product

`/refine-us` → PO validation → `tdd-pair` → `design-gate` → `code-reviewer` → `/verify-us` → `/sync-docs`.

### 3. Existing code to take over

`/survey` → `domain-modeler` if a context boundary is at stake → path 2.

### 4. A bug, debt or adjustment without a business decision

`tdd-pair` (input B: a named behavior; input D: findings) → `design-gate` → `code-reviewer` → `/sync-docs`. The red test is the case that reproduces the bug. There is no US, so no `/verify-us`: `tdd-pair` writes the reason for its absence. If the fix changes a rule, an entitlement or an amount, it is no longer a bug: path 2, and the PO decides.

Each step produces a **proposal** or a **finding**, not a decision: the decision remains human. Each command ends with a "Next step": the command or agent to run next, and who validates before it. A US whose verdict is `NOT READY` does not enter `tdd-pair`. `/verify-us` returns a scenario → executable link conformity finding; the PO decides whether to merge.

The complete flow — from feature to documented diff — is also a **shipped graph**: [the reusable graphs](graphs.md) describe `feature-to-docs`, with the boundary gate `design-gate` between the TDD loop and the review, then the `verify-us` gate between the review and the documentation update, and the [registry](graphs/README.md) ships `tdd-microcycle@1` (three phase calls) and `tdd-cycle@1` (the whole cycle in one call) as versioned subgraphs. A parent graph calls one with `uses`; the call node has no gate of its own, and the input/output contract is checked. For a user story, start from the short [standard US graph](../../commands/graph.md) (behavior and test-only variants, pre-flight guards) instead of inventing a graph per story.

## The commands

| Command | What it produces |
|---|---|
| `/setup [scope]` | The `## Execution` block of `docs/us/00-index.md` and, if a layer or a boundary tool is detected, a candidate `docs/architecture/boundaries.md` declaration, each value with its source |
| `/start <idea\|feature\|code\|bug>` | An entry point: the situation, the recommended path, a single first step and what is missing |
| `/discover <outcome\|stories>` | A discovery file: measured outcome, stories, opportunity tree, target, candidate solutions, riskiest assumption and smallest test |
| `/impact-map <objective>` | A goal → actors → impacts → deliverables map, with assumptions and the learning budget |
| `/backlog <feature\|spec>` | Capabilities, epic placeholders, the US of the next cycle and the index execution block |
| `/refine-us <US>` | Candidate scenarios, assumptions, questions and a `READY` or `NOT READY` verdict |
| `/graph <goal>` | An orchestration graph to validate: nodes, executable gates, observable stops, suspensions, bounded loops |
| `/survey <scope>` | An inventory of existing code: candidate contexts, dependencies, hotspots, workstreams |
| `/verify-us <US> <diff>` | Scenario → executable link coverage (named test or `.feature` + step definition), what the test asserts, its red on the base, evidence per scenario and a `COMPLIANT` / `NON-COMPLIANT` / `UNPROVEN` verdict |
| `/sync-docs <diff> [review]` | Rewriting only the project docs that the diff invalidates |
| `/route <question>` | The skill, agent or command that owns the question |

## The agents

| Agent | Mode | Role |
|---|---|---|
| `domain-modeler` | primary | Models the domain and settles boundaries: aggregate, context, cost of the choice, test that proves it |
| `tdd-pair` | primary | Runs the red/green/refactor loop of the `tdd-microcycle` graph (one gate per phase), one test at a time, shows red before any production code, then runs `design-gate` on the diff before review |
| `tdd-worker` | subagent | Executes a single scenario or a single finding, and returns the evidence (test, red, green, files) to the calling agent |
| `loop-engineer` | primary | Turns a goal into a verifiable orchestration graph, composes versioned subgraphs (`uses`); returns a proposal, never a stop decided by the model |
| `code-reviewer` | subagent | Reviews without modifying, one catalogue at a time, and ranks findings by severity with file and line |

A **primary** agent is selected by its name; a **subagent** is invoked as `@name`. An agent that answers outside its role must say so and hand over.

## Choosing a skill

The rule is **one skill = one question**. Do not load all the skills: two or three are enough — one for the main decision, one for the method, one for the review.

The routing table fits on one page: [routing.md](routing.md). To settle a collision — who owns what, hot boundaries, loading order — open [the skills map](skills-map.md), section "Hot boundaries"; it is long, do not load it in full without a reason.

Some common entries:

| Question | Skill |
|---|---|
| Where do we start a feature, and when is it finished? | `outside-in-tdd` |
| Which test should we write now? | `tdd-by-example` |
| Is this story ready? | `user-stories` |
| How do we split this work that is too big? | `story-slicing` |
| Which product result should we pursue, and how should we measure it? | `framing-outcomes` |
| Which opportunity should we work on now? | `prioritizing-opportunities` |
| Where do we draw a boundary, which way do dependencies point, and how do we prove it in a diff? | `clean-architecture` |
| How do we change code that has no tests? | `legacy-code` |
| What does the system do when a dependency goes down? | `resilience` |

## Seeing a filled-in artifact

Six examples follow the same product thread — the monthly closing of an accounting firm:

- [an impact map](examples/01-impact-map.md), produced by `/impact-map`;
- [a ready US](examples/02-user-story.md), produced by `/backlog` then `/refine-us`;
- [an orchestration graph](examples/03-graph.md), produced by `/graph`;
- [a subgraph](examples/04-subgraph.md), called by a parent graph;
- [an executable scenario](examples/05-executable-scenario.md), linked to a named test then projected into Gherkin;
- [a boundary gate](examples/06-boundary-gate.md), which rejects a domain that imports the ORM and sends it back to the cycle.

These are **instances, not templates**: the template lives in the command that produces the artifact. Names, amounts and validations are fictitious, and no example adds a rule. If an example contradicts a skill, the skill prevails.

The contract that links a scenario to its test is in [Executable scenarios](scenarios-executables.md): named test by default, `.feature` + step definition as an option. A `.feature` alone is not evidence. The contract that links a boundary to its evidence is in [Code boundaries](boundaries.md): four proofs, one baseline, one `design-gate` gate. The contract for the JSON v1 `findings` block at the end of the `code-reviewer` report is in [Review findings](review-findings.md): the host records a valid block as evidence in its own layout, and `foreach` iterates over those findings with `${finding.<field>}` and `${finding.location}`; the review → fixes loop bounded by `max` and `max-depth` is described in [the reusable graphs](graphs.md), section 3.

## The books

The kit contains **21 digests**, including **9 deliberate slices**: excluded chapters and the reason for each are written in each book's index. A digest is used to find a rule, a pattern or a quotation; it does not replace reading the book.

| Family | Books |
|---|---|
| Product and discovery | [Escaping the Build Trap](escaping-the-build-trap/00-index.md), [Continuous Discovery Habits](continuous-discovery/00-index.md), [Jobs to be Done](jtbd/00-index.md), [Impact Mapping](impact-mapping/00-index.md), [User Stories Applied](user-stories/00-index.md), [User Story Mapping](user-story-mapping/00-index.md), [Writing Effective Use Cases](use-cases/00-index.md), [The Scrum Guide](scrum/00-index.md) |
| Craft and architecture | [TDD by Example](tdd/00-index.md), [Growing Object-Oriented Software](goos/00-index.md), [Refactoring](refactoring/00-index.md), [Working Effectively with Legacy Code](legacy-code/00-index.md), [Clean Code](clean-code/00-index.md), [Clean Architecture](clean-architecture/00-index.md), [Software Architecture in Practice](architecture-practice/00-index.md), [Domain-Driven Design](ddd/00-index.md), [Implementing Domain-Driven Design](iddd/00-index.md), [Patterns of Enterprise Application Architecture](poeaa/00-index.md) |
| Testing and specification | [Introduction to Software Testing](software-testing/00-index.md), [Specification by Example](specification-by-example/00-index.md) |
| Resilience | [Release It!](resilience/00-index.md) |

## What the kit does not do

- **It is not a runtime.** It provides a graph format; the shape checker lives in the source repository, not in the overlay. No node is executed, no model is called, no state is stored.
- **It is not a quality guarantee.** A skill applied without judgment produces code that conforms to the text and is wrong for the problem.
- **It is not a substitute for the books.** Digests are aids for decision-making and review.
- **It is not a team framework.** Scrum, slicing and discovery are treated as decisions, not as rituals to install.
- **It is not a permission manager.** Except for `code-reviewer`, which is read-only by role, shell, write and network policy is configured in the host.
- **It is not your project's README.** The kit installs itself under `docs/agent-kit/` and in the host folder; it does not modify your project's own documentation, unless `/sync-docs` is explicitly run on a diff that invalidates it.

## Installing and removing the kit

A delivery is a **project-root overlay**: copy its contents to the root of your project. It contains the host folder (`.opencode/`) and `docs/agent-kit/`.

To remove the kit, delete the files it added under `docs/agent-kit/` and, in the host folder, those that come from the kit. Do not delete a `.opencode/` folder that you share with other settings or other skills.

The kit's maintenance documentation — build, text provenance, book status, evals — remains in the source repository and is not shipped with the overlay.

## License

The texts delivered here — skills, agents, commands, this documentation and the examples — are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr): you may quote them, adapt them and share them, provided you name the source and keep the same license.

The digests are **excluded** from this license: they summarize and quote copyrighted books, whose rights remain with their authors and publishers. Do not redistribute a whole digest without checking the rights with the publisher.

The source repository scripts are under MIT; `scripts/graph_check.py` is shipped with the overlay, the maintenance scripts are not.
