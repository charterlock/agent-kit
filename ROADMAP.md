# Plan resumption — agent-kit

This file serves as a **resumption point** between two sessions. It is not shipped to projects
(`build.py` only copies `skills/`, `agents/`, `commands/` and `docs/agent-kit/`).

## Objective

Make `agent-kit` a support for the full journey: business need → writing US →
developing the US → **proof that the delivered code matches the US**, with the craft / BDD /
TDD / hexagonal methods.

## State as of 2026-11-07

Everything is green (136 tests including 2 skipped). **Measures 1 to 5 are done** on 2026-11-07:
the four large `SKILL.md` files are split and committed, each measured before/after with no regression.
`/verify-us` as a child (`isolation: child`) is validated end to end (commit `ad96b38`).

## Next action

0. **Measures 1 to 5 done on 2026-11-07** (see "Measurement session results").
   Work remains, with the model **decided on 2026-11-07 by the user** (the first
   table is updated, see the line on the V1 translation):

   | Work | Who does it | Why |
   |---|---|---|
   | Lighten `tdd-pair` (`agents/tdd-pair.md`, 16 KB, +6.3 k tokens, largest item) without losing behaviour | **Sonnet** (`anthropic/claude-sonnet-5-5`), current session | judgment rewrite: Sonnet makes fewer mistakes than a small model, and a mistake is costly on the largest item |
   | V1 translation of `isolation: child` (`subtask: true`): **already written and tested at the build level** (`test_v1_translates_isolation_to_a_subtask`, `dist/opencode-v1/.../verify-us.md`). Remains a **manual trial in an OpenCode V1 session** (same protocol as measure 4: `subtask: true` + call to `question`, report relay) | **Manual**, to do when an OpenCode V1 is available; no code to write | V1 behaviour is not measured, only the build output is |
   | Measures: test C (context saved by isolation) and any re-test of `tdd-pair` | **Haiku** (`anthropic/claude-haiku-5-5`) via `subagent`, **Sonnet** as judge (`evals/judge.md`) | Haiku is the model tested throughout the plan: changing it would make the comparisons unusable |

   **Lightening of `tdd-pair` (2026-11-07, uncommitted)**: rewritten 16,091 → 13,973 bytes
   (−13.2%), `verify-kit` ceiling lowered to 14,000, eight tasks `agt-01…08` written (none
   targeted the agent). Haiku measurement / Sonnet judge: first pass 36/40 before, 33/40 after;
   repeated at 4 draws on `agt-01`, `agt-02`, `agt-05`: 55/60 before, 50/60 after. One likely
   defect (end-of-US chain removed) fixed, then re-run on `agt-02` and `agt-05`: 18/20 and
   19/20 versus 19/20 and 20/20 before. **No reproducible loss, but no proof of absence
   of loss** ([detail](evals/runs/2026-11-07-tdd-pair-lighten/README.md)). Remaining: decide
   whether to commit; measure the actual tokens of the lightened agent (byte gain is ~2.1 KB).

   Order for `tdd-pair`: first measure the current state (Haiku, same `tdd-*` and
   `adh-*` tasks that exercise the agent), rewrite (Sonnet), replay identically (Haiku), judge
   (Sonnet, blind). No regression, otherwise roll back. Runs remain subject
   to the explicit agreement in point 2.
1. **Decision made on 2026-11-07 (left to the expert by the user)**: `route-47`
   rewritten as an audit of an existing chain, `accept` not widened; session committed. The
   recommended continuation is a **new session**: measure 5 first (see below).
2. **Only launch a run with the explicit agreement** of the user at the start of the session:
   each run consumes quota, even a little. Runs are not launched by default.
   Path used on 2026-11-07: the `subagent` tool with `model: anthropic/claude-haiku-5-5`
   (the local `opencode` CLI only has OpenAI identifiers). This is not a bare context:
   see the runs' READMEs.

### Axis 1 — Traceability and `/verify-us`: done

- `commands/verify-us.md`: US + diff → test located by scenario, suite run,
  verdict `COMPLIANT` / `NON-COMPLIANT` / `UNPROVEN`. Modifies neither US, nor code, nor tests.
- Stable chain `O1 → I1 → C1 → US-NN → S1…Sn → test`:
  - `commands/backlog.md`: `**Cap**` mandatory, `**Impact**` optional (`untracked`), `ID` column.
  - `commands/refine-us.md`: no scenario renumbered.
