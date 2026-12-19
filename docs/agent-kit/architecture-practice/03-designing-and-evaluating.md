# Designing and evaluating an architecture

Chapters 20 (p. 289-307) and 21 (p. 309-327).

## ADD — Attribute-Driven Design

> Design—including architectural design—is a complex activity. […] A systematic method provides guidance in performing this complex activity so that it can be learned and capably performed by mere mortals. (p. 289)

ADD transforms **architectural drivers** into **structures** (p. 289-290). Drivers include ASRs, but also the main functionality, constraints, architectural concerns and the design purpose (p. 289).

### Context first

Before designing, delimit the system: a **context diagram** shows what is inside, what is outside, and which external entities interact (p. 290).

### Seven steps

| Step | Content |
|---|---|
| 1. **Review the inputs** | design purpose, main features, quality scenarios, constraints, concerns (p. 292) |
| 2. **Set the iteration goal** | choose a subset of drivers to satisfy in this iteration (p. 292-293) |
| 3. **Choose the element to refine** | decompose, combine or improve an existing element (p. 293) |
| 4. **Choose the design concept(s)** | tactics, patterns, reference architectures, third-party components (p. 293) |
| 5. **Instantiate the elements, allocate responsibilities, define interfaces** | a pattern does not prescribe the number of layers or the contracts (p. 294) |
| 6. **Sketch the views and record the decisions** | otherwise structures designed in a meeting are lost (p. 294-295) |
| 7. **Analyze the current design** | check the iteration goal and the achievement of drivers (p. 295-298) |

Steps 2 to 7 form an iteration; a **round** contains several (p. 291).

### The architectural backlog

The drivers form a **design backlog**: the round is finished when each item has received a decision that addresses it (p. 292).

### Step 4 is the hardest

> Choosing the design concept(s) is probably the most difficult decision you will face. (p. 293)

One must identify plausible concepts, then **choose between the alternatives** (p. 293).

### Step 5 is where the real decisions happen

Choosing "layers" says neither how many layers nor which dependencies are allowed. Instantiating means deciding the number, responsibilities and **interfaces** — the contract by which elements exchange (p. 294).

## Evaluating an architecture

> Evaluation as a risk reduction activity. (p. 309)

An evaluation does not say whether the architecture is "good" in the abstract: it identifies **risks** with respect to quality requirements (p. 309-310).

### Who evaluates

| Actor | Role |
|---|---|
| evaluation team | 3 to 5 people, external to the project, without conflicts of interest (p. 313) |
| project decision makers | project manager, client; **the architect always participates** (p. 313) |
| stakeholders | 10 to 25 for a large system; they provide the scenarios (p. 314) |

> A cardinal rule of architecture evaluation is that the architect must willingly participate. (p. 313)

### ATAM outputs

1. a concise presentation of the architecture (one hour maximum);
2. the articulation of business goals;
3. prioritized quality scenarios;
4. **risks** and **non-risks**;
5. **risk themes** (systemic weaknesses);
6. the mapping between architectural decisions and quality requirements;
7. **sensitivity points** and **trade-off points** (p. 314-315).

Definitions that matter:

- **risk**: a decision likely to have an undesirable consequence with respect to a quality requirement (p. 314);
- **non-risk**: a decision judged safe after analysis (p. 314);
- **sensitivity point**: a decision that has a marked effect on a quality response (p. 315);
- **trade-off**: two quality responses sensitive to the same decision, one improving while the other degrades (p. 315).

### The four phases

| Phase | Content | Typical duration |
|---|---|---|
| 0 | partnership and preparation | a few weeks, informal |
| 1 | evaluation with decision makers | 1 to 2 days |
| 2 | evaluation with stakeholders | 2 days |
| 3 | follow-up and report | 1 week |

From Table 21.2, p. 316.

### The nine steps

1. present the ATAM;
2. present the business goals;
3. present the architecture;
4. identify architectural approaches;
5. build the utility tree;
6. analyze the approaches against the highest-ranked scenarios;
7. brainstorm and prioritize new scenarios with stakeholders;
8. analyze these scenarios;
9. present the results (p. 316-321).

**The checkpoint**: in phase 2, if the stakeholders' scenarios differ sharply from the architect's utility tree, that is already a risk — the disagreement concerns what matters (p. 320).

### The analysis template

The book proposes a template that makes the analysis verifiable (p. 319):

```
Scenario #: ...          Attribute: ...
Environment: ...         Stimulus: ...       Response: ...
Architectural decisions | Sensitivity | Trade-off | Risk | Non-risk
Reasoning: ...
```

### Lightweight evaluation (LAE)

Internal, peer-based version, repeated regularly (p. 324). Same concepts as ATAM, but many steps can be omitted or shortened (p. 324-325):

- duration of a few hours to a day;
- led by the project architect;
- focused on **what changed** since the previous review;
- the utility tree already exists and is updated.

## What these chapters require of a HLD

1. **An iterative method**, not a one-shot design (p. 291).
2. **One goal per iteration**, explicit (p. 292).
3. **Every decision recorded** with the alternative rejected (p. 294-295).
4. **An evaluation** against scenarios, not tastes (p. 309).
5. **Named risks**, not a verdict of "good architecture" (p. 314).
