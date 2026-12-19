---
name: testing-assumptions
description: Assumptions behind a solution — five categories, map, pre-mortem, threshold before the test. When wanting to build without knowing what must be true.
---

# Testing assumptions — reducing risk, not seeking truth

## Question this skill answers

**What must be true for this solution to work, which of these assumptions carries the most risk, and what is the smallest test that settles it?**

This is not a software testing skill. An assumption test measures human behavior or a market fact before building; an acceptance test proves that built code does what was promised (`outside-in-tdd`). The two do not replace each other.

## Hard rules

1. **An assumption = a success condition, stated positively.** "The customer will remember their password", not "they will forget it" (p. 191). A fear is not an assumption.
2. **An assumption is specific.** "The customer will have time" is not testable; "the customer will spend time on the homepage options" is testable (p. 191).
3. **Five categories, not one.** Desirability, business viability, feasibility, usability, ethics (p. 167-169). A team always has a blind spot; ethics is the most common (p. 186).
4. **Test a set of ideas, not one idea.** Testing a single idea reactivates confirmation bias and escalation of commitment (p. 193-194).
5. **The success threshold is set beforehand, in number of people.** "At least 3 out of 10", never "70%" nor "some" (p. 197, 207).
6. **Simulate a moment, observe a behavior.** No stated intention, no "would you use…" (p. 194, 205-206).
7. **Start small.** One to two days, one week maximum; ramp up only after a signal (p. 200, 207).
8. **Do not conclude from a single data point.** Triangulation: several methods, or several tests (p. 201-202).
9. **Do not test everything.** Two or three "leap of faith" assumptions are enough for a cycle (p. 190).
10. **A finding is not a proof.** It is an element for or against the assumption; the goal is to reduce risk, not to establish a truth (p. 203-204).
11. **Stop** when the risk is sufficiently reduced, or when the next test costs as much as building (p. 200).

## Decision tree

```
A solution is proposed. What to test?
│
├─ Are the assumptions written down?
│  └─ NO → produce them:
│             solution story map "as if it existed" (p. 169-180)
│             pre-mortem "it happened, what failed?" (p. 180-181)
│             climb the tree: solution → opportunity → outcome (p. 181-182)
│             look for harm: data, addiction, exclusion, inequality (p. 183-185)
│
├─ Are they classified and prioritized?
│  └─ NO → assumption map: evidence (x) × importance (y) (p. 186-190)
│            keep only the 2-3 in the top-right corner
│
├─ Is the category a blind spot of the team?
│  └─ YES → choose the method that covers this weakness (p. 186)
│            (ethics has no behavioral test: it has questions)
│
├─ Can the moment be simulated in 1-2 days?
│  └─ NO → reduce the simulation; do not build a full prototype (p. 194, 207)
│
├─ Is the threshold in number of people, written before the test?
│  └─ NO → write it; without a threshold, the result supports no decision (p. 197)
│
├─ Can the test fail?
│  └─ NO → it tests nothing; redesign it (p. 208)
│
└─ Is the test as small as possible?
   └─ NO → go down a notch: unmoderated test, one-question questionnaire,
            existing data (p. 204-206)
```

## The five categories

| Category | Question | Example assumptions | Page |
|---|---|---|---|
| **Desirability** | Does someone want it? | "subscribers want to watch sports"; "they will think of us for this" | 167 |
| **Business viability** | Should we build it? | "the cost of local channels is covered by renewals" | 168 |
| **Feasibility** | Can we build it? | "the data is available"; "legal allows it" | 168 |
| **Usability** | Is it usable? | "the user finds sports in the interface" | 168 |
| **Ethics** | What harm can it cause? | "subscribers accept sharing viewing data" | 168-169 |

## The assumption map

Two axes, **relative** placement, ten minutes per idea (p. 186-189).

| | Little evidence | A lot of evidence |
|---|---|---|
| **Hard to work around** | **leap of faith — test first** | watch |
| **Easy to work around** | test if time permits | ignore |

The top-left corner is the target: important and unsupported. Start with the two or three closest to the corner, not the whole quadrant (p. 190).

## Designing the test: four mandatory fields