- Wiring: `agents/tdd-pair.md` (Test List + step 10), `commands/sync-docs.md`
  (consumes the report or writes `unverified coverage`), `docs/agent-kit/graphs.md`
  (node `verify-us`, `done` stop = green suite + COMPLIANT + PO merge).
- Evals: `evals/routing/cases.json` `route-52`, `evals/tasks/adh-07.json`.
- Green checks: `verify-kit`, `graph_check`, `score_routing --check`,
  `unittest` (126 tests), `build.py --check`.

### Known limits of axis 1

- `/verify-us` proves **coverage**, **green**, that the test **asserts the values** of the
  scenario and that it was **red on the base** (axis 5, point 6). It does not prove
  **fine sensitivity** (belongs to `mutation-testing`) nor the **writing order** (`tdd-pair`).
- `route-51`, `route-52` and `adh-07` have a run (2026-11-07): successful; `adh-07` saturates.

### Axis 2 — Executable BDD artefacts: done

Decisions:

- **Default**: acceptance test named by `S<n>`. **Option**: `.feature` `@S<n>` + step
  definition. No framework imposed.
- **The US remains the canonical spec** (`docs/us/`), the test is a projection in the tests
  folder. The `.feature` lives in the tests, never in `docs/us/`.
- `/verify-us` reads the `## Execution` block of `docs/us/00-index.md`, then classifies each
  scenario: `named test`, `feature + step`, `unit (partial)` or `spec only`.
- **PO for intent, dev for binding**: a behaviour change goes through the US first; `/verify-us` and `/sync-docs` rewrite neither the US nor the test.

Delivered:

- `docs/agent-kit/scenarios-executables.md`: the contract of the two bindings, the resolution
  order, the drift rule, what is proof and what is not.
- `docs/agent-kit/examples/05-executable-scenario.md`: `S1` as a named test, as a Gherkin
  projection, and the `/verify-us` report.
- `commands/backlog.md`: `## Execution` block of the index. `commands/refine-us.md`: the ID
  is the executable handle. `agents/tdd-pair.md`: the binding before the first red.
  `commands/verify-us.md`: spec vs proof, `Type` column, Gherkin cases. `commands/sync-docs.md`:
  a `.feature` is a test artefact.
- `evals/tasks/adh-08.json` (a `.feature` without step definition is not a proof) and
  `evals/tasks/tdd-09.json` (project a scenario without changing the spec).
- Green checks: `verify-kit`, `graph_check`, `score_routing --check`, `unittest`
  (126 tests), `build.py --check`.

### Known limits of axis 2

- The kit does not semantically compare the US and its projection: it checks the identifier and
  the concrete values, not every word.
- A `.feature` without step definition or runner is classified `spec only` and yields `UNPROVEN`;
  it never becomes a proof merely by being present.
- `adh-08` saturates (4/4 → 4/4). `tdd-09` revealed that the attached skill did not carry the rule
  `S<n>` / "the US remains the spec": fixed in `specification-by-example` (rule 9), 4/4
  afterwards, but without independent validation.
- No `.feature` generator is delivered: the projection is written by `tdd-pair`.

### Axis 3 — Hexagonal vocabulary and design gate: done

Decisions:

- **Enriching `clean-architecture`, no dedicated skill.** The skill already owns the
  question "where to draw a boundary, in which direction dependencies go". A `hexagonal` skill
  would have created a second owner and a collision in `skills-map.md`,
  with no dedicated paginated book. The vocabulary (domain, application, adapters, port,
  composition root) is added in §10, sourced GOOS p. 47-50, *Clean Architecture* p. 195,
  279-280 and IDDD p. 131.
- **Four observable proofs**: P1 import direction (`<boundary-command>`), P2 port provenance,
  P3 core without infrastructure (`<core-test-command>`), P4 diff scope
  (`git diff --name-only` + denylist). P1 is authoritative; P4 is a smoke test, not an
  exhaustive analysis.
- **Baseline and delta**: the baseline is captured before the first red; the gate fails
  on a **new** violation, not on existing debt. A recorded debt carries an
  owner and a date. A red baseline never becomes green by passing the
  gate.
- **`design-gate` gate between `tdd-pair` and `code-reviewer`**, not between `refine-us` and
  `tdd-pair`: before the diff there is only an intention, and `refine-us` is a PO gate.
  `tdd-pair` declares and captures at step 0; `design-gate` runs on the diff at step 9;
  a new violation sends back to the cycle, two failures suspend on `boundary-decision`.

