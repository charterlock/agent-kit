# Limits, collisions and place in the kit

This file closes the folder: what the book leaves out, how it sits relative to neighboring skills, and what the pagination of this edition makes it possible to cite.

## 1. Where the book stops (p. 124-126)

The last three pages of content are pointers: `impactmapping.org/engage`, a poster (`/poster`), the site `impactmapping.org` and `gojko.net/impact` to be notified of follow-ups (p. 125-126). Adzic announces in the introduction that he wants the method to evolve with the community and that an implementation guide with case studies may follow (p. 11-12). This book is therefore an **operational manifesto**, not a reference manual.

The bibliography (p. 127-130) is useful as a map of intellectual debts. Six sources recur in the text:

| Reference | What it contributes | Cited page |
|---|---|---|
| Balic & Ottersten, *Effect Managing IT* | the InUse method of which the map is a variant | 8, 127 |
| Brinkerhoff, *The Learning Alliance* | impact maps for training, milestones refined iteratively | 8-9, 127 |
| Gilb, *Competitive Engineering* | measurability, the five measurement points, 2% iterations | 8, 84, 106, 127 |
| Matts & Adzic, *Feature Injection* | going down to money | 8, 81, 127 |
| Ries, *Lean Startup* | the build-measure-learn cycle, actionable metrics, pivots | 53, 57, 106, 129 |
| Scott, *Seeing Like a State* | the two levels of metrics and the blind spots of a focused plan | 53-55, 105, 130 |

The book itself says that "all the key good ideas are theirs" and that it has only connected them and put them in the perspective of modern software delivery (p. 8).

## 2. What the book does not give

| Gap | Practical consequence | Where the kit fills it |
|---|---|---|
| **No estimation** (cost, duration, velocity) | impossible to answer "how much" with the map; the book proposes shifting the question to value | nowhere: it is a deliberate choice (p. 74-76) |
| **No story format** | the map says a story must fit on the map, not how to write it | `user-stories` (Cohn) |
| **No developed slicing technique** | level 3 is a high-level option; moving to slices is referred to Patton and the "hamburger method" (p. 98) | `story-slicing` (Patton) |
| **No testing method** | the role of tests is defined (p. 39), not how to write them | `outside-in-tdd`, `tdd-by-example` |
| **No statistical threshold** | constraints and targets are negotiated, not calculated (p. 84) | `testing-assumptions` for thresholds in people |
| **No prioritization formula** | Kano and *purpose alignment* are only cited (p. 96) | `prioritizing-opportunities` for branch selection |
| **Nothing on maintenance** | the method is explicitly inapplicable to maintenance-mode projects (p. 38) | no skill: the case is out of scope |
| **No organizational change model** | organizational mistakes are described, not addressed (p. 109-112) | `scrum` for accountabilities, otherwise outside the kit |
| **No conflict resolution between decision-makers** | the book moves the conflict by separating goals into milestones (p. 86) | `scrum` for accountability, not for arbitration |
| **No scaling beyond two levels of maps** | a larger organization only has the vision map + milestone maps (p. 107-108) | outside the kit |

## 3. Collisions with neighboring skills

### 3.1 `framing-outcomes` — goal versus outcome

Two vocabularies overlap:

| Adzic | Torres |
|---|---|
| **goal**: business goal of the milestone, measurable, tied to money (p. 18-20) | **business outcome**: measurable business result |
| **impact**: change in an actor's behavior (p. 24-26) | **product outcome**: change in human behavior |

Arbitration: `framing-outcomes` owns the **choice** of the outcome to pursue and the negotiation with leadership (leading/lagging, health metrics); `impact-mapping` owns the **chain** goal → actors → impacts → deliverables and the session that produces it. An Adzic goal is not a Torres outcome: the former is a milestone business result, the latter a behavior change. Do not translate one into the other in an answer.

### 3.2 `testing-assumptions` — impact map versus assumption map

Both talk about assumptions, not the same ones:

- the impact map **is** a chain of causal assumptions (deliverable → impact → goal, p. 40);
- Torres's assumption map **prioritizes** assumptions by risk (desirability, viability, feasibility, usability, ethics) and chooses the smallest test.

