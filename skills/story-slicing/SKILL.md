---
name: story-slicing
description: Splitting work that is too big into deliverable vertical slices — by outcome, acceptance criterion or Good-Better-Best. When a story or feature is too large.
---

# Story slicing — splitting by value

## Question this skill answers

**Is this work too big for the cycle: where and how should it be cut?**

It does not answer "should we do it?" (`prioritizing-opportunities`), nor "is this story ready?" (`user-stories`), nor "which test should we write?" (`tdd-by-example`). It produces a **slice**: a smaller, vertical, evaluable piece.

## Hard rules

1. **Never cut horizontally.** A slice per layer (screen / logic / database) is not a slice: nothing is evaluable until the end (p. 134-135). Each piece contains a bit of each layer, like a cupcake.
2. **A slice must be tasteable.** It must allow a user to accomplish a task or reach a meaningful goal (p. 136, 151). "Half a baked cake, not a half-baked cake" (p. 136).
3. **Size depends on the person you are talking to.** A user need can be big; it is the **development** story that must fit within a few days (p. 137-138). Do not reformulate the need to make it fit the cycle.
4. **Splitting is a conversation, not a ticket edit.** Without a developer and a tester in the room, there has been no split, only a relabeling (p. 140, 220).
5. **Just-in-time.** Only split finely what enters the next cycle (p. 240). A backlog of micro-stories loses the big picture.
6. **Split to learn or to deliver, never to "make it smaller".** Each slice has a named purpose: reduce a risk, reach an outcome, or verify an acceptance criterion (p. 240-241).
7. **A technical slice is not a release.** The *walking skeleton* is an internal milestone (p. 56). Showing it to users is an embarrassment the book accepts.
8. **Do not confuse cutting and thinning.** *Split* = several stories; *thin* = remove the unnecessary from a single one (p. 221, 227). A thinned story remains whole.

## Decision tree

```
Work does not fit the cycle.
│
├─ Does the solution cost too much (budget, schedule, complexity)?
│  └─ YES → do not split: change the solution (p. 134).
│           Go back to the problem and the targeted outcome.
│
├─ Is the story evaluable as it stands?
│  └─ NO → vertical split by user outcome (p. 27-29, 136).
│
├─ Do the acceptance criteria read as several pieces?
│  └─ YES → one story per verifiable criterion (p. 228).
│
├─ Can content be removed without losing value?
│  └─ YES → Good-Better-Best: come down to "good enough for now" (p. 229-232).
│
├─ Is the dominant risk technical (performance, integration, scale)?
│  └─ YES → first slice = functional walking skeleton (p. 55),
│           internal milestone, not a release (p. 56).
│
└─ None of these cases?
   └─ The story is perhaps already the right size.
      Do not split. Check readiness with `user-stories`.
```

## The four moves, with their success criterion

| Move | Use it when | Success criterion | Page |
|---|---|---|---|
| Split by outcome | the story mixes several user goals | each slice serves a named actor and result | p. 27-29 |
| Split by acceptance criterion | the criteria are already written and heterogeneous | each slice verifies one criterion, demonstrable alone | p. 228 |
| Thin by Good-Better-Best | the story is good but too rich | a "good enough" version remains useful and deliverable | p. 229-232 |
| Traverse early (walking skeleton) | the risk is technical, not functional | the slice exposes the risk before adding features | p. 55-56 |

**These are not numbered patterns.** Patton provides no taxonomy; presenting this list as exhaustive would be an invention. If no move applies, say so.

## Warning signs

| Signal | What it reveals | Response |
|---|---|---|
| "Let's split into front / back / database" | horizontal cut | refuse: nothing evaluable |
| "It's an epic, not a story" said reproachfully | vocabulary abuse | the epic may be the right business size (p. 141) |
| The backlog is full of 2-day stories | splitting in advance | go back up a level, split just-in-time (p. 240) |
| One story per screen | split by UI, not by task | check the user goal reached (p. 151) |
| "MVP" used for a degraded version | wrong definition | it is the smallest product that reaches the outcome (p. 33) |
| No one speaks during the workshop | meeting, not workshop | stop, reduce to 3-5 people (p. 221, 225) |
| The slice has no named outcome | aimless split | name the outcome or risk before cutting |

## Review checklist for a split

For each proposed slice:

- [ ] It is **vertical**: a bit of each layer, not one whole layer.
- [ ] It is **evaluable alone**: a user can accomplish something, or the team can measure a risk.
- [ ] Its **purpose is named**: outcome, acceptance criterion, or risk.
- [ ] It fits the **cycle** — otherwise, split it further.
- [ ] It **does not depend on a later slice** for value.
- [ ] The **split is justified by a conversation** with the builders, not by a tool format.
- [ ] Slices **not needed for the cycle** are not split.
- [ ] If it is a *walking skeleton*, it is **explicitly internal** and not announced as a release.

## Response format

```
## Proposed split

**Original work**: <one sentence, with the need or outcome>
**Why it does not fit**: <size / risk / cost — and which of the three>
**Move chosen**: <outcome | acceptance criterion | Good-Better-Best | walking skeleton>
**Justification**: <book page and quote>

| Slice | Named purpose | What it proves | Estimated size |
|---|---|---|---|

**What is not split, and why**: <the rest of the backlog stays big>
**Risk of the split**: <what this cut could break>
**Decision to revisit if**: <condition>
```

If the case does not call for a split: say so in one sentence and refer to the competent skill.

## Explicit refusals

- Refuse to split **without a conversation** with a developer and a tester.
- Refuse a **cut by technical layer**, even presented as "simpler to plan".
- Refuse to call **MVP** a degraded version with no named outcome.
- Refuse to split **the whole backlog** in advance.
- Refuse to **prioritize** between two outcomes: that is `prioritizing-opportunities`.
- Refuse to **judge the readiness** of a story: that is `user-stories`.
- Refuse to describe **a complete scenario with its branches**: that is `use-cases`.
- Refuse to invent a **pattern catalog** the book does not contain.

## Delegations

| Situation | Skill |
|---|---|
| Is the story ready, in the INVEST sense? | `user-stories` |
| Should this opportunity be pursued? | `prioritizing-opportunities` |
| Which outcome to measure, and how? | `framing-outcomes` |
| Which impact must change, for which actor, through which deliverable? | `impact-mapping` |
| Which complete scenario, with which extensions? | `use-cases` |
| Where to enter the code, and when is it done? | `outside-in-tdd` |
| Which test to write now? | `tdd-by-example` |
| Where to draw a boundary, which way do dependencies point? | `clean-architecture` |

## Full reference

`docs/agent-kit/user-story-mapping/` — slices: ch. 2-4, 10-12, 16-17. Start with `00-index.md` for pagination (`printed page = PDF page − 46`) and the chapters excluded.
