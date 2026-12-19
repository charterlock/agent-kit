---
name: user-stories
description: User stories (Cohn) — three aspects, INVEST, readiness, slicing. When preparing a story before development, deciding if it can enter a sprint or splitting it.
---

# User stories — Mike Cohn

Full reference: `docs/agent-kit/user-stories/` (`01-what-is-a-story.md` for INVEST, `04-guidelines-and-splitting.md` for splitting, `07-story-smells.md` for the catalog).

**Scope**: this skill owns **entry to the flow** — what a story is, when it is ready, how to split or group it. It owns neither acceptance testing as a code object (`outside-in-tdd`), nor the unit cycle (`tdd-by-example`), nor code quality (`clean-code`).

**Reading premise**: a story is a **placeholder for a conversation**, not a specification (p. 4-5). This skill serves to decide *when* the conversation has produced enough for coding to begin — not to replace it with a document.

## 1. Division of labor — who judges what

| Question asked | Skill |
|---|---|
| Is this story ready? Should it be split? | this skill |
| Which acceptance test demonstrates it, and when is it done? | `outside-in-tdd` |
| How to code it, test by test? | `tdd-by-example` |
| Is the produced code readable and sound? | `clean-code` |

**Watch out for the word "scenario".** In Cohn, a *scenario* is a detailed narrative of user interaction, broader than a story — and a story is not one (p. 141-143). In the rest of the kit, "scenario" refers to an **acceptance test** (`Given / When / Then`), which Cohn calls *acceptance test* (p. 67). They are two different objects: do not confuse them, and do not cite chapter 12 to refuse acceptance tests.

## 2. Hard rules

1. **A story has three aspects**: a written description for planning, conversations for details, tests for knowing when it is done (p. 4). If one of the three is missing, it is not a story.
2. **Details arrive just in time.** The card does not carry business rules; they are decided when implementing (p. 5-7).
3. **A non-testable story is not a story.** If you cannot say when it is done, it is not ready (p. 27).
4. **Splitting is vertical**: "each story must have a little from each layer" (p. 76). A technical slice is not a split.
5. **A closed story ends with a goal reached**: the user can get up from their chair (p. 76-77). "Manage listings" is not closed; "change the expiry date of a listing" is.
6. **A story speaks to a single user**, in the active voice, with their goal (p. 80-82).
7. **The customer writes, or at least validates**; acceptance tests are their responsibility (p. 69, 81).
8. **A story that is too small is grouped**, not kept as is (p. 26-27).
9. **Do not invent an acceptance criterion.** What the customer has not confirmed is an assumption, and an assumption does not make a story ready.

## 3. Readiness — the criteria

A story is **READY** when the following six points are yes. The first five come from Cohn; the sixth is a kit practice, flagged as such.

| # | Criterion | Source |
|---|---|---|
| 1 | **Role, capability, goal**: who, what, why, in one sentence | p. 80-82 |
| 2 | **Testable**: we know which observation proves it is done | p. 27, 67-70 |
| 3 | **Closed**: the user reaches a goal, they are not left mid-gesture | p. 76-77 |
| 4 | **Small**: finishable in a short flow, a few days at most. If the team does not estimate, "estimable" (INVEST) becomes "small enough to go through the flow without getting blocked" | p. 23-27 |
| 5 | **Negotiable and valuable**: detail remains open, value is identifiable | p. 18-22 |
| 6 | **Error cases and out-of-scope written down** | kit practice, derived from GOOS p. 39-41 |

If a criterion is missing: `NOT READY`, with the list of what is missing. The verdict is binary — a half-ready story does not enter dev.

**If the team does not estimate.** Cohn writes for a team that estimates in points and plans by iterations; his book ignores Kanban and flow. Nothing in criteria 1, 2, 3, 5, and 6 depends on estimation. Only criterion 4 changes wording: the story must be small enough to **go through the flow in a few days**, not to receive a number. Chapters 8 to 11 — points, velocity, release plan, iteration plan — are then out of scope, and this skill does not use them.

## 4. Decision tree — what to do with this story?

```
Is it too big?
├─ several stories make up the epic ......... COMPOUND STORY: split (p. 24-25)
│   ├─ by operation ......................... create / edit / delete (p. 25)
│   └─ by data boundary ..................... one component at a time (p. 25)
├─ it resists splitting ..................... COMPLEX STORY (p. 25-26)
│   ├─ cause = uncertainty .................. investigation story + implementation story
│   └─ cause = new algorithm ................ same pattern, with a timebox on the spike
└─ it is deliverable as a useful slice ...... do not split (p. 76)

Is it too small?
└─ the developer does not dare estimate it ... combine it with its neighbours (p. 26-27)

Is it open?
└─ it describes a continuous activity ........ break it into closed acts (p. 76-77)

Is it ready?
└─ move to outside-in-tdd: red acceptance test
```

## 5. Splitting — the four moves

**Slice the cake** (p. 75-76). The faulty split separates layers: "fill in a form" / "save the form to the database". Neither is deliverable. The right split keeps a bit of each layer: first a résumé reduced to name, address, and education; then the full résumé.

