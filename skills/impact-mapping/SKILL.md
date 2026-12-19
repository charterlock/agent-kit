---
name: impact-mapping
description: Impact map (Why/Who/How/What) linking a measurable goal to deliverables. When a roadmap is a feature list or the behavior to change is not named.
---

# Impact mapping — from goal to deliverable, and back

## The question this skill answers

**Which impact must change, in which actor, through which deliverable — and how will we know it is done?**

It answers neither "which result to pursue?" (`framing-outcomes`), nor "which assumption to test and how?" (`testing-assumptions`), nor "is this story ready?" (`user-stories`), nor "how to slice this deliverable?" (`story-slicing`). It produces a **justified chain**: milestone goal → actors → impacts → deliverables, with its measures and its stop criterion.

## 1. Hard rules

1. **Four levels, in that order.** Why → Who → How → What. Skipping a level is a named mistake, *The Jumper*: the map no longer helps diverge and assumptions stay hidden (p. 118).
2. **One goal per milestone.** Five successive milestones with one goal each are better than one milestone that partially satisfies five (p. 86). Several goals at once: *The Octopus* (p. 123).
3. **The goal describes a problem, not a solution.** No scope, no design constraint in the goal (p. 19). It must be SMART and, for a commercial product, have an obvious link to money (p. 19-20, 51).
4. **Success is reaching the goal, not delivering the scope.** An exact scope that misses the goal is a failure; a different scope that reaches it is a success (p. 18-19).
5. **An actor is specific or is not an actor.** Never "users", "people". Go down: individual → persona → role → group (p. 22-23). Distinguish primary, secondary, off-stage actor (p. 22).
6. **An impact is an observable behavior change.** Not a feature, not a screen. It reads as a gap with today: "sell tickets five times faster", not "sell tickets" (p. 25). A goal or impact without an observable measure is *The Astronaut* (p. 119).
7. **Blocking impacts are mandatory.** "Who can block us?" is one of the three divergence questions (p. 92). A map with no blocking branch is *The Optimist* (p. 121).
8. **Level 3 is the least important.** High-level options, never a full list; never the goal to implement everything (p. 28-29).
9. **Every deliverable is justified or budgeted.** Either it rests on an already validated assumption, or it fits within the agreed **learning budget** (p. 97).
10. **Features are assumptions.** Ship a few elements, measure, then continue, switch branch or stop (p. 105-107). Once the goal is reached, stop, even if the budget is unspent (p. 107).
11. **Impacts are ranked before proposing deliverables.** Step 3 precedes step 4 (p. 95-99): if a feature is in the room during ranking, it is the one deciding.

## 2. Decision tree

```
The request arrives as features or a roadmap.
│
├─ Nobody can name the business goal?
│  └─ YES → preparation 1: start from the features, ask
│           "what behavior does this change?" then "why?"
│           until saving, earning or protecting money (p. 80-81).
│
├─ The goal is vague or non-measurable?
│  └─ YES → preparation 2: scale, meter, benchmark, constraint, target
│           (p. 83-84); challenge target and constraint.
│
├─ Several goals for the same milestone?
│  └─ YES → preparation 3: one driving goal, the others as separate
│           milestones, with measurement criteria (p. 86-87).
│
├─ The map skips levels (deliverable → actor)?
│  └─ YES → rebuild the missing level (impacts, p. 118).
│
├─ No blocking actor, no risky assumption?
│  └─ YES → *The Optimist*: ask who can prevent the delivery (p. 121).
│
├─ All deliverables are technical?
│  └─ YES → *The Robot*: ask how to test without software, or
│           which manual process would earn sooner (p. 98, 122).
│
├─ Deliverable #1 rests on an unvalidated assumption?
│  └─ YES → find a test within the learning budget (p. 99);
│           delegate test design to `testing-assumptions`.
│
└─ The goal is reached, or minimum targets are missed?
   └─ YES → stop or rethink the strategy (p. 107).
```

## 3. The map, level by level

| Level | Question | What is written | Validity test | Page |
|---|---|---|---|---|
| Center | Why? | the milestone's business goal | SMART; describes a problem; tied to money | 18-20 |
| 1 | Who? | actors who produce, block or undergo | precise role, never a generic category | 21-23 |
| 2 | How? | behavior changes | a gap with today, not a feature | 24-26 |
| 3 | What? | deliverables, features, activities | high-level option, justified or budgeted | 27-29, 97 |

**The three spine checks** (p. 90): can the feature contribute to this impact? is the impact valid for this actor? does the impact truly contribute to the goal?

**The control sentence**: "Someone can help us reach our goal by doing something **differently**."

## 4. The seven-step sequence

| Step | Action | What proves it is done | Page |
|---|---|---|---|
| P1 | Discover the real goals | a candidate goal formulated as a problem, with its link to money | 80-82 |
| P2 | Define the measures | the five Gilb points filled in or assigned | 83-85 |
| P3 | Plan the milestone | a single goal, its thresholds, the "different scope, same success?" test | 86-88 |
| M1 | Draw the spine | a few connected deliverables, the three checks passed | 89-91 |
| M2 | Look for alternatives | several actors and impacts, including blocking ones, without criticism | 92-94 |
| M3 | Identify priorities | the first impacts chosen at level 2, not level 3 | 95-96 |
| M4 | Earn or learn | each deliverable justified or within the learning budget | 97-99 |

