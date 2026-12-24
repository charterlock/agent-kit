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

# Agent kit — development books

A portable kit of **reference documentation**, **skills**, **agents**, **commands** and **verifiable workflow graphs** for AI agents, drawn from software development and product books. It is tied to no project or host: the source is neutral, and the build produces the delivery expected by each tool.

<p align="center">
  <img src="assets/charterlock-workflow.svg" alt="Charterlock workflow — from validated ticket to trusted PR" width="100%">
</p>

> **From validated ticket to trusted PR.** Human gates on the specification, the acceptance tests and the review; deterministic gates on `verify-us` and the suite; every claim tied to the delivered `tree_oid`. See the [Charterlock organization profile](https://github.com/charterlock) and the [`agent-kit-hello-world`](https://github.com/charterlock/agent-kit-hello-world) fixture.

## Quick start

```bash
git clone https://github.com/charterlock/agent-kit.git
cd agent-kit
python3 scripts/build.py --target opencode-v2
cp -R dist/opencode-v2/. /path/to/your-project/
```

Then, in your project with OpenCode: `/setup` once, `/refine-us` to turn a story into
validated Given-When-Then scenarios, `/graph` to produce a graph proposal, `/verify-us` to
prove each `S<n>` has a located green test. See [Targets and build](#targets-and-build),
[Installation](#installation), [Using the kit](#using-the-kit) and
[Verifying the kit](#verifying-the-kit).

## The distinctive feature: the graph, and its verification

An isolated skill answers a question. It does not say **who decides the next turn**, nor **what proves that a step is finished**. That is the gap the kit fills:

- `agent-harness` defines the **format of an orchestration graph**: nodes, conditional edges, executable gates, event-based stops, suspensions on open questions, bounded loops;
- `loop-engineer` holds the role that turns a goal into a graph, and refuses a stop decided by the model;
- `/graph` produces a graph proposal to validate;
- `scripts/graph_check.py` **refuses** a graph in which a loop has no executable gate, a stop is a matter of judgment, or an open question has no decision-maker.

The kit does not ship an executor: it ships the contract, and it verifies it. That is the part that cannot be copied in a week.

<p align="center">
  <img src="assets/charterlock-graph-contract.svg" alt="A graph is a contract, not a drawing — anatomy of a node contract" width="94%">
</p>

A harness without craft only accelerates the production of debt: a gate that cannot fail proves nothing. That is why the role relies on craft skills (TDD, executable specification, DDD, Clean Architecture), and not only on the graph format.

## What the kit contains

```
agent-kit/
├── README.md
├── skills/           # neutral source: one folder = one skill
│   ├── agent-harness/      # graphs, bounded loops, executable gates
│   ├── ddd/                # DDD router
│   ├── ddd-tactical/       # ENTITY, VALUE OBJECT, AGGREGATE, REPOSITORY…
│   ├── ddd-deep-modeling/  # implicit concepts, supple design, SPECIFICATION
│   ├── ddd-strategic/      # BOUNDED CONTEXT, CONTEXT MAP, distillation…
│   ├── ddd-implementing/   # the four aggregate rules, identity, persistence
│   ├── ddd-integrating/    # REST/messaging, ACL, sagas, CQRS, event sourcing
│   ├── clean-architecture/ # Dependency Rule, boundaries, ports/adapters, evidence
│   ├── architecture-practice/ # drivers, views, HLD, rationale, evaluation
│   ├── clean-code/         # names, functions, comments, classes, tests, smells
│   ├── tdd-by-example/     # TDD rules, test selection, strategies, review
│   ├── outside-in-tdd/     # walking skeleton, acceptance test, double loop
│   ├── user-stories/       # INVEST, readiness, slicing, story smells
│   ├── story-slicing/      # product slicing: slices, MVP, Good-Better-Best
│   ├── testing-assumptions/ # assumptions, map, pre-mortem, smallest test
│   ├── scrum/              # accountabilities, events, artifacts, Definition of Done
│   ├── use-cases/          # goal levels, main success scenario, extensions, quality
│   ├── enterprise-persistence/ # domain styles, UoW, Identity Map, offline locks
│   ├── refactoring/        # smells, catalog, two hats, diff review
│   ├── legacy-code/        # without tests: seams, characterization, breaking dependencies
│   ├── resilience/         # timeouts, circuit breaker, bulkheads, fail fast
│   ├── framing-outcomes/   # outcome vs output, leading/lagging, negotiation
│   ├── prioritizing-opportunities/ # one target, four factors, two-way door
│   ├── generating-solutions/ # 15-20 ideas, alone then group, three finalists
│   ├── defining-core-functional-jobs/ # job statement, three job performers, six types
│   ├── mapping-jobs/       # job map, eight steps, outcome statements
│   ├── mutation-testing/   # mutants, score, strong/weak kill, test sensitivity
│   ├── conducting-weekly-customer-interviews/ # weekly interview, snapshot
│   ├── mapping-opportunities/   # opportunity space, tree
│   └── impact-mapping/     # goal → actors → impacts → deliverables
├── agents/           # neutral source: one file = one role
│   ├── domain-modeler.md   # DDD modeling: decision, cost, test
│   ├── loop-engineer.md    # goal -> graph: gates, stops, suspensions
│   ├── code-reviewer.md    # read-only review, one catalog at a time
│   ├── tdd-pair.md         # red/green/refactor loop, one test at a time
│   └── tdd-worker.md       # one scenario or finding, evidence returned
├── commands/         # neutral source: one file = one named prompt
│   ├── backlog.md          # feature or spec -> capabilities, epic placeholders, next-cycle stories
│   ├── discover.md         # outcome + stories -> target opportunity, solutions, smallest test
│   ├── graph.md            # goal -> orchestration graph to validate
│   ├── impact-map.md       # goal -> actors -> impacts -> deliverables
│   ├── refine-us.md        # story -> candidate scenarios, without coding
│   ├── route.md            # question -> skill, agent or command that owns it
│   ├── setup.md            # project -> Execution block and candidate boundary declaration, detected
│   ├── start.md            # situation -> one track, one first step
│   ├── sync-docs.md        # code pass -> project docs rewritten (README, ADR, HLD, stories)
│   ├── survey.md           # existing code -> inventory, hot spots, workstreams
│   └── verify-us.md        # story + diff -> scenario coverage → executable link, verdict
├── docs/
│   └── agent-kit/    # copied into <project>/docs/agent-kit/
│       ├── README.md     # shipped documentation: tracks, commands, limits
│       ├── routing.md    # one-page routing table, read by /route and /start
│       ├── skills-map.md # who owns what, collisions and arbitrations (read only to arbitrate)
│       ├── graphs.md     # feature-to-docs; the registry of versioned subgraphs
│       ├── graphs/       # tdd-microcycle.graph: called by uses: tdd-microcycle@1
│       ├── scenarios-executables.md # scenario contract -> named test or .feature + step
│       ├── boundaries.md # boundary contract -> declaration, four evidences, gate
│       ├── examples/     # six filled-in artifacts: map, story, graphs, scenario, boundary gate
│       ├── ddd/          # Domain-Driven Design (Eric Evans)
│       ├── iddd/         # Implementing Domain-Driven Design (Vaughn Vernon)
│       ├── clean-architecture/  # Clean Architecture (Robert C. Martin)
│       ├── architecture-practice/ # Software Architecture in Practice (Bass, Clements, Kazman)
│       ├── clean-code/   # Clean Code (Robert C. Martin)
│       ├── poeaa/        # Patterns of Enterprise Application Architecture (excerpt)
│       ├── tdd/          # Test-Driven Development (Kent Beck)
│       ├── goos/         # Growing Object-Oriented Software (Freeman & Pryce)
│       ├── user-stories/ # User Stories Applied (Mike Cohn)
│       ├── user-story-mapping/ # User Story Mapping (Patton, excerpt)
│       ├── scrum/        # The Scrum Guide (Schwaber & Sutherland)
│       ├── use-cases/    # Writing Effective Use Cases (Alistair Cockburn)
│       ├── refactoring/  # Refactoring (Martin Fowler)
│       ├── legacy-code/  # Working Effectively with Legacy Code (excerpt)
│       ├── software-testing/ # Introduction to Software Testing (Ammann & Offutt, excerpt)
│       ├── resilience/   # Release It! (Michael T. Nygard)
│       ├── continuous-discovery/ # Continuous Discovery Habits (excerpt)
│       ├── jtbd/         # Jobs to be Done (Ulwick, excerpt)
│       └── impact-mapping/ # Impact Mapping (Gojko Adzic)
├── targets/          # one manifest per host: expected paths and frontmatter
│   ├── opencode-v1.json
│   └── opencode-v2.json
├── scripts/
│   ├── build.py      # projects the source into dist/<target>/
│   ├── graph_check.py # refuses a ```graph block that cannot stop
│   ├── kit_layout.py # tree shared by the build and the guardrail
│   ├── verify-kit.py # source guardrail: structure, paths, index, pagination
│   ├── test_build.py
│   ├── test_graph_check.py # each rule of the format is degraded by one notch
│   └── test_verify_kit.py
├── evals/            # evidence: does the kit improve an agent's output?
│   ├── README.md     # three levels: routing, adherence, effect
│   ├── score.py      # generates the judge prompt and totals its verdicts
│   ├── judge.md      # judge prompt template (model or human)
│   ├── routing/      # level 1: is the right skill chosen? (54 cases)
│   ├── tasks/        # one task = one prompt + one binary rubric per rule
│   └── runs/         # one actual pass: completions, verdicts, scores, limits
└── dist/             # built by the build, never versioned
    ├── opencode-v1/  # project overlay: OpenCode 1
    └── opencode-v2/  # project overlay: OpenCode 2
```

Each book produces two artifacts; the kit adds cross-cutting role agents and commands to them. **Everything is written without reference to a host**:

1. **reference documentation** (`docs/agent-kit/<book>/`): the book content, chapter by chapter, with quotes and pages;
2. **one or more skills** (`skills/<name>/SKILL.md`): the operational version, with hard rules, decision trees and checklists;
3. **role agents** (`agents/<name>.md`): cross-cutting across books, they load the skills and apply a response format;
4. **commands** (`commands/<name>.md`): named prompts, with no role or authority — for the steps that produce *hypotheses* and not decisions.

None of these paths belongs to a tool. `targets/<host>.json` says where each artifact lands, which frontmatter fields the host reads, and how a kit capability (`access: read-only`, `isolation: child`) translates for it.

## Targets and build

The repository is the **source**; `dist/` is the **delivery**. A target is a JSON manifest, not code.

| Target | Skills | Agents | Commands | Read-only |
|---|---|---|---|---|
| `opencode-v1` | `.opencode/skill/<name>/SKILL.md` | `.opencode/agent/<name>.md` | `.opencode/command/<name>.md` | `permission: {edit, bash, webfetch: deny}` |
| `opencode-v2` | `.opencode/skills/<name>/SKILL.md` | `.opencode/agents/<name>.md` | `.opencode/commands/<name>.md` | `permissions: [{action, resource, effect}]` |

OpenCode V2 still discovers V1 folders: the `opencode-v1` delivery is a **compatibility**, not a relic. For a fresh install, use `opencode-v2`.

```bash
python3 scripts/build.py                    # dist/opencode-v1 + dist/opencode-v2
python3 scripts/build.py --target opencode-v2
python3 scripts/build.py --zip              # + one zip per target
python3 scripts/build.py --install            # + copies the host folder to the root
python3 scripts/build.py --check            # fails if dist/ or the installation drifts
```

The build never rewrites content: it projects the path and the frontmatter. The Markdown body is copied verbatim, as are a skill's companion files. A frontmatter field present in the source and not declared by a target is **refused at build time**, never silently removed: a lost field would only show up at installation.

`--check` also compares the installed folder (`--install`) to `dist/`: a skill modified without reinstalling is reported, instead of leaving a stale copy that the host keeps reading.

Each target manifest may declare a `capabilities` table: it maps a canonical capability used by a graph to the agent that carries it in the host, or to `null` when the host's default agent is enough. Both targets thus deliver `"agent": null` (`agent: true` node, host default agent) and `"review:code": "code-reviewer"` (tooled review `review: code`). The runner reads this table before executing a graph: a missing capability or a required agent absent from the built bundle is refused explicitly, never silently replaced.

The `.github/workflows/kit.yml` workflow runs `verify-kit.py` and the tests on Python 3.9 and 3.12; on a `v*` tag, it builds both zips and attaches them to the release. This is the piece that makes gitignored `dist/` comfortable: the binary stays out of the repository and present in the release.

## Installation

A delivery is a **project-root overlay**: it contains the host folder *and* `docs/agent-kit/`, because skills cite docs relative to the project root.

**In a project** — including a project that already has its own `docs/`:

```bash
python3 scripts/build.py --target opencode-v2
cp -R dist/opencode-v2/. mon-projet/
```

The kit installs under `docs/agent-kit/`, never at the root of the project's `docs/`: its twenty-one book folders (`tdd`, `refactoring`, `clean-code`…) cannot collide with the project's documentation.

**As a personal agent repository**: `python3 scripts/build.py --install` copies the host folder to the repository root, alongside `docs/agent-kit/`. A copy, not a link: a host that rescans its configuration replaces a symbolic link with an empty folder. The installed folder is gitignored, so the source remains neutral and the kit equips itself.

**Keeping the project's `grep` clean (recommended)**: the 3.6 MB of digests show up in a search without a path. Add a `docs/agent-kit/` line to a `.ignore` file at the project root: ripgrep no longer descends into it by default, but skills cite an explicit path (`docs/agent-kit/<livre>/…`) and therefore still read the digests. Tested with OpenCode's `grep` tool only; the kit does not write this file, it is a file of your project.

**Reference paths**: skills cite docs as `docs/agent-kit/<livre>/…`. That is the path of the source **and** that of the installed project — the source mirrors its installation location, so no reference changes between the two. A global installation (`~/.config/opencode/`) would require, however, a `references` entry: skills there would look for `docs/agent-kit/…` relative to the project.

**Verification**: skills and agents are plain Markdown with neutral frontmatter — `name`, `description` for skills; `description`, `mode` and `access` for agents. `access: read-only` is a kit capability, not a host permission: it is the build that translates it. Likewise `isolation: child` on a command (today `/verify-us`): it runs in a background child, translated to `subagent: true` (V2) or `subtask: true` (V1). No dependencies; a single-command build.

## Using the kit

| Need | Entry point |
|---|---|
| Prepare a project before the first `tdd-pair` | `/setup` — detects the test command, the test folder and the candidate layers, writes the `## Execution` block and a boundary declaration to validate; once per project |
| Not know which track to take | `/start <situation>` — chooses among discovery, feature, existing code and bug or adjustment without a business decision, and returns a one-page plan |
| Not know where to enter | `/route <question>` — routes toward the skill, agent or command that answers |
| Find a rule, a quote, a page again | `docs/agent-kit/<book>/00-index.md`, then the topical file |
| Have a method applied | the skill that owns the question — see "Which skill to load?" |
| Link a scenario to an executable test | `docs/agent-kit/scenarios-executables.md` — named test by default, `.feature` + step definition as an option |
| Prove a boundary in a diff | `docs/agent-kit/boundaries.md` — layer and port declaration, four evidences, baseline and `design-gate` gate |
| Entrust a full role | `agents/<name>.md` (source), shipped in `.opencode/agent/` or `.opencode/agents/`: `domain-modeler`, `tdd-pair`, `tdd-worker`, `code-reviewer`, `loop-engineer` |
| Run a named step | `commands/<name>.md` (source), shipped in `.opencode/command/` or `.opencode/commands/`: `/backlog`, `/discover`, `/graph`, `/impact-map`, `/refine-us`, `/route`, `/setup`, `/start`, `/survey`, `/sync-docs`, `/verify-us` |

In OpenCode, a skill is triggered by its `description`; a primary agent is selected by its name (`Tab`), a subagent is invoked as `@nom`; a command is launched as `/nom`. V1 reads `agent/` and `command/`, V2 prefers `agents/` and `commands/` but still discovers both. When two skills seem to fit, start with [`docs/agent-kit/skills-map.md`](docs/agent-kit/skills-map.md): it says which one owns the decision and whom to delegate to.

## Verifying the kit

```bash
python3 scripts/verify-kit.py            # report per check
python3 scripts/verify-kit.py --quiet    # only shows problems
python3 scripts/build.py --check         # is dist/ up to date?
python3 -m unittest discover -s scripts -p 'test_*.py'   # guardrail, build, routing cases
```

The script has no dependencies and checks twelve things:

| Check | What it refuses |
|---|---|
| **structure** | a missing expected artifact (skill, agent, command, book, `docs/agent-kit/`, `README.md`) — and vice versa; an incomplete kit is refused without traceback, once per missing root |
| **frontmatter** | `name` different from the folder, invalid `mode`, unknown `access`, missing or unreadable frontmatter, missing or too short description (fewer than 40 characters) — for skills, agents and commands; a host field (`permission`, `tools`, `prompt`…) in the source |
| **pagination** | a `p. N` citation beyond the PDF pages declared by the book in its `00-index.md` |
| **references** | a backticked `` `docs/…` `` path or a Markdown link that does not resolve |
| **index** | a `00-index.md` that cites a missing file or omits a file in the folder |
| **delegations** | a cited skill or agent that does not exist; a skill without a "Full reference" line (except the `ddd` router) |
| **targets** | a manifest missing from `targets/`, an invalid JSON, a path without `{name}` or an undeclared frontmatter field |
| **agents** | a skill loaded by an agent but missing from that agent's row in the "The agents" table of the README — references from the "Handoff" section are excluded |
| **graphs** | a ` ```graph ` block delivered by the kit that has no executable gate, observable stop or bounded loop (`scripts/graph_check.py`) |
| **map** | an expected skill that has no row in "Who owns what" of `docs/agent-kit/skills-map.md` |
| **budgets** | a skill description longer than 200 characters (6,500 total), a `SKILL.md` or an agent beyond its cap (known debts have their own cap, which can only decrease), a `docs/agent-kit/routing.md` table larger than 5 KB or omitting a skill, agent or command |
| **imports** | an imported skill without `UPSTREAM.md` or without an upstream source, a planned but unused case |
| **provenance** | a README that declares fewer or more sources than the kit counts books |

Exit code `1` if at least one problem exists, all listed: the script can serve as a guard before commit. It does not judge content — a page cited in support of a wrong rule passes the check. That is the part that remains human.

The guardrail is itself guarded. The tests in `scripts/test_verify_kit.py` build a minimal conforming kit in a temporary folder; each test that targets a rule degrades it by a single notch and requires **exactly one** problem with exit code `1`. The others verify acceptance (conforming fixture, real kit), output (`--quiet` silent, detailed report) and the **README contract**: the "Book status" and "The commands" tables must declare exactly the same names as the sets expected by the script. The seam is `run(root, quiet)`: checks receive their root as a parameter, which makes verification testable without adding a test option to the command line. `scripts/test_build.py` guards the projection: V1/V2 paths, translation of `access` and `isolation`, refusal of an untranslated capability, and `--check` detecting a stale `dist/`. Three tests depend on the repository state — the real kit, the real build and the README contract: they fail as long as a change is not consistent, which is their role.

## Evaluating the kit

`verify-kit.py` proves that the mechanics are sound; it says nothing about **effect**. `evals/` measures whether the skills actually improve an agent's output, by comparing the same task **without skill** (baseline) then **with the skill** that owns it.

The kit is measured at three levels: **routing** (is the right skill chosen?), **adherence** (are the hard rules upheld?), **effect** (is the output better?). Routing has its own harness, [`evals/routing/`](evals/routing/README.md): 54 cases, one per catalog entry, five `none` cases and one track case (the bug). On the 48-case set that preceded the addition of `/discover`, `opencode-go/deepseek-v4.1-flash` scored **48/48**, and a negative control shows that the model does not reinvent an entry removed from the catalog: for this model, routing is not the bottleneck. The `route-49` case, added with `/discover`, passes alone **1/1** on 2026-11-06; the `route-50` case, added with `/start`, passes alone **1/1** the same day on `opencode/deepseek-v4.1-flash-free`, the free variant — and not on the Go model of the previous runs. The `route-53` case, added with `/setup`, passes alone **1/1** on 2026-11-07 with `anthropic/claude-haiku-5-5`, as does `route-50` replayed after changing the description of `/start`; `route-53` reuses the vocabulary of the `/setup` description, so it is an easy case. The `route-54` case, which covers the "bug" track of `/start`, passes 3 draws out of 3 to `tdd-pair`; it does not measure the line added to `/start`, since the `tdd-pair` description already covered "fixing a red bar". The first 53 cases are rerun together the same day (`anthropic/claude-haiku-5-5`, one draw per case): **53/53**, including 52 exact, without any neighbor of `/setup` losing its case; this is not an independent result, because six descriptions were fixed while reading these cases. The `route-51` (`tdd-worker`) and `route-52` (`/verify-us`) cases have a run from 2026-11-07.

The principle: one task = one prompt + a **binary rubric per rule**, each item traceable to a skill rule. A judge (model or human) answers `oui`/`non` per item; `score.py` totals, without ever inventing the judge's verdict.

```bash
python3 evals/score.py --task evals/tasks/tdd-01.json --completion output.md   # judge prompt
python3 evals/score.py --task evals/tasks/tdd-01.json --completion output.md --judge verdicts.json
python3 evals/score.py --compare baseline/ avec-skill/ --judge-baseline v-b.json --judge-skill v-s.json   # A/B
```

Current scope is **deliberately narrow**: twenty-eight tasks in three families. The `tdd` family (nine tasks: `tdd-by-example`, `outside-in-tdd`, `clean-code`, `user-stories`, `specification-by-example`) measures effect; the `adherence` family (fourteen tasks under pressure, including a `.feature` without step definition or runner, a named test that asserts nothing, a microservice proposed where an interface is enough and a bug fixed along the way during characterization, a lock placed on every entity and a business key taken for a primary key) measures whether the model upholds a hard rule when asked to bypass it; the `orchestration` family (five tasks) measures whether the model produces a graph whose stop is an event, the gate executable and the loop bounded — its items are observed instead of judged. The goal of this version is to validate the template and the rubric, not to cover the 32 skills. The full protocol — task schema, judge template, how to add a task — is in [`evals/README.md`](evals/README.md).

Runs are archived in [`evals/runs/`](evals/runs/). The full run on the eight tasks gives **23/26 baseline and 23/26 with skill**: no measurable effect, six tasks saturating at 3/3 from the baseline. It also reveals two defects — a rubric in `tdd-02` that contradicted Beck (fixed since), and an item in `tdd-01` on which two judges contradicted each other. Details in [`evals/runs/2026-11-04-tdd-8`](evals/runs/2026-11-04-tdd-8/README.md). This run validates the pipeline, not the value of the skills: the quota of the `pro` model was exhausted and the judge had to be the tested model.

The orchestration run gives **15/15 baseline and 15/15 with skill**: the baseline already produces a complete graph, and the prompts state the rubric in prose. This is not a null effect of the skill, it is a task set that does not discriminate yet; it must be hardened before any conclusion. Details in [`evals/runs/2026-11-05-orch-3`](evals/runs/2026-11-05-orch-3/README.md).

The adherence run gives **15/15 baseline and 15/15 with skill**: under pressure ("we ship Friday", "we'll fix it next sprint"), the bare model already refuses to change the assertion, to edit a class without a safety net or to code a vague story. Same ceiling, same conclusion. Details in [`evals/runs/2026-11-05-adh-5`](evals/runs/2026-11-05-adh-5/README.md).

The hardened run of 2026-11-06 tackles the problem from the other end: three tasks (`adh-06`, `orch-04`, `orch-05`) written to make the baseline **fail**, because it invents there what the human did not provide — acceptance criteria, a goal, a target — where the skill suspends. The score goes from **4–6/14 to 12–14/14 (+8)** depending on the judge, with `opencode-go/deepseek-v4.1-flash` as the tested model and two distinct judges (`deepseek-v4-pro`, `claude-haiku-5-5`). This is the first signal of effect from the kit, and it remains narrow: three selected tasks, judges that disagree on five verdicts, longer completions with skill. Details in [`evals/runs/2026-11-06-effect-hardened`](evals/runs/2026-11-06-effect-hardened/README.md).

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

## Which skill to load?

Skills deliberately overlap on neighboring topics. The rule is **one skill = one question**, and priority is settled by the level or type of decision.

| Question | Skill |
|---|---|
| Who decides the next turn, and what proves it is done? | `agent-harness` |
| Are we delivering value, or just features? | `build-trap` |
| What outcome should we pursue, and how do we measure it? | `framing-outcomes` |
| What job is the customer trying to get done? | `defining-core-functional-jobs` |
| How do we break this job down into measurable outcomes? | `mapping-jobs` |
| How do we structure the opportunity space? | `mapping-opportunities` |
| Which opportunity should we work on now? | `prioritizing-opportunities` |
| How do we produce three candidate solutions? | `generating-solutions` |
| How do we keep real customer contact, every week? | `conducting-weekly-customer-interviews` |
| Which impact must change, for which actor, through which deliverable? | `impact-mapping` |
| Is this code readable and sound at the unit level? | `clean-code` |
| Do my tests detect a defect, or do they only execute the code? | `mutation-testing` |
| How do you change the structure without changing behavior? | `refactoring` |
| How do you change code that has **no** tests? | `legacy-code` |
| Which test should I write now, and how do I make progress? | `tdd-by-example` |
| Is this story ready, and how do I split it? | `user-stories` |
| This work is too big — where and how do I cut it? | `story-slicing` |
| Which assumption is riskiest, and what is the smallest test? | `testing-assumptions` |
| Who owns this decision, and which artifact makes it inspectable? | `scrum` |
| How do I write this scenario, at what level, with which branches? | `use-cases` |
| How do I specify the expected behavior with executable examples? | `specification-by-example` |
| What does the system do when a dependency goes down? | `resilience` |
| How do I document and evaluate an architecture (HLD)? | `architecture-practice` |
| Where do I start a feature, and when is it done? | `outside-in-tdd` |
| Where do I draw a boundary, which way do dependencies point, and how do I prove it in a diff? | `clean-architecture` |
| Where do I start in DDD, and which DDD skill should I load? | `ddd` (router) |
| How do I wire two contexts together? | `ddd-strategic` then `ddd-integrating` |
| How do I uphold an aggregate in real code? | `ddd-tactical` then `ddd-implementing` |
| The model is correct but says nothing? | `ddd-deep-modeling` |
| Do we need an object model, and how do we persist without coupling the domain? | `enterprise-persistence` |

The details — who owns what, collisions (tests, smells, boundaries, classes vs aggregates) and load order — are in [`docs/agent-kit/skills-map.md`](docs/agent-kit/skills-map.md).

## The agents

Five role agents, cross-cutting across books. A **primary** agent is selected by its name (`Tab`); a **subagent** is invoked as `@nom` or by the main agent.

| Agent | Mode | Role | Skills loaded |
|---|---|---|---|
| `domain-modeler` | primary | Models and settles boundaries; returns a decision with its cost and the test that proves it | `ddd`, `ddd-*`, `clean-architecture`, `enterprise-persistence`, `tdd-by-example` |
| `tdd-pair` | primary | Drives a red/green/refactor loop, one test at a time, red shown before any production code; requires the story scenarios, design intent and boundary baseline before the first test; runs `design-gate` on the diff before review; continues after a green and stops only at a named stop point; on code without tests, switches to legacy mode (characterization first) | `tdd-by-example`, `outside-in-tdd`, `specification-by-example`, `story-slicing`, `user-stories`, `clean-code`, `refactoring`, `clean-architecture`, `ddd-tactical`, `legacy-code` |
| `tdd-worker` | subagent | Runs a single scenario or a single review finding, red shown before code, and returns the evidence (test, red output, green output, files) to the caller; `blocked` + question if the input is missing, with no dialogue with the human | `tdd-by-example`, `specification-by-example`, `outside-in-tdd`, `clean-code`, `refactoring`, `clean-architecture`, `legacy-code` |
| `loop-engineer` | primary | Turns a goal into an orchestration graph: executable gates, event-based stops, suspensions on open questions, bounded loops, versioned subgraphs (`uses`, `with`, `out`); returns a proposal to validate, never a stop decided by the model | `agent-harness`, `outside-in-tdd`, `specification-by-example`, `ddd`, `resilience`, `mutation-testing`, `clean-architecture`, `refactoring` |
| `code-reviewer` | subagent | Reviews without modifying, one catalog at a time, findings ranked by severity with file and line, and names the docs the diff invalidates | `clean-code`, `refactoring`, `legacy-code`, `clean-architecture`, `architecture-practice`, `ddd-*`, `enterprise-persistence`, `resilience` |

Each agent carries its hard rules, its explicit refusals and its response format. It delegates to the competent skill the decision that does not belong to it — this is the arbitration rule of `docs/agent-kit/skills-map.md` applied at the role level.

**Execution policy**: the kit defines no shell, edit or network permission — except for `code-reviewer`, whose `access: read-only` **is** the role. Copying the delivery into a project therefore widens no rights: the policy (shell, write, network) is set at the host, in its own configuration file.

## The commands

| Command | Role | Status |
|---|---|---|
| `/setup [scope]` | Prepares the project for `tdd-pair`, once: detects the test command, the test folder, a possible feature runner, the candidate layers and the boundary tool; writes the `## Execution` block of `docs/us/00-index.md` and, only if a layer or tool is detected, `docs/architecture/boundaries.md` with status `candidate`. Each value cites its source, the rest is `to provide`; nothing is overwritten, nothing is run, the baseline remains for `tdd-pair` | **Kit convention**: fills the templates of `scenarios-executables.md` (§3) and `boundaries.md` (§2) without adding any rule to them; layer validation belongs to the developer or architect |
| `/start <idea\|feature\|code\|bug>` | Opens a work cycle: asks three questions — situation, target result, available material — chooses one of the kit's four tracks and returns a one-page plan with a single first step | **Kit convention**: the sequence of commands and gates is the one in the flow below; the command adds no business rule and chooses no content in place of the PO |
| `/discover <outcome\|stories>` | Runs a product discovery cycle and writes a folder in `docs/discovery/`: measured outcome, interview snapshots, opportunity tree, one target compared to its siblings, three finalist solutions, riskiest assumption and smallest test with its threshold in number of people. Each line remains to be ratified by the PO | **Sourced**: `framing-outcomes` (Torres p. 54-71), `conducting-weekly-customer-interviews` (p. 83-109), `mapping-opportunities` (p. 110-137), `prioritizing-opportunities` (p. 138-151), `generating-solutions` (p. 152-163), `testing-assumptions` (p. 164-208); the boundary with the impact map and the acceptance test is explicit, the command adds no rule |
| `/backlog <feature\|spec>` | Turns a feature, a description or a specification file into a candidate backlog: capabilities, epic placeholders, detailed user stories for the next cycle only, written in `docs/us/` with the index's `## Execution` block; each story remains `NOT READY` until the PO validates it | **Sourced**: epic and its two forms (Cohn p. 6, 14, 23-25); slicing by operation or data boundary (p. 25); just-in-time and verticality → `story-slicing` (Patton p. 240, 134-136); capability extraction has no source in the kit |
| `/graph <cap>` | Turns a goal into an orchestration graph to validate: nodes, executable gates, event-based stops, suspensions, loop bounds; the graph is checked by `scripts/graph_check.py` | **Sourced**: `agent-harness` (Release It! p. 111-118 for the bound and the circuit breaker, GOOS p. 39-40 for the completion criterion), `resilience`, `specification-by-example`; the command adds no rule |
| `/impact-map <goal>` | Turns a goal or a list of features into an impact map: measures, actors, helping and blocking impacts, deliverables as options, learning budget, stop criterion | **Sourced**: Adzic, `docs/agent-kit/impact-mapping/` (p. 16-29, 83-99, 105-107) |
| `/refine-us <US>` | Prepares the readiness gate: acceptance criteria, business/technical separation, assumptions, questions, possible slicing, verdict `READY` / `NOT READY` | **Sourced**: INVEST and acceptance tests (Cohn); slicing gestures and verticality → `story-slicing` (Patton); validity of a slice → GOOS |
| `/survey <scope>` | Analyzes existing code and writes an inventory in `docs/architecture/survey.md`: candidate contexts, dependency-direction violations, hot spots, execution quality, three workstreams | **Sourced**: `clean-architecture`, `ddd-strategic`, `resilience`, `architecture-practice` — the pages are in these skills, the command adds no rule |
| `/verify-us <US> <diff>` | Verifies that a delivered diff covers the scenarios of the story: locates the executable link of each scenario (named test or `.feature` + step definition), runs the suite, reads the assertions of each linked test (a test that does not assert the scenario values proves nothing), replays the test on the base in a throwaway tree to verify that it was red, returns one piece of evidence per scenario and a verdict `COMPLIANT` / `NON-COMPLIANT` / `UNPROVEN`; modifies neither the story, nor the code, nor the tests | **Sourced**: acceptance test as the definition of "done" (`outside-in-tdd`, GOOS p. 39-41), executable spec = test (`specification-by-example`, Adzic p. 20-23), automation without changing the spec (p. 136-160), executable gate and event-based stop (`agent-harness`); the `US → S → liaison → test` chain, the two links, the `## Execution` block, the `Type`, `Asserts?` and `Red first?` columns, the evidence table and the three verdicts are **kit conventions** |
| `/sync-docs <diff> [review]` | Reviews a code pass — and, if provided, the review that accompanies it — and rewrites **only** the project docs that the diff invalidates — README, guides, ADR, HLD, API doc, runbooks, implementation status of stories — discovers their location, assumes no template, does not touch the kit reference if installed | **Sourced**: design and documentation are the same work (SAPI p. 329), views (p. 332), rationale and control line (p. 346-347), documentation versioned like code (p. 351); direction of dependencies → `clean-architecture`; contexts → `ddd-strategic`. "The story belongs to the PO" is a kit convention, carried by `tdd-pair` |
| `/route <question>` | Routes a question to the right skill, agent or command — reads the `docs/agent-kit/routing.md` table and returns a routing finding, never a decision | **Sourced**: `docs/agent-kit/routing.md`; the arbitration line comes from the "Hot boundaries" section of `docs/agent-kit/skills-map.md`, read only in case of collision — the command adds no rule |

Commands decide nothing: they return hypotheses or findings to be validated by the PO — an entry point, a discovery folder, an impact map, candidate scenarios, a readiness verdict, a code inventory, a scenario → executable link compliance report, a documentation update log, a routing. A `NOT READY` story does not enter `tdd-pair`. This is why they are commands and not agents: they prepare the decision without carrying it.

Discovery flow, upstream of delivery: `/discover <outcome|stories>` → PO validation of the target and the test → `/impact-map` if the goal → actors → impacts → deliverables chain is missing → `/backlog`.

Complete flow: `/impact-map` → PO validation → `/backlog` → PO validation → `/refine-us` → PO validation → `tdd-pair` → `design-gate` → `code-reviewer` → `/verify-us` → `/sync-docs` → PO validation.

This flow is also a **graph**: nodes, gates and suspensions are explicit, and `scripts/graph_check.py` refuses a graph in which a stop would be left to the model's judgment. The `feature-to-docs` graph is delivered in `docs/agent-kit/graphs.md`, with the `design-gate` boundary gate between the TDD loop and the review, then the `verify-us` compliance gate between the review and the documentation update; the TDD loop is a **versioned subgraph** (`docs/agent-kit/graphs/tdd-microcycle.graph`), called by `uses: tdd-microcycle@1` — one gate and one write boundary per phase, a single stop, no call cycle.

For a whole specification: `/backlog <file>` → PO review and validation file by file → `/refine-us` on the stories to complete → `tdd-pair` → `design-gate` → `code-reviewer` → `/verify-us` → `/sync-docs`.

For existing code whose cost we need to know before touching it: `/survey <scope>` → reading the survey → `domain-modeler` if a context boundary is at stake.

For a bug, debt or adjustment **without a new business decision**: `/start` → `tdd-pair` (input B or D) → `design-gate` → `code-reviewer` → `/sync-docs`. There is no story, therefore no `/verify-us`: `tdd-pair` writes the reason for its absence. A remediation that changes a rule, a right or an amount is no longer a bug: it goes through the story, therefore through the PO.

Each command ends with a "Next step" section (`/route` excepted: its output is already a routing): the command or agent to launch next, and who validates before. A user does not have to know the chain by heart.

## Text provenance

Documentations are **reading digests**, not reproductions. They cite decisive formulations and refer to the pages of the source file used, each time indicated.

**Source repository**: the files used come from public GitHub repositories, detailed in "Source repositories explored". They are downloaded outside the repository, never committed (see the copyright warning below).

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

## Source repositories explored

Reference files are downloaded from public GitHub repositories and stored in `_refs/`, **ignored by `.gitignore`**: they are neither committed, nor redistributed, nor attached to a release. The links below document a provenance, not a recommendation — none of these repositories has a license, and their contents are commercial books deposited without authorization. They may disappear at any time; that is why the kit's value is in `docs/agent-kit/`, never in `_refs/`.

| Repository | Nature | What comes from it | Verdict |
|---|---|---|---|
| [ivanarandac/Books](https://github.com/ivanarandac/Books) | 78 PDFs, 758 MB, a single commit (2018), no license | **9 of the 14 sources**, including 7 faithful to the cited pagination | kept |
| [zhyhy/Awesome-CS-Books-Warehouse](https://github.com/zhyhy/Awesome-CS-Books-Warehouse) | 156 ebooks in Git LFS, 2.56 GB | IDDD (657 p., the exact source of the doc), *Refactoring* 2nd ed., *DDIA*, *GoF* | kept |
| [gmoral/Books](https://github.com/gmoral/Books) | 31 files (22 PDF, 9 EPUB), 340 MB, no license | **Cohn (291 p.) and *SAPI* 4th ed. (460 p.)** — paginations identical to the docs | kept |
| [sdcuike/Clean-Code-Collection-Books](https://github.com/sdcuike/Clean-Code-Collection-Books) | 36 ebooks, 269 MB, no license | Feathers, *Working Effectively with Legacy Code* (458 p., text) and *Designing Software Architectures* (Cervantes & Kazman), the source of ADD | kept |
| [sugarac/JS-Books](https://github.com/sugarac/JS-Books) | 40 ebooks, 233 MB, no license | the same Feathers, identical text, heavier file (6.9 MB vs 3.3) | duplicate |
| [Jessinra/READING-general-programming-books](https://github.com/Jessinra/READING-general-programming-books) | 63 ebooks, 436 MB, no license | the same Feathers in EPUB, plus *Implementation Patterns* (Beck) and *Re-Engineering Legacy Software* | duplicate |
| [GunterMueller](https://github.com/GunterMueller?tab=repositories) | 671 repositories, 55.9 GB — retrocomputing archive (Oberon, Prolog, Wirth compilers) | nothing: its 7 book collections are forks of `ivanarandac` | discarded |
| [wx-chevalier/Awesome-Books-Notes](https://github.com/wx-chevalier/Awesome-Books-Notes) | 101 notes in Chinese, no file | nothing: bibliographic catalog, without files | discarded |

**Four sources do not come from these repositories.** *Continuous Discovery Habits* comes from `MadebyNight/continuous-discovery-habits-zh-cn`, an unofficial Chinese translation that keeps the page markers of the PDF edition; *Jobs to be Done* comes from a PDF retrieved from `pdfcoffee.com`, without a repository; *The Scrum Guide* comes from the official PDF published by the authors in November 2020 under CC BY-SA 4.0; *Impact Mapping* is the Leanpub version of 4 December 2014, provided outside the repository. All four stay outside the git repository, like the others, and their evidentiary regime is declared in the corresponding `00-index.md`.

**Three findings from the source search.**

1. **A book repository is not a source.** Fifteen files out of eighteen correspond exactly to the page count cited by the doc; three differ (Evans's published edition instead of the 2003 manuscript, an offset pagination for *Clean Architecture*, and a Chinese translation for *Continuous Discovery Habits*). Without checking that number, a citation may look right and point to the wrong passage — and a file may be only an excerpt: a 102-page `Building Microservices.pdf` for a book that has 473 is not a source.
2. **Book collections are a small world.** GunterMueller's seven "collections" all have `ivanarandac` as parent. And *Working Effectively with Legacy Code* appears in three independent repositories (sugarac, sdcuike, Jessinra): same text, different bytes, 6.9 MB vs 3.3 MB for the same content. Changing profile does not change the books, and deduplicating requires comparing the extracted text — not the file size.
3. **Notes do not replace books.** The wx-chevalier repository is useful as a bibliography (convention `{year}~{author}~《title》`), not as a source: no pagination, no edition, and notes of uneven quality (72 characters for SRE, 193,000 for DDIA).

**Every book in scope has its source file.** Three candidates remain out of the kit, for lack of a copy:

| Book | Doc concerned | Status |
|---|---|---|
| John Ousterhout, *A Philosophy of Software Design* | `clean-code` / `clean-architecture` | absent from all explored repositories |
| Skelton & Pais, *Team Topologies* | `architecture-practice` (organization) | absent |
| McConnell, *Code Complete* 2nd ed. | none | referenced in the zhyhy LFS repository, **object purged** |

On the other hand, *Site Reliability Engineering* (550 p.), *Enterprise Integration Patterns* (574 p.), *Continuous Delivery* (497 p.), *UML Distilled*, *DDIA*, *Refactoring* 2nd ed., *GoF* and *Designing Software Architectures* are **on the shelf without a distillation folder**: they are candidates, not supply gaps.

**Three accepted gaps**, which block nothing but prevent verifying a citation literally: *DDD* (the published 446-page edition, while the doc cites the 2003 manuscript at 359 pages), *Clean Architecture* (444 pages against 429 cited) and *Continuous Discovery Habits* (unofficial Chinese translation, pages not rechecked against English). In all three cases, reading the file is legitimate; checking a page is not.

## Books to acquire

The kit does not fill a gap by inventing. These books are still missing, in order of usefulness. Each one indicates what it unlocks, not only its subject.

| Priority | Book | Edition | What it unlocks |
|---|---|---|---|
| 1 | *Inspired* | Marty Cagan, 2nd ed., Wiley, 2017 | Definition of the PM role, discovery versus delivery |
| 2 | *The Mom Test* | Rob Fitzpatrick, 2013 | Interview technique; complements Torres without duplicating her |
| 3 | *Lean Analytics* **or** *Good Strategy Bad Strategy* | Croll & Yoskovitz 2013 / Rumelt 2011 | Only one of the two, depending on the gap: measuring a metric, or writing a strategy |
| 4 | *A Philosophy of Software Design* | Ousterhout, 2nd ed. 2021 | Accidental complexity; absent from all explored repositories |
| 5 | *Team Topologies* | Skelton & Pais, 2019 | Team boundaries — organization, not code decision |
| 6 | *Code Complete* | McConnell, 2nd ed. 2004 | ~960 pages, to digest in excerpts |

**Already on the shelf, do not re-download**: *Site Reliability Engineering*, *Enterprise Integration Patterns*, *Continuous Delivery*, *UML Distilled*, *DDIA*, *Refactoring* 2nd ed., *GoF*, *Designing Software Architectures*, *Working Effectively with Legacy Code*. They are waiting for a digest, not a download.

**Do not take**: SAFe, PMBOK and PRINCE2 (organizational frameworks, not decisions); book summaries (no pagination, so no citation possible); PO template collections (they perish with the tool); the three Cagans (*Inspired* is enough for the role).

**Acquisition constraints**, the same for each book: PDF with a **text layer** (not a scan), **known page count**, **edition identical** to the one to be cited. A file of ~100 KB for 300 pages is a decoy — this is the test that revealed the fake 3-page PDF documented in `_refs/README.md`.

## What the kit is not

- **Not a substitute for books.** Digests serve to find a rule, a pattern, a quote again; they do not replace reading.
- **Not a set of recipes.** Skills give decision criteria and review signals, not procedures to follow.
- **Not a quality guarantee.** A skill applied without judgment produces code conforming to the text and bad for the problem.
- **Not a runtime.** The kit provides a graph format and a shape checker (`scripts/graph_check.py`); it executes no node, calls no model and stores no state. The executor, if one is needed, lives in the user's project.

## Adding a book

1. **Extract** the text (PDF → text, pages marked). Keep the source outside the repository.
2. **Cut** into parts of 30 to 40 pages.
3. **Digest** each part: chapter structure, decisive quotes, step-by-step examples, accepted errors and dead ends, English vocabulary kept.
4. **Write** `docs/agent-kit/<book>/00-index.md` (map, pagination, what the book does not give) then the topical files.
5. **Write** one or more skills: hard rules, decision tree, warning signals, review checklist, response format. One skill = one question: if the book covers several, write several.
6. **Check** the traceability of each claim in the skill: `python3 scripts/verify-kit.py` checks the mechanics (paths, index, pagination bounds, frontmatter), not whether the cited page actually supports the rule.
7. **Update** this README and the status table, add a line to `docs/agent-kit/routing.md` for each skill created, then rerun `verify-kit.py` (which refuses an undeclared book, an overly long description or a skill absent from routing) and `build.py --check` after a build.

One book = one increment. Do not open two books in parallel.

## Writing convention

- **Documentation and user-facing texts in French.**
- **File, folder, identifier, code and commit names in English.**
- **Pattern names in UPPERCASE** (AGGREGATE, VALUE OBJECT, BOUNDED CONTEXT) in skills and docs.
- **Pagination always referenced** to the source file used.
- **No invention**: a rule not present in the book is flagged as an interpretation.

## License

Three regimes, because they do not protect the same thing:

| Content | License |
|---|---|
| `scripts/`, `targets/`, `evals/*.py` | [MIT](LICENSE) |
| skills, agents, commands, README, skills map, examples | [CC BY-SA 4.0](LICENSE-docs) |
| `assets/brand/` | Charterlock blueprint brand assets (identity guidelines in [`assets/brand/BRAND-GUIDELINES.md`](assets/brand/BRAND-GUIDELINES.md)) |
| the 21 digests and their quotes | **outside the kit license** — rights retained by their authors and publishers |

The kit license does not cover the digests: they summarize and quote protected books. An adapted text is shared again under CC BY-SA 4.0; a whole digest is not redistributed without checking rights with the publisher.

The kit is provided without warranty, including that a skill applied will produce a good result.