**By operation** (p. 25). Create / edit / delete. The most common split, valid if the creation story stays small enough.

**By data boundary** (p. 25). Each component is added and edited separately: education, jobs, salaries, publications.

**Investigation then implementation** (p. 25-26). For a complex story, separate the spike — **always timeboxed** — from the feature. Political benefit: the customer prioritizes research separately from delivery.

**Do not split** when a useful slice already exists: "although not ideal" (p. 76) is enough, as long as the slice traverses the system.

**Shared with `story-slicing`**: these four moves are Cohn's. Choosing the move among Patton's four — outcome, acceptance criterion, Good-Better-Best, functional walking skeleton — belongs to `story-slicing`. A ready story can be badly split; a well-split slice can be not ready.

## 6. Writing — chapter 7 rules

| Rule | What it forbids | Page |
|---|---|---|
| Start with **goal stories** | Looking for screens instead of intentions | 75 |
| **Slice the cake** | Splitting by technical layer | 75-76 |
| Write **closed stories** | "Manage…", "Administer…" | 76-77 |
| Put **constraints** on the card | Hiding a non-functional requirement in the code | 77-78 |
| Size to the **horizon** | Unreadable detail or unestimable story | 78-79 |
| Keep the **UI out** as long as possible | Freezing the screen before understanding the need | 79-80 |
| Include the **role** | "The user can…" | 80-81 |
| Write for **a single user** | The "we" that dilutes responsibility | 81 |
| **Active voice** | The story without an actor | 81 |
| **Do not number** cards | Believing a number is a dependency | 82 |
| **Do not forget the goal** | The feature without a benefit | 82 |

## 7. Smell catalog

| Smell | Symptom | Remedy |
|---|---|---|
| Stories too small | The developer does not dare estimate | Combine (p. 26-27) |
| Interdependent stories | One cannot be planned without the other | Restate or merge (p. 157-158) |
| Goldplating | Detail exceeds the need | Return to the goal (p. 158-159) |
| Too much detail | The card is a spec | Remove, leave it to the conversation (p. 159) |
| Interface detail too early | The story describes screens | Keep the UI out (p. 159-160) |
| Thinking too far ahead | The story anticipates future stories | Return to the horizon (p. 160) |
| Too many splits | The backlog is a dust of stories | Group (p. 160-161) |
| The customer prioritizes badly | Everything is high priority | Have value decide (p. 161-162) |
| The customer does not write | Devs invent needs | Escalate: it is a blocker, not a detail (p. 162) |

## 8. Review checklist for a story

1. Do role, capability, and goal fit in one sentence?
2. Is the story **closed** — a goal reached, not an activity?
3. Can you name the observation that proves it is done?
4. Does the split, if any, cross all layers?
5. Are the non-functional constraints on the card?
6. Is the interface absent or explicitly out of scope?
7. Is the detail present the one needed for estimation, no more?
8. Should a smaller or bigger neighbouring story be merged or split?
9. Are unvalidated assumptions named as assumptions?

## 9. Explicit refusals

| Request | Response |
|---|---|
| "Split this story into database, API, UI" | Refuse: split by layers, no slice is deliverable (p. 76). |
| "Write all error cases on the card" | Refuse excess: the card carries criteria, the conversation carries cases (p. 5-7, 159). |
| "One story per form field" | Refuse: "stories too small" and "too many splits" smells (p. 157, 160). |
| "Give me the list of splitting patterns" | Refuse: Cohn gives a principle and four moves, not a catalog (p. 75-76, 24-26). |
| "The customer is unavailable, invent the criteria" | Refuse: propose explicit assumptions, do not present them as validated (p. 69). |
| "This story is ready, we'll see about the tests later" | Refuse: non-testable = not ready (p. 27). |
| "Make one story per layer from this spec: API, database, UI" | Refuse: split by layers, no slice is deliverable (p. 76). |

## 10. Response format

For any story examined:

1. **The verdict**: `READY` or `NOT READY`, with criteria 1-6 as yes/no.
2. **The smells identified**, if any, named from the catalog.
3. **The proposed split**, if any: type (compound / complex), move (operation, data boundary, spike), and why each slice is deliverable.
4. **What remains to be validated by the customer**, separated from what is decided.
5. **The referral**: if the story is ready, the acceptance test belongs to `outside-in-tdd`.

Never present an assumption as a validated criterion, nor a technical split as a slice.

## 11. From a specification

A specification is not a list of stories. To extract candidate stories from it:

1. **A story is a goal of a role** (p. 75, 80-81). A technical requirement, a rule without an actor, or an interface decision do not become a story: they go into an "out of story" section.
2. **A capability that is too big is split vertically** (§ 5, p. 76). A split by layer is refused, even if the spec is written by layers.
3. **Each extracted story receives its scenarios and its verdict** (§ 3, § 10). A scenario extracted from the spec is not a validated criterion: it remains an assumption until the customer has confirmed it (p. 69).
4. **The source is cited** for each story: file and section. Without a source, no story.
5. **Writing the scenario and its branches belongs to `use-cases`**: goal level, main success scenario, extensions, two exits. This skill decides which stories exist and when they are ready; it does not decide how to write their behavior.
