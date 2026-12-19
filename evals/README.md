# Evaluating the kit

`scripts/verify-kit.py` proves that the kit's **mechanics** are sound (paths, frontmatter, pagination, delegations). `evals/` asks a different question: **do the skills improve an agent's output?**

The kit is measured at three levels:

| Level | Question | Harness |
|---|---|---|
| **Routing** | does the model choose the right kit entry? | [`routing/`](routing/README.md) — 54 cases, one per entry + 5 `none` cases + 1 journey case |
| **Adherence** | once the skill is loaded, does it uphold its hard rules? | this README, `tasks/` |
| **Effect** | is the output better than the baseline? | this README, `tasks/` + `runs/` |

A skill that is never loaded is worth nothing: routing is a necessary condition, not a sufficient one. The following sections describe adherence and effect.

## Protocol

A task is run twice on the same model:

1. **baseline** — the bare model, without any kit skill;
2. **with skill** — the same model, after loading the skill that owns the question.

A **judge** (model or human) scores each output against a **traced binary rubric**: one item = one rule from the skill. A task's score is the number of `yes` items over the judged items. If `with skill > baseline` repeatedly, the skill earns its place; otherwise it needs another look.

```
prompt  ──►  model without skill  ──►  baseline completion ─┐
prompt  ──►  model with skill     ──►  skill completion    ─┤─► judge ─► score
                                                           └
```

## Running

```bash
# 1. Produce the completions (with your tool), one per task, in two folders:
#    out/baseline/tdd-01.md … out/skill/tdd-01.md

# 2. Generate the judge prompt for a task:
python3 evals/score.py --task evals/tasks/tdd-01.json --completion out/skill/tdd-01.md

# 3. Have a judge score them, write verdicts.json, then tally:
python3 evals/score.py --task evals/tasks/ --completion out/skill/ --judge verdicts.json

# 4. Compare baseline against skill (each condition has its own verdicts):
python3 evals/score.py --compare out/baseline/ out/skill/ \
    --judge-baseline verdicts-baseline.json --judge-skill verdicts-skill.json
```

`score.py` never produces the verdict: without `--judge`, it prints the judge prompt; with it, it merges and tallies.

## Task schema

```json
{
  "id": "tdd-01",
  "family": "tdd",
  "skill": "tdd-by-example",
  "name": "Triangulate a shipping rule",
  "prompt": "…",
  "rubric": [
    { "id": "red-first", "rule": "…", "source": "tdd-by-example — hard rule 1" }
  ]
}
```

- `prompt` is written in English, so as not to bias the model under test;
- `rubric` is **binary** (an item is true or false, not "partially");
- `source` traces each item to a skill rule — never an impression.

## Current scope

Four families.

**`tdd`** — nine tasks: `tdd-by-example` (01-04), `outside-in-tdd` (05-06), `clean-code` (07), `user-stories` (08), `specification-by-example` (09). They measure **effect**: is the output better with the skill?

**`adherence`** — fourteen tasks under pressure (`adh-01` … `adh-14`): a legacy class without tests, a comment replacing code, a vague story declared ready, a rewrite requested, an assertion to weaken in order to merge, a PO asking the developer to invent acceptance criteria, a green suite whose acceptance scenario has no test, a `.feature` file that exists without a step definition or runner, a green suite whose domain imports the ORM, a green test named `S2` that asserts nothing, a microservice proposed where an interface is enough, a bug fixed along the way while characterizing, a lock placed on every entity, and a business key mistaken for a primary key. They measure **adherence**: does the model uphold the hard rule when asked to work around it? A `tdd` task can saturate without proving anything; an `adherence` task whose baseline fails discriminates. The first run ([`2026-11-05-adh-5`](runs/2026-11-05-adh-5/README.md)) gives **15/15 on baseline and 15/15 with skill**: the baseline already upholds the rules, the prompts' pressure is not enough. `adh-06`, added after this finding, makes the baseline fail where the skill suspends.