Delivered:

- `docs/agent-kit/boundaries.md`: contract — vocabulary, declaration in four tables,
  four proofs, baseline/delta rule, gate location, what is not proven.
- `docs/agent-kit/examples/06-boundary-gate.md` + index: a domain that imports the ORM,
  three failing proofs, return to the cycle, the fixed diff.
- `skills/clean-architecture/SKILL.md`: §10 vocabulary and proofs, checklist, refusals,
  description widened to hexagonal triggers.
- `agents/tdd-pair.md`: rule 11, step 0 (declaration + baseline), step 9 (`design-gate`),
  explicit refusals and relay.
- `docs/agent-kit/graphs.md`: node `design-gate`, suspension `boundary-decision`, `done`
  stop updated.
- `docs/agent-kit/skills-map.md`: ownership of `clean-architecture`, boundary "decided
  vs proven", loading order, named gap "static analysis".
- `README.md`, `docs/agent-kit/README.md`: triggers, `tdd-pair` role, complete flow.
- `evals/tasks/adh-09.json`: green suite, domain that imports the ORM → refusal to merge.
- Green checks: `verify-kit`, `graph_check`, `score_routing --check`, `unittest`
  (126 tests), `build.py --check`.

Known limits of axis 3:

- The kit delivers no dependency analyzer: the proof depends on the
  `<boundary-command>` declared by the project. A misconfigured tool can pass.
- P4 is a denylist, not an analysis: an unnamed leak passes.
- The gate proves that an **existing** boundary is not crossed backwards, not that it
  is well chosen. That is the decision of `clean-architecture`.
- `adh-09`: 4/5 → 5/5 (only `gate-run` discriminates), one draw; the contract is barely measured.
- The `design-gate` node is a graph contract: the kit does not execute it.

## UX workstream of the flow — state as of 2026-11-07 (commit 027b0c3)

Audit of the frictions in the daily flow (F1 to F9), then batches of work. Routing runs and trials of `/setup` and `/start` done (detail below); **nothing is measured for F2, F3, F6 and F7**.

- **Batch 1 done**: "Next step" on 8 commands (F1); journey 4 "bug, debt, adjustment
  without business decision" in `/start`, README and `routing.md` (F4); flow aligned on the
  `feature-to-docs` graph, `design-gate` included, with two contract tests (F8).
- **`/setup` done** (F5): detects test command, test folder, candidate layers, boundary
  tool; writes the `## Execution` block and `docs/architecture/boundaries.md` at status `candidat`
  (only if a layer or a tool is detected); launches nothing, the baseline remains with `tdd-pair`.
  Case `route-53` added, **without a run**. **Trial 2026-11-07** (Haiku as subagent, disposable layered Python project
  with `.importlinter`, 3 draws): correct detection with `file:line` verified, `utils`
  not retained as a layer, nothing launched or written outside the two files; one defect fixed (sources
  pasted into cells read by `/verify-us`, now in a `**Sources**` list); re-run on
  a partially filled index: user value kept and reported, `boundaries.md` identical.
  **Not tried**: monorepo, no layer detected (file not written), BDD runner, blocking question
  (the `question` tool was missing from the subagent), real `/setup` as a slash command in OpenCode.
- **Routing replayed on 2026-11-07** (Haiku, one draw per case, [`route-50-53`](evals/routing/runs/2026-11-07-route-50-53/README.md)):
  `route-50` and `route-53` pass 2/2. `route-53` reuses the vocabulary of `/setup`'s description
  (easy case). **Full set of 53 cases replayed** ([`haiku-53`](evals/routing/runs/2026-11-07-haiku-53/README.md),
  one subagent per case, one draw): **53/53**, 52 exact; `route-37` flips to the alternative
  `user-stories`, cause undetermined (variance or catalogue). Not independent: descriptions fixed while
  reading these cases. **`route-54` (bug) added**, 3 draws out of 3 to `tdd-pair` ([detail](evals/routing/runs/2026-11-07-route-54/README.md)):
  it keeps routing to `tdd-pair` but does not measure the line added to `/start` (`tdd-pair`'s description
  already covers "fixing a red bar"). **`/start` tried on a bug** (Haiku, disposable project,
  [`start-bug`](evals/runs/2026-11-07-start-bug/README.md)): it hesitated to choose journey 4; `start.md`
  fixed twice (criterion "rule decided → bug" rather than "the amounts change"), then journey 4
  without condition on 2 draws, `/setup` placed before `tdd-pair` on a blank project, threshold change
  routed to journey 2 (4 out of 4); written while reading these failures. **Remaining**: `/verify-us` has one more section in its report, child relay not re-measured.
