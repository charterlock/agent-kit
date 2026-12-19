---
description: Turns a business objective or a list of features into an impact map — measurable objective, actors, helping and blocking impacts, deliverables as options, learning budget and stop criterion. Do not decide anything, do not code anything.
---

Objective or scope: $ARGUMENTS

If the input above is empty, ask for the business objective — or the list of features behind the request — then stop. Without an objective, there is no map.

Load the `impact-mapping` skill before answering. If the input is a list of features, trace back to the behavior they would change, then to money (p. 80-81). If the input is a solution-goal ("deliver the new portal"), rephrase it as a problem to solve (p. 19).

You produce a **map of assumptions**, not a decision: every link between two levels remains to be ratified by the PO.

Return exactly this:

## Milestone objective

One sentence: the problem to solve, for whom, with the link to money (save, earn, protect). If the objective remains vague, say so and list what is missing — do not invent a number.

## Measures

| Point | Value |
|---|---|
| Scale — what we measure | |
| Meter — how we measure it | |
| Baseline — the situation today | |
| Constraint — the acceptable minimum | |
| Target — the value aimed at | |

An unknown value is written `to be provided`, never an invented number.

## Actors

| Actor | Type (primary / secondary / offstage) | Why they weigh on the objective |
|---|---|---|

Precise roles only: never "users" or "people" (p. 22-23).

## Impacts

| Actor | Impact — observable change | Direction (helping / blocking) | Proposed priority |
|---|---|---|---|

Each impact reads as a gap from today ("sell five times faster", not "sell"). At least one blocking branch: who can prevent delivery? (p. 25, 92)

## Deliverables (options)

| Deliverable | Supported impact | Justification: validated assumption, or learning budget |
|---|---|---|

High-level deliverables, never a story. At least one non-software option is examined (manual process, script, contract, advertising); if none holds, say why (p. 28, 97-98).

## Learning budget and stop criterion

- **Learning budget**: maximum duration or cost accepted to learn (p. 97).
- **Stop criterion**: which result, by which date, and what is done if the minimum target is missed (p. 107).

## To be ratified by the PO

The decisions this map does not make: the objective, the targets, the constraints, the choice of impacts to support first. One line per point.

## Out of the map

What the map does not cover: discarded impacts, actors not retained, long-term or third-party effects to watch (p. 105-106).

## Next step

- Assumption no. 1 not validated → `testing-assumptions` to design the smallest test.
- Assumption validated → `/refine-us` on the first deliverable.
- Several objectives → split into milestones before going further (p. 86).

## Rules

- **One objective per milestone.** Several objectives: propose splitting into milestones, with a measurement criterion for each (p. 86-87).
- **An impact is a behavior, not a feature.** A screen, a click or a product name at this level is a level error (p. 25).
- **Deliverables are options**, never a promised scope; do not aim at the whole map, only at the shortest path to the objective (p. 29).
- **Do not fill level 3 in advance.** About ten deliverables are enough to decide; the rest comes at delivery (p. 28).
- **No estimate of cost, duration or velocity**: the question shifts to value and investment (p. 74-76).
- **Do not prioritize deliverables**: impacts or actors are prioritized (p. 95).
- **A maintenance project is out of scope**: refuse and say so (p. 38).
- **Invent nothing.** A number, actor or impact not provided remains an assumption or a `to be provided`.
- Do not code anything, do not modify any file: the output goes back to the PO, then to `/refine-us` or `testing-assumptions`.

---

**Provenance**: Why/Who/How/What structure (p. 16-29), Gilb's five measurement points (p. 83-84), learning budget (p. 97), stop criterion and revision (p. 105-107), refusal of solution-goals (p. 19), of maintenance (p. 38), of prioritizing deliverables (p. 95) and of estimation (p. 74-76) — `docs/agent-kit/impact-mapping/`. The output format is a kit convention, not from the book.