Arbitration: `impact-mapping` names the assumptions and sets the **learning budget** (p. 97); `testing-assumptions` designs the test, sets the threshold in people and interprets the result. An impact map without a test learns nothing; a test without a map does not say which goal it serves.

### 3.3 `user-stories` and `story-slicing` — the deliverable is not the story

Adzic uses user stories as level 4 and beyond (p. 28), and provides neither format nor slicing gesture. His only rule is a **membership test**: a story that finds no place on the map probably does not belong to the current cycle (p. 66).

Arbitration: `user-stories` judges **readiness** (INVEST, Cohn smells); `story-slicing` produces the **slice**; `impact-mapping` owns the chain that justifies the deliverable's existence. A story can be ready, well sliced and serve no impact: that is a case only the map test catches.

### 3.4 `defining-core-functional-jobs` and `mapping-jobs` — job versus actor

Adzic cites Ulwick at the "How?" level: understanding the job the customer wants to accomplish rather than their product ideas (p. 24). But his map does not describe that job: it describes the **behavior change of a named actor** toward a milestone goal.

Arbitration: `defining-core-functional-jobs` and `mapping-jobs` own the job statement, the job map and measurable outcomes, independent of a particular actor; `impact-mapping` owns the actor → impact → goal link for a milestone. A job is not an actor, and a job outcome is not a map impact.

### 3.5 `prioritizing-opportunities` and `mapping-opportunities`

Adzic prioritizes **impacts** at level 2, or chooses an actor to satisfy first (p. 95-96). Torres prioritizes **opportunity branches** in a needs tree. The objects differ: an opportunity is an unresolved need, an impact is a behavior to change.

Arbitration: `mapping-opportunities` structures the needs space; `prioritizing-opportunities` chooses the branch; `impact-mapping` receives a milestone goal and decides which impacts to support first.

### 3.6 `scrum` — who decides

Adzic requires decision-makers in the room (p. 110) and one goal per milestone (p. 86). The Scrum Guide defines who is accountable for the Product Goal, the backlog and the order. Arbitration: `scrum` owns accountabilities and artifacts; `impact-mapping` owns the chain goal → impacts → deliverables. A map is neither a Product Goal nor a backlog: it can feed both, it does not replace them.

### 3.7 `use-cases` and `outside-in-tdd`

Adzic mentions base and extension use cases as levels 4 and beyond (p. 28), and defines the role of tests (p. 39) without describing either scenario or test. Arbitration: `use-cases` owns the scenario and its extensions; `outside-in-tdd` owns the acceptance test. The map says **why** a deliverable exists; it says neither **how** it behaves in its branches, nor **how** you prove that it respects them.

## 4. What this folder does not claim to be

- **A digest of the figures.** The book's impact maps are images; extraction returns only the text. The examples in `01-la-carte-et-ses-quatre-questions.md` list the nodes described by the text, not the graphic layout.
- **A digest of the bibliography.** The cited sources are flagged, not summarized. None of the bibliography books is in the kit's scope; only Cohn, *User Stories Applied*, is present elsewhere. Patton's references in the bibliography are 2008 articles, not his 2014 book.
- **A facilitation guide.** The book gives facilitation principles and mistakes to avoid (p. 109-117), not a timed agenda or facilitation scripts.

## 5. Pagination and provenance

The local file is the Leanpub version of **4 December 2014**, 140 PDF pages. Printed page 1 is PDF page 8: **printed page = PDF page − 7**. The printed book was published on 1<sup>st</sup> October 2012 (mentioned p. 132, ISBN 978-0-9556836-4-0); this electronic version may differ from the print edition by a few pages.

Two caveats:

1. **The figures are missing.** Pages 34 and 91 carry no running text; the example maps (p. 30-33) are known only through their description.
2. **Another edition will not give the same pagination.** Citing without checking the file would produce a false reference: the `scripts/verify-kit.py` check only verifies that the cited page exists within the 140 declared pages, not that it says what it is claimed to say.

The PDF is a commercial book without a redistribution license: it remains outside the repository, like the kit's other sources. Only short, attributed and paginated quotations appear in this folder.
