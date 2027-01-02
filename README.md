<p align="center">
  <a href="https://github.com/charterlock">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/charterlock-blueprint-horizontal-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/brand/charterlock-blueprint-horizontal.svg">
      <img src="assets/brand/charterlock-blueprint-horizontal.svg" alt="Charterlock — Engineering standards, enforced." width="440">
    </picture>
  </a>
</p>

<p align="center">
  <strong>Engineering standards, enforced.</strong><br>
  <sub>A <a href="https://github.com/charterlock">Charterlock</a> open-source project — engineering governance for AI coding agents.</sub>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-2F6BFF"></a>
  <a href="https://github.com/charterlock/agent-kit/releases"><img alt="Latest release" src="https://img.shields.io/github/v/release/charterlock/agent-kit?color=2F6BFF&label=release"></a>
  <a href="https://github.com/charterlock/agent-kit/actions/workflows/kit.yml"><img alt="verify-kit" src="https://img.shields.io/github/actions/workflow/status/charterlock/agent-kit/kit.yml?branch=main&label=verify-kit"></a>
  <img alt="32 skills, 5 agents, 11 commands" src="https://img.shields.io/badge/method-32%20skills%20%C2%B7%205%20agents%20%C2%B7%2011%20commands-0B1B34">
</p>

# Agent kit — the method

A portable **method for AI coding agents**: skills, agents, commands, reference digests and
verifiable workflow-graph contracts. Copy it into a project so the agent follows your
engineering process — TDD/ATDD, specification by example, clean architecture, review — instead
of improvising.

**The kit is the method, not the runtime.** It ships the contracts and `graph_check.py`;
it executes no node, calls no model and stores no run. The deterministic runtime that
executes a validated graph, enforces gates and produces evidence is the **Charterlock runner**.

## The workflow it serves

<p align="center">
  <img src="assets/charterlock-workflow.svg" alt="Charterlock workflow — from validated ticket to trusted PR" width="100%">
</p>

