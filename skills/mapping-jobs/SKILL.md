---
name: mapping-jobs
description: Job map and outcome statements (direction + metric + object + context). When a team lists features instead of needs or an outcome contains a solution.
---

# Job map and desired outcomes — Tony Ulwick

Full reference: `docs/agent-kit/jtbd/00-index.md` for the map, `docs/agent-kit/jtbd/03-job-map-and-outcomes.md` for chapter 4 (III).

**Scope**: this skill owns **the job map and the writing of outcome statements**. It does not own formulating the job (`defining-core-functional-jobs`), nor prioritizing via the opportunity algorithm (not digested), nor segmentation (not digested), nor framing the product outcome (`framing-outcomes`).

**Reading postulate**: a need, in Ulwick's sense, is a **metric** — not a customer sentence (p. 187). A malformed outcome statement makes importance and satisfaction scores incomparable (p. 94).

## 1. Hard rules

1. **The job map precedes the outcomes.** Metrics are captured step by step, not out of order (p. 92-93).
2. **Eight universal steps**: define, locate, prepare, confirm, execute, monitor, modify, conclude (p. 93).
3. **Needs view, not actions.** You do not say "look at the screen" but "monitor vital signs" (p. 91).
4. **A job map is not a customer journey.** Buying, installation, maintenance, disposal are consumption jobs, handled separately (p. 91-92).
5. **No solution in the map.** It must stay true regardless of the products used (p. 92).
6. **The map describes the ideal flow**, in the most efficient order (p. 92).
7. **Structure of an outcome statement**: direction + metric + control object + context clarifier (p. 94).
8. **Five qualities**: measurable, controllable, actionable, solution-free, stable over time (p. 58, 94).
9. **Mutually exclusive.** One outcome, one metric; no rephrased duplicate (p. 51).
10. **50 to 150 outcomes** per functional job; it is a durable asset, not a project deliverable (p. 57, 93, 95).

## 2. The statement structure

```text
[direction] + [performance metric] + [control object] + [context clarifier]

Minimize    the likelihood          that music sounds distorted    at high volume
```

| Component | Vocabulary | Pitfall |
|---|---|---|
| Direction | minimize, maximize, increase, reduce | An action verb ("improve") is not a measurable direction |
| Metric | time, likelihood, quantity | "quickly" without a unit |
| Control object | what is acted upon | A feature name |
| Context | when, where, under what condition | Missing: the outcome becomes ambiguous |

## 3. The eight steps

| Step | Typical verbs |
|---|---|
| Define | plan, select, determine |
| Locate | gather, access, receive |
| Prepare | install, organize, examine |
| Confirm | validate, prioritize, decide |
| Execute | execute, transact, administer |
| Monitor | verify, track, check |
| Modify | update, adjust, maintain |
| Conclude | store, finish, close |

## 4. Decision tree

```
Does the map describe screens, clicks or features?
├─ yes ..................................... solution view: rephrase into goals (p. 91)
└─ no
   Does it describe buying, installation or maintenance?
   ├─ yes .................................. consumption jobs: separate map (p. 91-92)
   └─ no
      Is a step missing among the eight?
      ├─ yes ............................... check before adding (p. 93)
      └─ no
         Does the statement contain a solution?
         ├─ yes ............................ remove it (p. 58, 94)
         └─ no ............................. check direction, metric, object, context
```

## 5. Explicit refusals

| Request | Answer |
|---|---|
| "We use the customer journey as job map" | Refusal: that is a consumption view, not the functional job (p. 91-92). |
| "Add a step 'open the app'" | Refusal: that is an action, a solution view (p. 91). |
| "The outcome is +10% conversion" | Refusal: that is a business result, not a job execution metric (p. 94, 187). |
| "The outcome is having a search button" | Refusal: contains a solution (p. 58, 94). |
| "We have 8 outcomes, that's enough" | Refusal: a functional job has 50 to 150 (p. 57, 93). |
| "Group similar outcomes into one" | Refusal: they must be mutually exclusive, not merged (p. 51). |
| "Once the product ships, we throw the list away" | Refusal: outcomes do not change; it is a durable asset (p. 95). |
| "Prioritize the outcomes with a team rating" | Refusal: prioritization belongs to the opportunity algorithm, not digested. Do not improvise. |

## 6. Response format

```text
Job           : <statement validated by defining-core-functional-jobs>
Steps         : define | locate | prepare | confirm | execute | monitor | modify | conclude
Outcomes      : <per step, in direction + metric + object + context format>
Coverage      : <number of outcomes, steps covered, empty steps>
Off map       : <consumption jobs, financial metrics, to be handled separately>
Next step     : <prioritization by importance and satisfaction, not digested>
```

## 7. Warning signs

- A step contains a screen or product name: solution view (p. 91).
- The map looks like a buying journey: confusion with consumption jobs (p. 91-92).
- Outcomes contain "easy", "fast", "intuitive": no metric (p. 94).
- Fewer than 20 outcomes: the map was not walked step by step (p. 57, 93).
- Two outcomes say the same thing: they are not mutually exclusive (p. 51).
- The outcome changes when the product changes: it contains a solution (p. 95).