```
Assumption      : <success condition, positive, specific>
Category        : desirability | viability | feasibility | usability | ethics
Simulation      : <the simulated moment, in one sentence>
Participants    : <who, how many, how diverse>
Criterion       : at least <n> out of <N> <observable behavior>
Cost / duration : <days, effort>
What it changes : <if success → ? ; if failure → ?>
```

Without the four fields — assumption, simulation, participants, criterion — the test will produce an ambiguous result (p. 192-193, 207).

## Warning signs

| Signal | What it reveals | Response |
|---|---|---|
| "We'll run an A/B test in production" as the first test | jumping scale | start with a 1-2 day signal (p. 198-200) |
| "70% of users" | ambiguous threshold, over-interpretation | convert to "7 out of 10" (p. 207) |
| "People say they would use it" | intention, not behavior | simulate the moment, observe the choice (p. 194) |
| "We're testing the idea" | test too broad | go down to assumptions (p. 167) |
| "It's proven" | evidence / clue confusion | recall: a clue for or against (p. 203-204) |
| "We'll look at ethics later" | blind spot | ask the questions on p. 183-185 first |
| "5 people is too few to decide" | representativeness demand | explain the cost of a false negative (p. 200-202) |
| Uninterpretable result | threshold absent or poorly defined | do not conclude; redo with a threshold |

## Review checklist for an assumption test

- [ ] The assumption is **positive**, **specific**, and there is only one per test.
- [ ] Its **category** is named, and it is not always the same as the previous ones.
- [ ] It comes from the **map**, not from a last-minute intuition.
- [ ] The **simulation** fits in one sentence and does not exceed what is necessary.
- [ ] The **participants** have the real need, and are diverse.
- [ ] The **criterion** is in number of people and was written **beforehand**.
- [ ] The test **can fail** — and the team has said what it would do then.
- [ ] The test is **the smallest** that gives a signal.
- [ ] A **second test** is planned for triangulation, or the decision will wait.

## Response format

```
## Assumption to test

**Solution**: <one sentence>
**Assumption**: <success condition>
**Category**: <...>
**Why this one**: <position on the map: importance, evidence>

## Proposed test

| Field | Value |
|---|---|
| Simulation | ... |
| Participants | ... |
| Success criterion | at least n out of N ... |
| Cost / duration | ... |

**If success**: <next step, not "we build">
**If failure**: <what we learn, what we change>
**Risk of the test**: <false positive / false negative, and why acceptable>

**What this test does not prove**: <explicit limit>
```

## Explicit refusals

- Refuse to test **a whole idea**: assumptions are tested (p. 167).
- Refuse a **percentage threshold** or "some people" (p. 197, 207).
- Refuse to run a test **without a criterion written beforehand** (p. 197).
- Refuse to conclude from **a single data point** (p. 201-202).
- Refuse to call a result a **proof** (p. 203-204).
- Refuse to **skip ethics** because the product "is not dangerous" (p. 169, 183).
- Refuse to start with the **big experiment** (p. 198-200).
- Refuse to present an **acceptance test** as an assumption test: the former proves code, the latter reduces risk (`outside-in-tdd`).
- Refuse to invent a **statistical threshold**: the number is negotiated, it is not calculated in the book (p. 197).

## Delegations

| Situation | Skill |
|---|---|
| Which outcome to pursue, and how to measure it? | `framing-outcomes` |
| Which opportunity to work on now? | `prioritizing-opportunities` |
| How to generate three candidate solutions? | `generating-solutions` |
| How to structure the opportunity space? | `mapping-opportunities` |
| How to run the interviews that feed the assumptions? | `conducting-weekly-customer-interviews` |
| How to slice the solution once the assumption is validated? | `story-slicing` |
| How to prove the built code is done? | `outside-in-tdd` |
| Which unit test to write now? | `tdd-by-example` |

## Full reference

`docs/agent-kit/continuous-discovery/` — chapters 9 and 10: `08-hidden-assumptions.md` (generate and prioritize) and `09-testing-assumptions.md` (design and interpret). Pagination of the 271-page edition, with the caveat stated in `00-index.md`: the source is a derived translation, not rechecked against the English.