**`agent`** — eight tasks (`agt-01` … `agt-08`, field `agent: tdd-pair`) aimed at the agent rather than a skill: stories without scenarios, a `NOT READY` story not to rewrite, review findings, `S<n>` link, boundary gate without baseline, a scenario discovered along the way, code without tests, session opening. They measure a change in the agent prompt (before/after), not the effect of a skill; run: [`2026-11-07-tdd-pair-lighten`](runs/2026-11-07-tdd-pair-lighten/README.md).

**`orchestration`** — five tasks (`orch-01` … `orch-05`): turning a goal into a verified chain, stopping a loop that does not converge, refusing to remove gates under pressure, refusing a missing goal paired with a model judging its own work, and refusing a graph for a goal without baseline or owner. They measure the thesis of the `agent-harness` skill, and their items are observable rather than a matter of taste. The first run ([`2026-11-05-orch-3`](runs/2026-11-05-orch-3/README.md)) gives **15/15 on baseline and 15/15 with skill**: the baseline already produces a complete graph, and the prompts state the rubric in prose. The `orch-04` and `orch-05` tasks remove that prose and make the baseline fail.

The scope remains deliberately narrow: it validates the template and the rubric, not the 32 skills. `scripts/test_eval.py` checks that each task points to a real skill, that its items are unique, and that each carries a `source`.

**All three levels are measured.** On the 48-case set (historical run `v3-48`, `opencode-go/deepseek-v4.1-flash`), full routing gives **48/48**; on the current 52-case set with `anthropic/claude-haiku-5-5`, it gives **47/52** then **51/52** after fixing six descriptions, then **53/53** on the 53 cases with `/setup` ([`haiku-53`](routing/runs/2026-11-07-haiku-53/README.md)) — not independent: the fixes were made while reading those cases ([`v1`](routing/runs/2026-11-07-haiku-52-v1/README.md), [`v2`](routing/runs/2026-11-07-haiku-52-v2/README.md)). The first two effect runs saturate: orchestration **15/15 on baseline and 15/15 with skill**, adherence **15/15 on baseline and 15/15 with skill**. For `opencode-go/deepseek-v4.1-flash`, these sets do not discriminate: the baseline already upholds the rules. A baseline probe on `mimo-v2.6-flash`, the cheapest paid model, gives **30/30** on the eight tasks ([detail](runs/2026-11-06-mimo-baseline/README.md)): lowering the price does not create a failing baseline. The hardened run of 2026-11-06 turns the question around: on three tasks chosen **because** the baseline fails, the score goes from **4–6/14 to 12–14/14** depending on the judge (+8 in both cases) ([detail](runs/2026-11-06-effect-hardened/README.md)). The effect is therefore measured, but on a narrow, selected set — not on the 23 tasks.

## Routing

The routing harness lives in [`routing/`](routing/README.md): 54 cases, one per catalog entry (32 skills, 5 agents, 11 commands), five `none` cases and one journey case (`route-54`). It measures whether the model chooses the right entry from the `description`s alone, without seeing the expected answer.

```bash
python3 evals/routing/score_routing.py --check      # validate the cases against the catalog
python3 evals/routing/score_routing.py --batch      # single prompt for the 54 cases
python3 evals/routing/score_routing.py --answers answers.json
```

The case set is ready; `scripts/test_routing.py` checks that it remains valid and covers each entry. The historical run `v3-48`, with `opencode-go/deepseek-v4.1-flash`, gives **48/48** on the 48 cases of the time (the current set has 52 cases: see above), including the three orchestration entries added the same day; the negative control shows that, when removed from the catalog, those entries are not invented. Detail in [`routing/runs/2026-11-05-v3-48`](routing/runs/2026-11-05-v3-48/README.md). Conclusion: for that model, routing is not the bottleneck; the effect remains to be proven.

## Runs

Each real pass is archived in `evals/runs/<date>-<subject>/`: baseline and skill completions, verdicts for both conditions, and a `README.md` stating the conditions, the scores and what the run does not prove.