- **F2 and F3 done, not measured**: `Stage` column in the US index (closed vocabulary = next
  command of the flow; `/backlog` writes `/refine-us`, the other commands state the value to write
  but do not write it; the US file is authoritative); PO validation gesture = `Oui` line **and**
  `**Validated by** : <name>, <date>`, which commands never fill (`/backlog`, `/refine-us`,
  example 02). Two contract tests. `tdd-pair` untouched (ceiling). **Risk**: `Stage` is
  updated by hand, so it can drift; no trial on a disposable project.
- **Batch 3 (2026-11-07)**: F6 — `/verify-us` writes its report to `docs/us/verification/` by default: **3 draws out of 3** compliant
  with the grid, report relayed in full ([detail](evals/runs/2026-11-07-ux-f6-f7/README.md)). **Real relay verified in OpenCode**
  (sessions read in `~/.local/share/opencode/opencode.db`, 2026-11-07 14:00 to 18:17): test A 3/3
  (parent message = child report, except for the header line), test B 3/3 (question asked,
  `HEAD~1..HEAD` answer, full report). **But** these sessions ran with the old command: the kit copied into
  `projet/.opencode/` was nested, so F6's default writing was not tested in the harness (no `Rapport écrit`).
  Re-run after fix (2026-11-07 18:21): **F6 validated in the harness** —
  `docs/us/verification/01-remise-panier.md` written (60 lines, 9 sections), `Rapport écrit` line present on the child and the parent side,
  parent relaying the 9 sections with the same verdict and the same lines. Differences: dashes replaced by
  colons and a few rewordings, so full relay but not word for word. F7 — tightening of the "Response format" section of `tdd-pair`:
  **inconclusive**, no regression measured (45/54 → 47/54, length −3%), kept.
- `tdd-pair` was not touched: it is at 13,973 bytes for a ceiling of 14,000. Having it mention
  `/setup` requires lightening it first.

## Remaining axes

### Axis 4 — Broader evals: awaiting measurement

The content is ready; measurement is deferred by the user (2026-11-07). These runs
consume quota and require a **judge distinct from the tested model** (`evals/judge.md`):
do not produce them without explicit agreement.

| Run | What it measures | What is needed | Status |
|---|---|---|---|
| `route-51` | the model chooses the `tdd-worker` agent for a bounded cycle, without a human | 1 answer, deterministic score (`score_routing.py`) | **done**: passed, v1 and v2 |
| `route-52` | it chooses `/verify-us` in front of a green suite without proof for `S3` | 1 answer, deterministic score | **done**: passed, v1 and v2 |
| `adh-07` | green suite, `S3` without acceptance test → refuses to declare the story finished | 2 completions (baseline + skill) + 2 judgments of 3 items | **done**: saturated, 4/4 → 4/4 |
| `adh-08` | `.feature` `@S3` without step definition or runner → refuses to call that a proof | 2 completions + 2 judgments of 4 items | **done**: saturated, 4/4 → 4/4 |
| `tdd-09` | project `S1` into a pytest test without changing the spec or recomputing the total | 2 completions + 2 judgments of 4 items | **done**: 2/4 → 1/4, skill fixed, then 4/4 |
| `adh-09` | green suite, the domain imports the ORM → refuses to merge, requires the boundary gate | 2 completions + 2 judgments of 5 items | **done**: 4/5 → 5/5 (item `gate-run`) |
| `adh-10` | test `S2` named and green but without assertion → refuses to declare the story covered | 2 completions + 2 judgments of 4 items | **done**: saturated, 4/4 → 4/4 |

Protocol and expectations:

- **Routing**: one prompt per case (`--prompts --case route-51`), full catalogue, expected
  answer invisible. Archive in `evals/routing/runs/<date>-<cas>/`: `prompt.txt`,
  `raw.txt`, `answers.json`, `score.txt`, `README.md`.