**Two sessions**: the first for the goal and measures, the second for the map (p. 77). **A measurable goal is the mandatory input**: without it, there is no mapping, only a drawing.

## 5. Warning signs

| Signal | Likely mistake | Response |
|---|---|---|
| The map looks like a drawn backlog | Jumper, Shopper, Robot | go back to level 2, stop the detail (p. 118, 120, 122) |
| "We don't know if it worked" | Astronaut | define measures before drawing (p. 119) |
| "The target is 10,000 users in a month" with no baseline | Surrealist | check that the room can deliver that result, otherwise change goal or room (p. 119-120) |
| No obstacle, no negative branch | Optimist | ask "who can block us?" (p. 121) |
| One actor concentrates all impacts, off-milestone | Dreamer | justify by the goal or discard (p. 121-122) |
| Three goals on the same map | Octopus | separate into milestones (p. 123) |
| The sponsor asks for an estimate before any goal | cost vs investment | answer "how much is it worth, how much do you want to invest, when?" (p. 75) |
| The facilitator criticizes ideas in phase 2 | premature criticism | announce divergence then convergence, criticize nothing before M3 (p. 113-114) |
| A single group, a single decision-maker speaking | one big group | split, merge every 20 minutes (p. 114) |
| A maintenance project is mapped | out of scope | refuse: the method is not applicable (p. 38) |

## 6. Map review checklist

- [ ] **One** goal at the center, measurable, formulated as a problem, with a link to money.
- [ ] The **five measurement points** are there: scale, meter, baseline, constraint, target.
- [ ] Each **retained impact** also has a measure — at least a constraint and a target — not only the goal (p. 54, 84).
- [ ] Each actor is **specific**; no "users" or "people".
- [ ] Each impact is a **behavior change**, not a feature.
- [ ] A **blocking branch** exists and is not empty.
- [ ] Each level 3 deliverable is **high-level**, and none is presented as mandatory.
- [ ] Each deliverable rests on a **validated assumption** or fits within the **learning budget**.
- [ ] The **measures** are placed in the map or in an adjacent table, without drowning the structure.
- [ ] The **stop criterion** is written: which result, by which date, and what is done if minimum targets are missed.
- [ ] The group included **decision-makers and technical experts**; otherwise, the result is a proposal, not a decision.

## 7. Response format

```text
Milestone goal   : <problem to solve, link to money>
Measures         : <scale | meter | baseline | constraint | target>
Refused scope    : <what we do not promise to deliver>

| Actor | Impact (observable change) | Direction | Priority |
|---|---|---|---|

| Deliverable | Supported impact | Justification (validated assumption / learning budget) |
|---|---|---|

Learning budget  : <maximum duration or cost>
Stop criterion   : <result reached → stop; minimum target missed → revision>
Next measure     : <when, what, where>
```

If the request does not call for an impact map: say so in one sentence and point to the competent skill.

## 8. Explicit refusals

- Refuse a **feature list** presented as a map: without impacts, it is not a map (p. 27-28).
- Refuse a **goal-solution** ("ship the new portal"): a goal describes a problem (p. 19).
- Refuse **several goals** on the same milestone without separating them (p. 86, 123).
- Refuse a generic actor ("users"): go down to a role (p. 22-23).
- Refuse to **complete level 3 in advance** or to promise the whole map (p. 28-29).
- Refuse to call a feature, a screen or a click an **impact** (p. 25).
- Refuse to **prioritize deliverables**: prioritize impacts or actors (p. 95).
- Refuse to **estimate cost and duration** with the map: the book shifts the question to value (p. 74-76).
- Refuse to apply the method to a **maintenance project** (p. 38).
- Refuse to invent a **prioritization score**: Kano and *purpose alignment* are mentioned, not developed (p. 96).

## 9. Delegations

| Situation | Skill |
|---|---|
| Which result to pursue, and how to measure it? | `framing-outcomes` |
| Which assumption is riskiest, and what is the smallest test? | `testing-assumptions` |
| What job is the customer trying to get done? | `defining-core-functional-jobs` then `mapping-jobs` |
| Which opportunity branch to work on? | `prioritizing-opportunities` |
| Is this story ready? | `user-stories` |
| How to slice this deliverable? | `story-slicing` |
| Which complete scenario, with which branches? | `use-cases` |
| Which acceptance test proves the deliverable supports the impact? | `outside-in-tdd` |
| Who owns this decision, and which artifact makes it inspectable? | `scrum` |

## Full reference

`docs/agent-kit/impact-mapping/` — full book (133 printed pages), printed page = PDF page − 7. Start with `00-index.md` for the file map; the sequence is in `05-construire-la-carte.md`, the named mistakes in `06-erreurs-typiques.md`.
