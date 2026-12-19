# Routing — is the right skill chosen?

`evals/` measures three different things. This folder covers the **first**:

| Level | Question | Where |
|---|---|---|
| **Routing** | does the model choose the right kit entry? | this folder |
| **Adherence** | once the skill is loaded, does it uphold its hard rules? | `evals/tasks/` |
| **Effect** | is the output better than the baseline? | `evals/tasks/` + `runs/` |

An excellent skill that is never loaded is worth nothing. Routing is the cheapest and most diagnostic test: it carries the kit's central promise — "the agent finds the right method at the right time".

## Protocol

For each case, the model receives:

1. the **real catalog** — name and `description` of each skill, agent and command, as the host reads them;
2. a **question** in English, without the expected answer.

It returns a single entry:

```json
{ "choice": "<name>", "kind": "skill|agent|command|none", "why": "<one sentence>" }
```

The model under test sees neither the case's `expected`, nor its `accept`, nor its `why`. The case set is not in the prompt.

## No machine-readable catalog

The catalog is not a shipped file: `score_routing.py` **derives** it from the real sources (`skills/*/SKILL.md`, `agents/*.md`, `commands/*.md`) on each run, via `load_catalog()`. A versioned `catalog.json` would be a second source of truth: it would have to be regenerated on every addition, and nothing would prove it still describes what the host reads. `--check` validates the cases against what the repository contains now, which is precisely the property we want to keep.

## Running

```bash
# 1. Validate the case set against the real catalog
python3 evals/routing/score_routing.py --check

# 2. Produce the answers — a single prompt for the 54 cases
python3 evals/routing/score_routing.py --batch > prompt.txt
#    … have the model answer, write answers.json

#    or one prompt per case, to isolate routing errors
python3 evals/routing/score_routing.py --prompts --case route-01

# 3. Score
python3 evals/routing/score_routing.py --answers answers.json
python3 evals/routing/score_routing.py --answers answers/   # one <id>.json per case
```

`score_routing.py` never produces the answer: without `--answers`, it prints a prompt or validates the cases. The verdict comes from the model under test, not from the harness.

## Answer format

A flat file, one key per case:

```json
{
  "route-01": { "choice": "build-trap", "kind": "skill", "why": "Output measured instead of outcome." },
  "route-41": { "choice": "none", "kind": "none", "why": "No kit entry owns Nginx configuration." }
}
```

A string (`"build-trap"`) is accepted; only `choice` counts toward the score, `kind` and `why` are for diagnosis. An `answers/` folder containing `route-01.json` … `route-45.json` also works.

## What the score says

- **Top-1**: the answer is the expected entry, or an alternative declared in `accept`.
- **Exact**: the answer is exactly the expected entry, without an alternative.
- **By kind**: skills, agents, commands and `none` cases are counted separately — a model that always answers a skill may score high on skills and low on commands.
- **Misses**: the `expected → got` list, case by case. A total alone hides the pattern.
- **Entries without a case**: catalog coverage, to avoid measuring 32 skills with 8 cases.

## The cases

`cases.json` contains **54 cases**: one per catalog entry (32 skills, 5 agents, 11 commands), **5 `none` cases** and **1 journey case** (`route-54`, the bug) — questions that no entry owns. The `none` cases measure over-activation: a catalog that always answers something is not a router.

Each case carries:

```json
{
  "id": "route-01",
  "family": "product",
  "prompt": "…",
  "expected": { "kind": "skill", "name": "build-trap" },
  "accept": [],
  "why": "…"
}
```

`accept` is not leniency: it declares an **alternative the kit itself names** ("ddd-tactical then ddd-implementing", "user-stories then story-slicing"). An invented alternative corrupts the measurement.

## Adding or hardening a case

1. Write the question in English, without the name of the expected entry or its exact vocabulary.
2. Choose **one** owning entry; put genuinely defensible alternatives in `accept`.
3. Justify `why` in one sentence: if the justification needs two sentences, the case is ambiguous.
4. Run `--check`: the expected name must exist in the catalog.
5. Do not add a case just to raise the score. A case the baseline already passes discriminates nothing: harden it or remove it.
6. **Measure lexical leakage before running.** Count the four-letter-or-longer words shared between the question and the `description` of the expected entry. Beyond six, the question dictates the answer: rewrite it.

## Runs