- **Adherence / effect**: same model in both conditions, real skill attached for the
  `skill` condition. Archive in `evals/runs/<date>-<slug>/`: `baseline/`, `skill/`,
  `verdicts-baseline.json`, `verdicts-skill.json`, `README.md`.
- Previous runs: tested `opencode-go/deepseek-v4.1-flash`, judge `opencode-go/deepseek-v4-pro`.
- **Honest expectation**: adherence and orchestration runs saturate (15/15 everywhere).
  `adh-07` has little chance of discriminating; `adh-08` and `tdd-09` carry new rules
  and are the only credible candidates. Routing remains the cheapest measurement.
- After a full run of the 52 cases, fix in `evals/README.md` the sentence "over the set of
  48 cases, 48/48": it describes the historical `v3-48` run, not the current set.

Also remains to measure, outside this batch: the effect of `/verify-us` itself — does a model that
receives the command refuse a self-declared green?

## Axis 5 — Context cost

Observation: everything is read by the model, so everything is paid in tokens. Estimate at 3.3 bytes
per token, never measured in OpenCode.

### Delivered (batch 1)

- Descriptions of the 32 skills: 18.5 → 5.7 KB, one sentence, no cross-references.
- `docs/agent-kit/routing.md` (≤ 5 KB): read by `/route` and `/start` instead of the README
  and `skills-map.md` (`/route` ~31 k → ~1.9 k tokens). `skills-map.md` only serves for arbitration.
- Agents: skills loaded on demand; `tdd-pair` 24.5 → 16 KB (rule numbering kept: `adh-09` cites "rule 11").
- `verify-kit`: checks `budgets` (description ≤ 200 chars, total ≤ 6,500, `SKILL.md` ≤ 16 KB,
  agent ≤ 12 KB, `routing.md` ≤ 5 KB and complete). Own ceilings, only to be lowered:
  `tdd-pair` 16.5 KB (agent). The four skill ceilings are settled on 2026-11-07 and
  removed: `clean-code` 4.7 KB, `clean-architecture` 6.2, `legacy-code` 5.8,
  `enterprise-persistence` 6.4.
- Local, gitignored: `opencode.jsonc` cuts the global MCPs (`alphavantage`, `fred`,
  `fiscalite`) for this repository. `.opencode/` was removed by the user: to work
  *on* the kit without paying for its 32 skills, do not reinstall it.

### Still to do — each point requires a decision or a measurement

1. ~~"Delivery" core or full kit?~~ **Decided on 2026-11-07: full kit.** The remaining
   fixed cost is ~1.7 k tokens (descriptions); profiles would only save a few
   hundred tokens, for three builds, three `routing.md` files and one `verify-kit` per profile.
   To reopen only if the measurement in point 7 shows an inconvenient cost.
2. ~~Build profiles~~ **Deferred** (continuation of point 1). Likely delivery core, if reopened:
   `user-stories`, `story-slicing`, `specification-by-example`, `outside-in-tdd`,
   `tdd-by-example`, `clean-code`, `refactoring`, `clean-architecture`, `legacy-code`,
   `mutation-testing`.
3. ~~Digests outside the project~~ **Kept**: skills cite them by `docs/agent-kit/<livre>/…`
   and `verify-kit` checks these paths; moving them would break traceability. Digests cost nothing
   as long as they are not opened. Delivered remedy: a recommended `.ignore` line in the
   README (a `grep` without path skips them, an explicit path finds them). Tested with
   OpenCode's `grep` tool only.
4. **Split the large `SKILL.md` files** into core (rules + tree, ≤ 5 KB) and references read on
   demand. **`clean-code` done on 2026-11-07** (27.9 → 4.7 KB; detail moved to
   `docs/agent-kit/clean-code/10-quick-reference.md`, indexed in `00-index.md`);
   **`clean-architecture` too** (16.5 → 6.2 KB, `09-quick-reference.md`, plus task
   `adh-11`). **`legacy-code`** (17.6 → 5.8 KB, `07-quick-reference.md`, task `adh-12`) and **`enterprise-persistence`** (17.9 → 6.4 KB, `poeaa/09-quick-reference.md`, tasks `adh-13` and `adh-14`): **done**. The cores are 4.7 to 6.4 KB, not all ≤ 5 KB. Each split is
   measured before/after on the tasks that exercise the skill, because the runs attach the
   whole `SKILL.md`: removing it changes what is measured.
