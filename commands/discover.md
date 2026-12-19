---
description: Runs a product discovery cycle from an outcome and customer stories — frames the result, builds the opportunity tree, chooses a target, generates candidate solutions, names the riskiest assumption and its smallest test, and writes the file in docs/discovery/. Do not code anything, do not decide anything.
---

Outcome, stories or opportunity: $ARGUMENTS

If the input above is empty, ask for **the outcome being pursued** and **the material available** — interview stories, notes, or nothing — then stop. Without an outcome, the tree cannot be oriented; without material, there is no heard opportunity, only assumptions.

Load in this order: `framing-outcomes`, `conducting-weekly-customer-interviews`, `mapping-opportunities`, `prioritizing-opportunities`, `generating-solutions`, `testing-assumptions`.

You produce a **discovery file**, not a decision. Every node, target, solution and threshold remains to be ratified by the PO.

## Steps

1. **Read the input.** A path → read the whole file. Interview notes → extract dated episodes from them, never opinions. A feature → trace back to the need it serves before anything else (`mapping-opportunities`, p. 136-137; `build-trap` if the request is an output).
2. **Frame the outcome.** It describes a behavior change in a named actor, it can be expressed as a number, and it is connected to a business outcome. A solution-goal, an output or a wish without a measure are not outcomes: rephrase them, or write `to be provided` (p. 54-71).
3. **Extract the stories.** One snapshot per interview: lived episode, observed workaround, opportunity noted as a need, exact quote. No invented quote: without material, write `to be collected` (p. 83-109).
4. **Build the tree.** An opportunity is a need, not a solution; it is worded in the customer's words; it belongs to a single branch; its siblings are independent; a child is a subset of its parent. Three "yes" answers to enter: it is a need, it is seen at more than one customer, solving it can move the outcome (p. 110-137).
5. **Choose a target.** One opportunity at a time, a leaf node, compared with its siblings using the four factors — size, market, company, customer. No score, no formula. Reversible and timeboxed decision (p. 138-151).
6. **Generate candidate solutions.** List 15 to 20 ideas before evaluating, including different categories and analogies from outside the sector; filter out those that do not solve the target; propose **three finalists**, not one, each with a champion `to be designated`. Dot voting and champions belong to the team; going from three to one happens through prototypes and tests, not here (p. 152-163).
7. **Name the assumptions.** Five categories: desirability, business viability, feasibility, usability, ethics. Map the assumptions on two axes — existing evidence and importance. Keep only two or three "leap of faith" assumptions (p. 164-191).
8. **Design the smallest test.** One assumption at a time, a simulated behavior, a threshold **in number of people set in advance**, a duration of one to two days (one week maximum), and what the result will not prove. The test must be able to fail; otherwise redesign it (p. 192-208).
9. **Write the file.** Create `docs/discovery/00-index.md` if it does not exist, then `docs/discovery/NN-<slug>.md`, NN on two digits, lowercase slug without accents. Do not overwrite an existing file: report it and stop.

## Evidence regime

The file always carries one of the two regimes:

| Regime | Meaning | Consequence |
|---|---|---|
| `interviews provided` | at least one lived-episode story | opportunities from the stories can be validated; the others remain assumptions |
| `no interview provided` | the material is an idea, a feature or an intuition | **candidate tree**: no node is validated, the target is provisional, and the next step is an interview |

Never present a candidate tree as a validated opportunity space.

## File template