| Run | Case set | Result | Reading |
|---|---|---|---|
| [`2026-11-05-v1-saturated`](runs/2026-11-05-v1-saturated/README.md) | v1, questions copying the descriptions (45 cases) | **45/45** | saturated, proves nothing |
| [`2026-11-05-v2-hardened`](runs/2026-11-05-v2-hardened/README.md) | v2, situations without the method's vocabulary (45 cases) | **45/45** | real routing; conclusive negative control |
| [`2026-11-05-v3-48`](runs/2026-11-05-v3-48/README.md) | hardened v2 + the 3 orchestration entries (48 cases) | **48/48** | full set; negative control on the 3 new entries |
| [`2026-11-06-route-49`](runs/2026-11-06-route-49/README.md) | `route-49` alone, the `/discover` entry | **1/1** | the new entry is routable; the 49 cases of the time were not rerun together |
| [`2026-11-06-route-50`](runs/2026-11-06-route-50/README.md) | `route-50` alone, the `/start` entry | **1/1** | routable against `/discover`, `/refine-us` and `/survey`; measured on the model's free variant, not on `opencode-go` |
| [`2026-11-07-haiku-52-v1`](runs/2026-11-07-haiku-52-v1/README.md) | the 52 cases, `anthropic/claude-haiku-5-5` as a sub-agent | **47/52** | first full run of the current set; 5 failures, all overlaps between neighboring entries |
| [`2026-11-07-haiku-52-v2`](runs/2026-11-07-haiku-52-v2/README.md) | the 52 cases, same conditions, six fixed descriptions | **51/52** | not independent: fixed while reading those cases; `route-47` remains ambiguous between `loop-engineer` and `/graph` |
| [`2026-11-07-haiku-53`](runs/2026-11-07-haiku-53/README.md) | the 53 cases, `anthropic/claude-haiku-5-5`, one sub-agent per case | **53/53** (52/53 exact) | `/setup` causes none of its neighbors to fail; not independent (descriptions fixed while reading those cases); `route-37` flips to the `user-stories` alternative, cause undetermined |
| [`2026-11-07-route-54`](runs/2026-11-07-route-54/README.md) | `route-54` alone, the "bug" journey of `/start`, 3 draws | **3/3** | routed to `tdd-pair` thanks to "fixing a red bar" in its description; does not measure the line added to `/start` |
| [`2026-11-07-route-50-53`](runs/2026-11-07-route-50-53/README.md) | `route-50` and `route-53`, `anthropic/claude-haiku-5-5` as a sub-agent | **2/2** | `/start` keeps its case despite the modified description; `/setup` is routable, but `route-53` reuses the vocabulary of its description; neighbors and 51 other cases not rerun |

The v3 run concludes that, for `opencode-go/deepseek-v4.1-flash`, routing is not the bottleneck: with the catalog visible, the model finds the right entry, including `agent-harness`, `loop-engineer` and `/graph` added the same day. Removed from the catalog, those three names are not invented: the model answers `none`. The `route-49` run extends this finding to `/discover`, without rerunning the other 48 cases. The `route-50` run does the same for `/start`, but on `opencode/deepseek-v4.1-flash-free`: it does not transfer to the Go model, and the 52 cases had not then been rerun together. On 2026-11-07, `haiku-52-v1` and `haiku-52-v2` rerun them with `anthropic/claude-haiku-5-5` (47/52 then 51/52), then `haiku-53` reruns the 53 cases after `/setup` was added (53/53, not independent); `route-50` and `route-53` also have an isolated run (`route-50-53`). The open question remains **effect** — good routing does not mean the loaded skill improves the output.

## What this harness proves, and does not prove

**Proves**: the catalog contains one entry per case; descriptions are discriminating or not; confusions are named (for example `ddd-tactical` vs `ddd-implementing`, `clean-code` vs `refactoring`, `user-stories` vs `story-slicing`); a perfect score is verifiable by a negative control (removing the expected entry from the catalog).

**Does not prove**: that the loaded skill improves the output. Good routing is a necessary condition, not a sufficient one. Adherence and effect remain measured by `evals/tasks/`.

**Known limitation**: single-choice routing is a proxy. On the host, several skills may trigger and the model may load several. A 100% score does not guarantee that the agent loads the skill at the right time in a real session. The case set was written by the same model family as the model under test: an author from another family would see other ambiguities.