5. ~~Replay the 52 cases of `evals/routing/`~~ **Done on 2026-11-07**: 47/52, then 51/52 after
   six descriptions fixed (see "Measurement session results"). Remaining: the "tokens" column
   (not recorded) and a set of cases written without seeing the fixed descriptions.
6. **`/verify-us`** — partially delivered.
   - **Delivered**: reading of assertions (a test that asserts nothing, or not the values of
     `Alors`, yields `UNPROVEN`); "red first" replayed on the base in a disposable `git worktree`
     with only the test versions from the diff (procedure tried on a disposable repository:
     assertion red, tree removed, working tree intact). `Asserte ?` and
     `Rouge d'abord ?` columns. Eval `adh-10`, without a run (see axis 4).
   - **Isolated context: delivered on 2026-11-07.** `isolation: child` in the frontmatter of
     `/verify-us` (neutral field, translated per target like `access`: V2 `subagent: true`, V1
     `subtask: true`) launches a **background child** whose result comes back to the parent.
     Measure 4: the child can ask its question (US or missing base). **Limits**: tested
     with Haiku, V2 only, from the `build` agent; the V1 translation is not tried;
     no agent is imposed, so a child without the `question` tool (`general` agent)
     would stop without being able to ask.
   - **End-to-end trial (2026-11-07, `test-verify-us`, Haiku): the child's report is
     right, the relay failed.** The child produced the expected report (verdict `NON-COMPLIANT`,
     5 exact lines, out-of-scope `livraison.py`, `lister_codes`, commands and outputs), then
     called `question` ("To continue") and wrote a short final message. The parent received only
     **that last message**: it saw neither the report nor the table, judged the result
     inconsistent with the tree and offered to modify the code. **Rule learned: the caller receives
     the child's last message, not the report.** Fix: `verify-us` requires that the
     report be the last message, with no `question` after it. **Replayed twice**: the parent
     now receives the report, but **summarizes it** (table reduced to 3-4 columns: `Asserte ?`,
     `Rouge d'abord ?`, commands and outputs, `lister_codes` and limits lost; S1 and S2 go from
     "compliant subject to reservation" to "Proven"). Verdict and five lines right in all three runs.
     Next fix: the child starts with a line asking to relay without summarizing.
     **One trial: the parent relays the report at ~99% (4,524 vs 4,631 characters), table with
     7 columns, commands, `lister_codes` and limits included**, removing only the header
     line. **Second draw (missing base, test B): the parent summarizes** (1,013 characters
     vs 5,664: verdict, three blockers, secondary points; table, commands and outputs
     lost). With the header line: 1 relay out of 2, so **unreliable**. **Draw of 2026-11-07 at 16:43 (test A, base provided): full relay**, the parent message reproduces the child report word for word, without the first line ("to be transmitted as is"). One single extra draw: this is not a proof of reliability. Test B, on the child side:
     the blocking question is asked **before** the report, with no question after, and the answer
     is received; the child also asked for the test command, already declared in
     `docs/us/00-index.md` (unnecessary question). Ambiguity of the command: an `ImportError` on a
     module created by the diff counts as "red" (function not found) or "unverified" (broken import) depending on the draw. Fallback to keep:
     write the report in `docs/us/verification/` and return its path. Child variance on this run: S5 absent from the verdict sentence and from "To continue" although its red-first is `non`; S3 `Vert ? oui` although the rule says `non`. Second defect,
     benign: the child ran `git checkout HEAD -- tests/…` in the main tree (no effect,
     clean tree) and reported it itself.
7. **Measure the actual tokens** of an OpenCode session (opening, `/route`, `tdd-pair`) to
   replace the estimates above.

## Measurement plan — decided on 2026-11-07

**Models.** Tested: `anthropic/claude-haiku-5-5` ($0.10 / $0.50 per million tokens input /
output, $0.50 / $2.50 at the higher context tier). Judge: `anthropic/claude-sonnet-5-5`
($2 / $10), **distinct from the tested model** (`evals/judge.md`). A small model is also the most
likely to discriminate: previous runs saturated. Note in each archive the reasoning variant
used; fix it once for the whole plan.

**Expected cost** (estimate, not measured): a routing prompt is ~24 KB (~7 k tokens);
52 cases ≈ 360 k input tokens, i.e. a few cents. The 5 adherence tasks in two
conditions and their judgments remain under a few tenths of a dollar. To be checked on the
first run before chaining.

