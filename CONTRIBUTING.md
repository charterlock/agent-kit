# Contributing to Agent kit

This guide is for people maintaining or extending the kit. For what the kit is and how to
use it in a project, read the [README](README.md).

## What the kit contains (full tree)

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