> With the Charterlock runner: a validated ticket (`S1..Sn` examples, frozen) flows through
> acceptance tests (red, human-approved, locked), implementation, the deterministic
> `verify-us` gate, independent review and a human gate, to an opened pull request. Humans
> merge. See the [Charterlock organization profile](https://github.com/charterlock) and the
> [`agent-kit-hello-world`](https://github.com/charterlock/agent-kit-hello-world) fixture.

`/refine-us` owns the canonical **simple Ready ticket**: the business sentence (role,
capability, benefit), the concrete `S1..Sn` scenarios, `Compatibilité`, `Out of scope` and
the PO validation — no execution frame (`Cadre d'exécution`), no implementation detail.
`/graph` reads the ticket and the repository (manifest, test runner config, existing tests)
to resolve the exact commands, and files them in the graph nodes. The Control Plane
(`charterlock/control-plane`) orchestrates the whole workflow — story → `/refine-us` → PO
validation → ticket → `/graph` → deterministic validation → run → review gate → PR/merge →
sealed acceptance contract; see
[`control-plane/docs/workflow.md`](https://github.com/charterlock/control-plane/blob/main/docs/workflow.md).

## Quick start

```bash
git clone https://github.com/charterlock/agent-kit.git
cd agent-kit
python3 scripts/build.py --target opencode-v2
cp -R dist/opencode-v2/. /path/to/your-project/
```

Then, in your project with OpenCode: `/setup` once, `/refine-us` to turn a story into
validated Given-When-Then scenarios, `/graph` to produce an orchestration graph to validate,
`/verify-us` to prove each `S<n>` has a located green test that was red on the base.
Build details and maintenance live in [CONTRIBUTING.md](CONTRIBUTING.md).

## What is inside

| Part | Count | What it is |
|---|---|---|
| Skills | 32 | One skill = one question; rules, decision tree, warning signs, review checklist |
| Agents | 5 | `domain-modeler`, `tdd-pair`, `tdd-worker`, `loop-engineer`, `code-reviewer` |
| Commands | 11 | Human entry points: `/setup`, `/start`, `/refine-us`, `/graph`, `/verify-us`, `/sync-docs`… |
| Reference digests | 21 books | Paginated reading digests under `docs/agent-kit/` (see [Book status](#book-status)) |
| Graph contracts | 2 + format | `tdd-microcycle@1`, `tdd-cycle@1` and the format checked by `scripts/graph_check.py` |
| Targets | 2 | OpenCode v1 and v2 deliveries built by `scripts/build.py` |

## The distinctive feature: the graph, and its verification

An isolated skill answers a question. It does not say **who decides the next turn**, nor
**what proves that a step is finished**. That is the gap the kit fills:

- `agent-harness` defines the **format of an orchestration graph**: nodes, conditional edges,
  executable gates, event-based stops, suspensions on open questions, bounded loops;
- `loop-engineer` holds the role that turns a goal into a graph, and refuses a stop decided by
  the model;
- `/graph` produces a graph proposal to validate;
- `scripts/graph_check.py` **refuses** a graph in which a loop has no executable gate, a stop is
  a matter of judgment, or an open question has no decision-maker.

<p align="center">
  <img src="assets/charterlock-graph-contract.svg" alt="A graph is a contract, not a drawing — anatomy of a node contract" width="94%">
</p>

A harness without craft only accelerates the production of debt: a gate that cannot fail
proves nothing. That is why the role relies on craft skills (TDD, executable specification,
DDD, Clean Architecture), and not only on the graph format.

## One flow, one graph

Complete flow: `/impact-map` → PO validation → `/backlog` → PO validation → `/refine-us` (iterative, PO validation, canonical simple ticket) → `/graph` (commands resolved from the repository) → implementation / `tdd-pair` → `design-gate` → `code-reviewer` → `/verify-us` → `/sync-docs` → PO validation. When orchestrated by the Control Plane, the graph is validated deterministically (`graph_check.py`, `runner validate`), the run starts with `run-start --preflight`, the code review gate is `human:dev` (delegable with a traceable note), merge stays human and the sealed acceptance contract carries the execution frame.

The same flow is a graph: nodes, gates and suspensions are explicit, and
`scripts/graph_check.py` refuses a graph whose stop would be left to the model's judgment
and ships in every built target. For a user story, `/graph` starts from the standard US graph template in
[`commands/graph.md`](commands/graph.md): behavior variant (one TDD cycle per scenario,
`verify-us`, `review`, `fix-findings`) or test-only variant (agent nodes, no TDD cycle),
with its pre-flight guards. The ticket shape, SBE rules, PO validation and slicing live in
[`commands/refine-us.md`](commands/refine-us.md) (single canonical ticket format).
The `feature-to-docs` graph is delivered in [`docs/agent-kit/graphs.md`](docs/agent-kit/graphs.md),
with the `design-gate` boundary gate between the TDD loop and the review, then the
`verify-us` compliance gate before the documentation update; the TDD loop is a **versioned
subgraph** ([`docs/agent-kit/graphs/tdd-microcycle.graph`](docs/agent-kit/graphs/tdd-microcycle.graph)),
called by `uses: tdd-microcycle@1`. For the steps themselves, see
[`docs/agent-kit/routing.md`](docs/agent-kit/routing.md) and
[`docs/agent-kit/skills-map.md`](docs/agent-kit/skills-map.md).

## Targets and build

| Target | Skills | Agents | Commands | Read-only |
|---|---|---|---|---|
| `opencode-v1` | `.opencode/skill/<name>/SKILL.md` | `.opencode/agent/<name>.md` | `.opencode/command/<name>.md` | `permission: {edit, bash, webfetch: deny}` |
| `opencode-v2` | `.opencode/skills/<name>/SKILL.md` | `.opencode/agents/<name>.md` | `.opencode/commands/<name>.md` | `permissions: [{action, resource, effect}]` |

`python3 scripts/build.py --target opencode-v2` projects the source into `dist/`; `--check`
detects drift; details in [CONTRIBUTING.md](CONTRIBUTING.md).

## Using the kit

| Need | Entry point |
|---|---|
| Prepare a project before the first `tdd-pair` | `/setup` — detects test command, test folder and candidate layers; writes the `## Execution` block and a candidate boundary declaration |
| Not know which track to take | `/start <situation>` — chooses discovery, feature, existing code or bug/adjustment and returns a one-page plan |
| Not know where to enter | `/route <question>` — routes toward the skill, agent or command that answers |
| Find a rule again | `docs/agent-kit/<book>/00-index.md`, then the topical file |
| Link a scenario to an executable test | [`docs/agent-kit/scenarios-executables.md`](docs/agent-kit/scenarios-executables.md) |
| Prove a boundary in a diff | [`docs/agent-kit/boundaries.md`](docs/agent-kit/boundaries.md) |

## The commands

| Command | Purpose |
|---|---|
| `/setup [scope]` | Prepares the project once: test command, test folder, candidate layers, `docs/us/00-index.md` Execution block, candidate boundary declaration. |
| `/start <idea\|feature\|code\|bug>` | Chooses one of the four tracks from three questions and returns a one-page plan with a single first step. |
| `/discover <outcome\|stories>` | Discovery cycle written to `docs/discovery/`: outcome, interviews, opportunity tree, solutions, riskiest assumption and smallest test. |
| `/backlog <feature\|spec>` | Turns a feature or spec into a candidate backlog: capabilities, epics, next-cycle stories in `docs/us/`, `NOT READY` until PO validates. |
| `/graph <cap>` | Turns a goal into an orchestration graph to validate: nodes, executable gates, observable stops, suspensions, bounded loops (`scripts/graph_check.py`). |
| `/impact-map <goal>` | Goal or features -> impact map: measures, actors, helping/blocking impacts, deliverables as options, learning budget, stop criterion. |
| `/refine-us <US>` | Prepares the readiness gate: acceptance criteria, assumptions, questions, slicing, verdict `READY` / `NOT READY`. |
| `/survey <scope>` | Analyses existing code into `docs/architecture/survey.md`: candidate contexts, boundary violations, hot spots, three workstreams. |
| `/verify-us <US> <diff>` | Checks every `S<n>` has a located executable test that asserts the scenario and was red on the base; verdict `COMPLIANT` / `NON-COMPLIANT` / `UNPROVEN`. |
| `/sync-docs <diff> [review]` | Rewrites only the project docs invalidated by the diff (README, ADR, HLD, runbook, status). |
| `/route <question>` | Routes a question to the owning skill, agent or command; returns a routing finding, never a decision. |

Commands propose; they do not decide. A `NOT READY` story does not enter `tdd-pair`.

Five role agents, cross-cutting across books. A **primary** agent is selected by its name (`Tab`); a **subagent** is invoked as `@nom` or by the main agent.

## The agents

| Agent | Mode | Role | Skills loaded |
|---|---|---|---|
| `domain-modeler` | primary | Models and settles boundaries; returns a decision with its cost and the test that proves it | `ddd`, `ddd-*`, `clean-architecture`, `enterprise-persistence`, `tdd-by-example` |
| `tdd-pair` | primary | Drives a red/green/refactor loop, one test at a time, red shown before any production code; requires the story scenarios, design intent and boundary baseline before the first test; runs `design-gate` on the diff before review; continues after a green and stops only at a named stop point; on code without tests, switches to legacy mode (characterization first) | `tdd-by-example`, `outside-in-tdd`, `specification-by-example`, `story-slicing`, `user-stories`, `clean-code`, `refactoring`, `clean-architecture`, `ddd-tactical`, `legacy-code` |
| `tdd-worker` | subagent | Runs a single scenario or a single review finding, red shown before code, and returns the evidence (test, red output, green output, files) to the caller; `blocked` + question if the input is missing, with no dialogue with the human | `tdd-by-example`, `specification-by-example`, `outside-in-tdd`, `clean-code`, `refactoring`, `clean-architecture`, `legacy-code` |
| `loop-engineer` | primary | Turns a goal into an orchestration graph: executable gates, event-based stops, suspensions on open questions, bounded loops, versioned subgraphs (`uses`, `with`, `out`); returns a proposal to validate, never a stop decided by the model | `agent-harness`, `outside-in-tdd`, `specification-by-example`, `ddd`, `resilience`, `mutation-testing`, `clean-architecture`, `refactoring` |
| `code-reviewer` | subagent | Reviews without modifying, one catalog at a time, findings ranked by severity with file and line, and names the docs the diff invalidates | `clean-code`, `refactoring`, `legacy-code`, `clean-architecture`, `architecture-practice`, `ddd-*`, `enterprise-persistence`, `resilience` |

Each agent carries its hard rules, its explicit refusals and its response format. It delegates to the competent skill the decision that does not belong to it — this is the arbitration rule of `docs/agent-kit/skills-map.md` applied at the role level.

**Execution policy**: the kit defines no shell, edit or network permission — except for `code-reviewer`, whose `access: read-only` **is** the role. Copying the delivery into a project therefore widens no rights: the policy (shell, write, network) is set at the host, in its own configuration file.

## Book status

| Book | Author | Docs | Skill | Agent | Status |
|---|---|---|---|---|---|
| *Domain-Driven Design* | Eric Evans | `docs/agent-kit/ddd/` (8 files) | `ddd`, `ddd-tactical`, `ddd-deep-modeling`, `ddd-strategic` | `domain-modeler` | **Delivered** |
| *Implementing Domain-Driven Design* | Vaughn Vernon | `docs/agent-kit/iddd/` (10 files) | `ddd-implementing`, `ddd-integrating` | `domain-modeler` | **Delivered** |
| *Test-Driven Development: By Example* | Kent Beck | `docs/agent-kit/tdd/` (7 files) | `tdd-by-example` | `tdd-pair`, `tdd-worker` | **Delivered** |
| *User Stories Applied* | Mike Cohn | `docs/agent-kit/user-stories/` (11 files) | `user-stories` | `tdd-pair` | **Delivered** |
| *User Story Mapping* | Jeff Patton | `docs/agent-kit/user-story-mapping/` (5 files) | `story-slicing` | — | **Delivered** — excerpt: ch. 2-4, 10-12, 16-17 |
| *The Scrum Guide* | Ken Schwaber & Jeff Sutherland | `docs/agent-kit/scrum/` (5 files) | `scrum` | — | **Delivered** |
| *Writing Effective Use Cases* | Alistair Cockburn | `docs/agent-kit/use-cases/` (9 files) | `use-cases` | — | **Delivered** |
| *Growing Object-Oriented Software, Guided by Tests* | Freeman & Pryce | `docs/agent-kit/goos/` (10 files) | `outside-in-tdd` | `tdd-pair` | **Delivered** |
| *Refactoring* | Martin Fowler | `docs/agent-kit/refactoring/` (9 files) | `refactoring` | `tdd-pair`, `code-reviewer` | **Delivered** |
| *Working Effectively with Legacy Code* | Michael C. Feathers | `docs/agent-kit/legacy-code/` (8 files) | `legacy-code` | `code-reviewer` | **Delivered** — excerpt: ch. 1-4, 6, 9-13, 23, 25 |
| *Release It!* | Michael T. Nygard | `docs/agent-kit/resilience/` (4 files) | `resilience` | `code-reviewer` | **Delivered** — excerpt: ch. 4-5 |
| *Clean Architecture* | Robert C. Martin | `docs/agent-kit/clean-architecture/` (10 files) | `clean-architecture` | `code-reviewer`, `domain-modeler` | **Delivered** |
| *Software Architecture in Practice* | Bass, Clements, Kazman | `docs/agent-kit/architecture-practice/` (5 files) | `architecture-practice` | `code-reviewer` | **Delivered** — excerpt: ch. 1, 3, 19-22 |
| *Clean Code* | Robert C. Martin | `docs/agent-kit/clean-code/` (11 files) | `clean-code` | `code-reviewer`, `tdd-pair` | **Delivered** |
| *Patterns of Enterprise Application Architecture* | Martin Fowler et al. | `docs/agent-kit/poeaa/` (10 files) | `enterprise-persistence` | — | **Delivered** — excerpt: ch. 1-3, 5, 9-12, 16 |
| *Continuous Discovery Habits* | Teresa Torres | `docs/agent-kit/continuous-discovery/` (8 files) | `framing-outcomes`, `conducting-weekly-customer-interviews`, `mapping-opportunities`, `prioritizing-opportunities`, `generating-solutions`, `testing-assumptions` | — | **Delivered** — excerpt: ch. 3, 5-10 |
| *Jobs to be Done: Theory to Practice* | Tony Ulwick | `docs/agent-kit/jtbd/` (4 files) | `defining-core-functional-jobs`, `mapping-jobs` | — | **Delivered** — excerpt: ch. 1-2, 4 (I-III), 8 |
| *Impact Mapping* | Gojko Adzic | `docs/agent-kit/impact-mapping/` (8 files) | `impact-mapping` | — | **Delivered** |
| *Introduction to Software Testing* | Paul Ammann & Jeff Offutt | `docs/agent-kit/software-testing/` (5 files) | `mutation-testing` | — | **Delivered** — excerpt: ch. 2, 5, 9 |
| *Escaping the Build Trap* | Melissa Perri | `docs/agent-kit/escaping-the-build-trap/` (6 files) | `build-trap` | — | **Delivered** |
| *Specification by Example* | Gojko Adzic | `docs/agent-kit/specification-by-example/` (7 files) | `specification-by-example` | — | **Delivered** — excerpt: ch. 1-11 |
| *Synthesis — agent harness* | Nygard, Freeman & Pryce, Adzic, Ammann & Offutt, Martin | — (no dedicated book; five digests cited by the skill) | `agent-harness` | `loop-engineer` | **Delivered** — synthesis, not a digested book |

**Scope**: twelve complete books and **nine topical excerpts** (PoEAA, *Release It!*, *Working Effectively with Legacy Code*, *Software Architecture in Practice*, *Continuous Discovery Habits*, *Jobs to be Done*, *User Story Mapping*, *Introduction to Software Testing* and *Specification by Example*), deliberately partial. The excluded chapters and the reason for their exclusion are in the `00-index.md` of each excerpt; a named gap is better than fake coverage.

Documentations are **reading digests**, not reproductions. They cite decisive formulations and refer to the pages of the source file used, each time indicated.

**Source repository**: the files used come from public GitHub repositories, detailed in "Source repositories explored". They are downloaded outside the repository, never committed (see the copyright warning below).

## Text provenance

| Book | Source used | Pagination |
|---|---|---|
| DDD | Final manuscript of 15 April 2003, 359 pages | That of the PDF; the bound edition differs |
| IDDD | 657-page PDF, Word conversion (extractable text) | Printed page = PDF page − 43 |
| Clean Architecture | 429-page PDF (converted EPUB), no printed folio | PDF page |
| Software Architecture in Practice | 460-page PDF, extractable text | Printed page = PDF page − 19 |
| Clean Code | 462-page PDF, extractable text | Printed page = PDF page − 31 (p. 1 = PDF 32) |
| TDD | Revision manuscript of 8 March 2002, 137 pages | That of the file; inconsistent internal headers |
| User Stories Applied | 291-page PDF, extractable text | Printed page = PDF page − 23 (p. 1 = PDF 24) |
| User Story Mapping | 324-page PDF, English O'Reilly edition, extractable text | Printed page = PDF page − 46 (p. 1 = PDF 47); roman = PDF − 2 |
| Use Cases (Writing Effective Use Cases) | Pre-publication manuscript of 16 September 1999, 204 pages | That of the file ("Page N of 204"); the bound edition differs |
| GOOS | 385-page PDF, extractable text | Printed page = PDF page − 25 (p. 1 = PDF 26) |
| Refactoring | Digitized 337-page PDF ("Another stupid release 2002J"), Java listings degraded by OCR | That of the PDF; the book's internal cross-references are offset |
| Working Effectively with Legacy Code | 458-page PDF, extractable text | Printed page = PDF page − 23 (p. 3 = PDF 26) |
| PoEAA | 487-page PDF, electronic edition without printed folio | PDF page; the printed edition has 560 |
| Release It! | 350-page PDF, 1<sup>st</sup> edition (2007) | That of the file; the body is paginated like the PDF |
| Continuous Discovery Habits | Unofficial zh-CN translation, page markers from the 271-page PDF edition | Original PDF page; **not rechecked** against the English edition |
| Jobs to be Done | 202-page PDF, extractable text | Printed page = PDF page |
| The Scrum Guide | 14-page PDF (cover + 13 printed pages), extractable text | Printed page = PDF page − 1 (p. 1 = PDF 2) |
| Impact Mapping | Leanpub PDF of 4 December 2014, 140 pages, figures absent from extraction | Printed page = PDF page − 7 (p. 1 = PDF 8) |
| Introduction to Software Testing | 473-page PDF, EPUB converted by calibre (Liberation Serif fonts), no printed folio | PDF page; the bound edition has ~345 pages |
| Escaping the Build Trap | vdoc.pub PDF of 199 pages, first O'Reilly edition (Nov. 2018), OCR artefacts on decorative pages | Printed page = PDF page − 17 (p. 1 = PDF 18) |
| Specification by Example | 295-page PDF, Manning 2011 edition, extractable text | Printed page = PDF page − 23 (p. 1 = PDF 24); roman = PDF + 1 |

**Copyright warning**: this kit contains **no full book text**. Quotes are short, attributed and paginated, for internal documentation purposes. Do not add copyrighted PDF, EPUB or `.mobi` files to it: the sources stay outside the repository.

**Fidelity**: when a passage is missing, truncated or unreadable in the source, the documentation says so (`[texte illisible]`, "missing content"). No gap is filled by deduction. When Beck or Evans contradict themselves or leave a question open, it is kept as is.

## What the kit is not

- **Not a substitute for books.** Digests help find a rule again; they do not replace reading.
- **Not a set of recipes.** Skills give decision criteria and review signals, not procedures.
- **Not a quality guarantee.** A skill applied without judgment produces code that conforms
  to the text and is bad for the problem.
- **Not a runtime.** It provides the graph format, the contract and `scripts/graph_check.py`;
  execution, gates and evidence belong to the runner in the user's project.

## Contributing

Maintenance, build targets, verification, evaluation and book provenance live in
[CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code and tooling are MIT; documentation digests are CC BY-SA 4.0 (see [LICENSE](LICENSE)
and [LICENSE-docs](LICENSE-docs)).