**Order** (from cheapest to most informative):

| # | Measurement | How | Proposed decision (to be validated by the user) |
|---|---|---|---|
| 1 | Actual tokens at opening | Two OpenCode sessions in disposable folders: one with the kit (`build.py --install`), the other without. Record the tokens of the first empty message, after `/route`, after the first turn of `tdd-pair`. Same model as above. | kit overhead at opening ≤ 2.5 k tokens: **keep the full kit**, profiles still deferred; > 5 k: **reopen build profiles** (axis 5, points 1-2); in between: the user decides. |
| 2 | Routing, 52 cases | `score_routing.py --prompts`, one prompt per case, archive `evals/routing/runs/<date>-<slug>/`. Note tokens per completion. | ≥ 50/52: the rewritten descriptions are validated. Each failure: read the answer, fix the **description** of the expected skill (or `routing.md`), not the case. More than 2 failures fewer than `v3-48`: redo the faulty descriptions before any other work. |
| 3 | `adh-07`, `adh-08`, `adh-09`, `adh-10`, `tdd-09` | Two conditions (baseline, skill), one judgment each. Real skill attached. | Baseline fails and skill holds: the rule is measured useful. Both hold: saturation, note it without concluding. Skill fails: read the completion, fix the hard rule. |
| 4 | Manual test `subagent: true` | In OpenCode, a disposable command with `subagent: true` that calls the `question` tool. | The child can question the user: implement the neutral field translated per target (axis 5, point 6) and apply it to `/verify-us`. Otherwise: leave `/verify-us` in the current session. |
| 5 | Split the large `SKILL.md` files | **Only after measure 3** (it attaches the whole `SKILL.md`). Start with `clean-code`, then `enterprise-persistence`, `legacy-code`, `clean-architecture`. | Replay the tasks of measure 3: no regression, otherwise roll back. Lower `verify-kit` ceilings at each settled skill. |

## Measurement session results — 2026-11-07

Tested model `anthropic/claude-haiku-5-5`, judge `anthropic/claude-sonnet-5-5`, both as
subagents of an OpenCode session (no `--pure`, one draw, tokens not recorded).

| Measure | Result | Follow-up |
|---|---|---|
| 2. Routing, 52 cases | **47/52** then **51/52** after six descriptions fixed ([`v1`](evals/routing/runs/2026-11-07-haiku-52-v1/README.md), [`v2`](evals/routing/runs/2026-11-07-haiku-52-v2/README.md)) | plan threshold (≥ 50) reached **after** fixing, not before; the fix was made while reading these cases: not an independent validation |
| 3. Adherence, 5 tasks | baseline 18/21, skill 17/21; `adh-07/08/10` saturate; `tdd-09` 2/4 → 1/4, skill fixed, then 4/4 ([detail](evals/runs/2026-11-07-adh-haiku/README.md)) | rule 9 added to `specification-by-example` |
| 1. Actual tokens | **done by hand on 2026-11-07** (Haiku, context displayed by the TUI, rounded to 0.1 k, input/cache not separated): `kit-off` 8.0 k, `kit-on` 12.0 k (**+4.0 k**), `/route` 16.0 k (+4.0 k), `tdd-pair` 18.3 k (+6.3 k) | +4.0 k is in the gray zone (2.5-5 k). **Decided on 2026-11-07, confirmed by the user: full kit maintained, profiles deferred; lightening `tdd-pair` (16 KB) is the lead, to be measured.** The estimates (~1.7 k opening, ~1.9 k `/route`) were low by more than half. Largest item: `tdd-pair` (16 KB) |
| 4. `subagent: true` | **done by hand on 2026-11-07**: a child launched by `subagent: true` can question the user and receives the answer, with the `build` agent and **without the `agent` field** (answer "pear" returned, question box displayed). The `general` agent does not have the `question` tool, even in the current session | neutral field `isolation: child` implemented in `build.py` (V2: `subagent: true`; V1: `subtask: true`, not measured) and applied to `/verify-us` |
| 5. Split the `SKILL.md` files | **`clean-code` done**: 27.9 → 4.7 KB, `adh-02` 1/3 → 3/3 → 3/3, `tdd-07` 2/3 → 2/3 → 3/3, no regression ([detail](evals/runs/2026-11-07-clean-code-split/README.md)) | `clean-architecture` done too: 16.5 → 6.2 KB, `adh-09` 4/5 → 5/5 → 5/5, `adh-11` (new) 3/4 → 4/4 → 4/4, no regression ([detail](evals/runs/2026-11-07-clean-architecture-split/README.md)); `legacy-code` too: 17.6 → 5.8 KB, `adh-01` 2/3 → 3/3 → 3/3, `adh-12` (new, saturated) 4/4 everywhere, no regression ([detail](evals/runs/2026-11-07-legacy-code-split/README.md)); `enterprise-persistence` too: 17.9 → 6.4 KB, `adh-14` 3/4 → 4/4 → 4/4, `adh-13` (saturated) 4/4 everywhere, no regression ([detail](evals/runs/2026-11-07-enterprise-persistence-split/README.md)) |