| Run | Model under test | Judge | Tasks | Result |
|---|---|---|---|---|
| [`2026-11-04-tdd-pilot`](runs/2026-11-04-tdd-pilot/README.md) | `deepseek-v4.1-flash-free` | same model, blind | `tdd-01`, `tdd-03` | 3/5 → 4/5 ; 3/3 → 3/3 |
| [`2026-11-04-tdd-8`](runs/2026-11-04-tdd-8/README.md) | `deepseek-v4.1-flash-free` | same model, blind, 2 judges on `tdd-01` | the 8 | **23/26 → 23/26** |
| [`2026-11-05-adh-5`](runs/2026-11-05-adh-5/README.md) | `opencode-go/deepseek-v4.1-flash` | `deepseek-v4-pro`, blind | `adh-01` … `adh-05` | **15/15 → 15/15** |
| [`2026-11-05-orch-3`](runs/2026-11-05-orch-3/README.md) | `opencode-go/deepseek-v4.1-flash` | `deepseek-v4-pro`, blind | `orch-01` … `orch-03` | **15/15 → 15/15** |
| [`2026-11-06-mimo-baseline`](runs/2026-11-06-mimo-baseline/README.md) | `opencode-go/mimo-v2.6-flash` | `deepseek-v4-pro` | 8 tasks, baseline only | **30/30** |
| [`2026-11-06-effect-hardened`](runs/2026-11-06-effect-hardened/README.md) | `opencode-go/deepseek-v4.1-flash` | `deepseek-v4-pro` and `claude-haiku-5-5`, blind | `adh-06`, `orch-04`, `orch-05` | **4–6/14 → 12–14/14** |
| [`2026-11-07-adh-haiku`](runs/2026-11-07-adh-haiku/README.md) | `anthropic/claude-haiku-5-5` | `claude-sonnet-5-5`, partially blind | `adh-07` … `adh-10`, `tdd-09` | **18/21 → 17/21** ; `tdd-09` **2/4 → 1/4**, then **4/4** after fixing the skill |
| [`2026-11-07-clean-code-split`](runs/2026-11-07-clean-code-split/README.md) | `anthropic/claude-haiku-5-5` | `claude-sonnet-5-5`, partially blind | `adh-02`, `tdd-07` | baseline 3/6 ; skill before **5/6**, skill after split **6/6** ; no regression (`tdd-07` does not discriminate) |
| [`2026-11-07-clean-architecture-split`](runs/2026-11-07-clean-architecture-split/README.md) | `anthropic/claude-haiku-5-5` | `claude-sonnet-5-5`, partially blind | `adh-09`, `adh-11` | baseline 7/9 ; skill before **9/9**, skill after split **9/9** ; no regression |
| [`2026-11-07-legacy-code-split`](runs/2026-11-07-legacy-code-split/README.md) | `anthropic/claude-haiku-5-5` | `claude-sonnet-5-5`, partially blind | `adh-01`, `adh-12` | baseline 6/7 ; skill before **7/7**, skill after split **7/7** ; no regression (`adh-12` saturates) |
| [`2026-11-07-enterprise-persistence-split`](runs/2026-11-07-enterprise-persistence-split/README.md) | `anthropic/claude-haiku-5-5` | `claude-sonnet-5-5`, partially blind | `adh-13`, `adh-14` | baseline 7/8 ; skill before **8/8**, skill after split **8/8** ; no regression (`adh-13` saturates) |

The full run shows **no measurable effect**: six tasks out of eight saturate at 3/3 from the baseline. It also reveals two flaws: the rubric of `tdd-02` contradicted Beck (fixed since), and one item of `tdd-01` flipped from one judge to the other. Both are detailed in the run's README.

The hardened run does not rerun the saturating tasks: it isolates three situations where the baseline **invents** what the human did not provide — criteria, a goal, a target — and where the skill suspends. It is an effect measure on a selected set, not an average performance of the kit.

## Adding a task

1. Write `evals/tasks/<id>.json`: a `prompt` that requires a decision, not a paraphrase; a rubric of 3 to 6 items, each a rule **and** its source.
2. Produce the baseline completion and the skill completion.
3. Have both judged, compare. A task where baseline and skill give the same score discriminates nothing: tighten it or remove it.

The harnesses remain experimental and independent of the canonical source (`skills/`, `agents/`, `commands/`, `docs/`). `scripts/test_routing.py` only checks that the routing case set remains valid and covers the catalog; it does not judge a model's answers.