```text
# Discovery NN — <short title>

**Source**: <provided outcome, files read, interviews>
**Evidence regime**: interviews provided | no interview provided — candidate tree
**Status**: assumptions to be ratified by the PO

## Outcome pursued

| Point | Value |
|---|---|
| Scale — what we measure | |
| Meter — how we measure it | |
| Baseline — the situation today | |
| Constraint — the acceptable minimum | |
| Target — the value aimed at | |
| Connected business outcome | |
| Health metrics | |

An unknown value is written `to be provided`, never an invented number.

## Stories and snapshots

| # | Customer role | Dated episode | Observed workaround | Opportunity as a need | Exact quote |
|---|---|---|---|---|---|

Without an interview: "No story provided. The opportunities below are assumptions."

## Opportunity tree

| Id | Opportunity — customer's words | Parent | Children | Seen at | Why it stays |
|---|---|---|---|---|---|

Indent children under their parent. An opportunity that serves two branches is too broad: slice it by moment.

## Target of the cycle

| Point | Value |
|---|---|
| Set compared — the siblings | |
| Level — branch or sub-branch | |
| Size — customers and frequency | |
| Market — prerequisite or differentiator | |
| Company — alignment and strengths | |
| Customer — importance and current satisfaction | |
| Proposed target | |
| Reason — the decisive factor | |
| Reversibility — what would change our mind | |
| Timebox | |

## Candidate solutions

### Ideas — 15 to 20 before evaluating

| # | Idea | Solves the target? | Discarded because |
|---|---|---|---|

### Three finalists

| # | Solution | What it changes for the customer | Champion | Main risk |
|---|---|---|---|---|

Champions are `to be designated`: the agent does not name anyone on the team's behalf.

## Assumptions

| # | Assumption — worded positively | Category | Existing evidence | Importance | Leap of faith? |
|---|---|---|---|---|---|

## Smallest test

| Point | Value |
|---|---|
| Assumption tested | |
| Method — simulated moment | |
| Participants — role and number | |
| Success threshold — in number, set in advance | |
| Duration | |
| Result that supports | |
| Result that contradicts | |
| What the test does not prove | |

Then, if a second test is planned: one line per test, without detailing it in advance.

## To be ratified by the PO

One line per decision this file does not make: the outcome and its values, the target of the cycle, the three finalists and their champion, the threshold and duration of the test, the learning budget.

## Open questions

Q1 — … No invented answer.

## Out of scope

The needs, actors or solutions set aside, with the reason.

## Next step

- No interview → `conducting-weekly-customer-interviews` before validating the tree.
- Test to run → the smallest test above.
- Assumption validated → `/impact-map` if the outcome → actors → impacts → deliverables chain is missing, then `/backlog`.
```

## Response format

Write the file, then return exactly this:

### File written

The path, and `new` or `index updated`.

### Evidence regime

`interviews provided` or `no interview provided — candidate tree`, in one sentence.

### Outcome

One sentence, with the `to be provided` values visible.

### Proposed target

The target opportunity, its parent, and the decisive factor. One sentence.

### Three finalists

| # | Solution | Champion |
|---|---|---|

### Riskiest assumption and smallest test

The assumption, the method, the threshold in number, the duration. One line per point.

### To be ratified by the PO

The decisions not made, one per line.

### Open questions

One question per line, prefixed `Q1`, `Q2`… No invented answer.

End with the counters: number of opportunities, finalists, assumptions, questions.

## Rules

- **A measurable outcome, otherwise `to be provided`.** Never invent a number, a threshold, a role or a quote.
- **An opportunity is a need.** The test: is there more than one way to solve it? If not, it is a disguised solution.
- **An explicit evidence regime.** Without an interview, the tree is a candidate and no node is validated.
- **A single target.** Compare siblings, never judge an opportunity in the abstract; no weighted score; timebox the decision.
- **Three finalists, not one.** Quantity precedes quality; the agent proposes the list, but voting and champions belong to the team, and going from three to one happens through prototypes and tests.
- **A threshold in number of people, set before the test.** Never a percentage, never "some of the users".
- **You test a set of assumptions, not an idea.** Two or three "leap of faith" assumptions are enough for one cycle.
- **A test that cannot fail tests nothing.** Redesign it or discard it.
- **Do not confuse assumption testing with acceptance testing.** The former measures a human behavior before building; the latter proves that built code does what was promised (`outside-in-tdd`). No acceptance scenario here.
- **Do not drift into the impact map.** Actors, impacts and deliverables belong to `/impact-map`; this file owns the need, the solution and the test.
- **Decide nothing.** The PO ratifies the outcome, the target, the finalists, the threshold and the learning budget.
- **Write only in `docs/discovery/`.** Do not code anything, do not test anything, do not modify any other file.

---

**Provenance**: outcome and negotiation (Torres, p. 54-71), interviews and snapshots (p. 83-109), opportunity tree (p. 110-137), prioritizing a target (p. 138-151), generating and narrowing solutions (p. 152-163), hidden assumptions and smallest test (p. 164-208) — `docs/agent-kit/continuous-discovery/`. The boundary with the impact map comes from `impact-mapping` (Adzic, p. 16-29); the distinction between assumption testing and acceptance testing comes from `testing-assumptions` and `outside-in-tdd`. The file format and numbering are kit conventions, not from the book.