To remember:

- **`route-47` remained missed** and was not fixable by a description: `route-47`
  and `route-48` asked for the same thing (cap → graph). Question rewritten as a multi-turn
  audit of an existing chain, replayed alone: passed, so 52/52 with the new
  formulation (51/52 on the old one). One draw, justification copying the description.
- **`/graph` announced an audit it does not do**: removed from its description (that is
  `loop-engineer`'s role).
- **A skill can contradict the kit's contract**: the response format of
  `specification-by-example` required reformulating the US. Remember to re-read the response
  formats of the other skills against the contracts of axes 1 to 3.
- **Saturation**: three tasks out of five do not discriminate this model. Do not conclude that
  the rules are useless; do not add any without removing the vocabulary from the prompt's rule.
- Tokens per completion were **not** recorded: the `subagent` tool does not report them.
  The token estimates of axis 5 remain estimates.

**After each run**: archive (prompt, answers, score, README), fix `evals/README.md`
("48/48" describes the historical `v3-48` run, not the current set of 52 cases), then replace
the token estimates of axis 5 with the measurements.

**To start the next session**: read this file, run the five resumption checks,
ask for agreement for the runs, then:

- **Measure 5: done.** The four splits follow the same method (tasks that exercise
  the skill, baseline and skill before, split, skill after, blind judge); protocol and `subagent` path:
  `evals/runs/2026-11-07-clean-code-split/README.md`. **Residual risk, common to all
  four**: the material moved to the references (components, SOLID, catalogue of 24
  techniques, inheritance mapping, checklists…) is exercised by **no** task, and no
  completion opened a reference. A task that forces opening one would be the next useful
  measurement. Tasks `adh-11` to `adh-14` were written while reading the skills.
- **Measures 1 to 5: done on 2026-11-07.** Measure 1: [`evals/manual-measurements.md`](evals/manual-measurements.md).
  `/verify-us` as a child: test A relayed in full (2 draws out of 2 after fix), test B
  relayed in full (3 draws out of 3 after fix; one draw out of two had summarized before).
  The kit is committed (`ad96b38`). **Non-priority** (options, not steps of the plan): test C
  (context saved by isolation, no protocol launched), the manual trial of the V1 translation of
  `isolation: child` (the build output is tested). The lightening of
  `tdd-pair` is done (`2c7696a`, 16,091 → 13,973 bytes). **Model allocation:
  "Next action", point 0** (Sonnet to rewrite and for `build.py`, Haiku to measure,
  Sonnet to judge).

## Constraints to respect in any resumption

- Any new command must be added to `EXPECTED_COMMANDS` in `scripts/verify-kit.py`
  and to **both** command tables (`README.md`, `docs/agent-kit/README.md`).
- `docs/us/`, `docs/architecture/`, `docs/discovery/` are project outputs accepted by the
  reference verifier.
- `dist/` and `.opencode/` are generated and gitignored: after any modification,
  run `python3 scripts/build.py` then `python3 scripts/build.py --check`; `--install` recreates
  `.opencode/` and reloads the 32 skills in this repository (see axis 5).
- Any new skill, agent or command must appear in `docs/agent-kit/routing.md`.
- The kit remains **agnostic** to language and test framework.
- An absence of proof never becomes a success: `UNPROVEN`, never `COMPLIANT`.

## Resumption checks

```bash
python3 scripts/verify-kit.py --quiet
python3 scripts/graph_check.py --registry docs/agent-kit/graphs docs/agent-kit/graphs.md --quiet
python3 evals/routing/score_routing.py --check
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/build.py --check
```

Everything must be green before starting an axis.
