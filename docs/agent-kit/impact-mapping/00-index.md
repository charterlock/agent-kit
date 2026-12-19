# Impact Mapping — reading map

Working reference for agents that must **connect a business goal to deliverables**: why we are building, who must change their behavior, how we will know, and when to stop. The book is short (133 printed pages) and deliberately operational: it is a facilitation manual, not a theory of decision-making.

**Source**: Gojko Adzic, *Impact Mapping: Making a big impact with software products and projects*, Provoking Thoughts, published on 1<sup>st</sup> October 2012 (ISBN 978-0-9556836-4-0). Leanpub version of 4 December 2014. **140-page** PDF, text extractable without figures.

**Pagination**: printed page 1 is PDF page 8. Mapping **printed page = PDF page − 7**. All references (`p. 29`) point to the printed page, never to the PDF page. The book has 133 printed pages; pages 34 and 91 carry no running text (figure plate or blank page).

**Nature of the text**: impact maps are **hand-drawn mind maps**. PDF extraction loses the figures: branches are known only through the examples described in the text. This digest therefore does not reconstruct any map image by image; it reports the structure stated by the text and flags the examples for which only the nodes are cited.

**Intended audience** (p. 6-7): senior leaders who build products or deliver projects, on both the business and delivery sides — sponsors, product ownership, project or portfolio management, architecture, business analysis, quality. Adzic writes from the experience of iterative delivery and warns that the ideas benefit mostly a similar context.

**What the book is, and is not**: Adzic connects four heritages — InUse's *effect mapping* (Balic and Domingues/Ottersten), Brinkerhoff's impact maps, Chris Matts's *feature injection* and Tom Gilb's measurability — and says so explicitly (p. 8-10). He renamed his method "impact maps" so it would no longer be confused with InUse's *effect mapping* (p. 9-10). The book does not claim to invent the method; it claims to assemble it for software delivery.

## What this kit contains

| File | Sections | Content | Pages |
|---|---|---|---|
| `01-the-map-and-its-four-questions.md` | Why should you care?, What is an impact map?, Why?, Who?, How?, What?, examples | The four-level structure, the criteria for each level, two complete maps | 13-34 |
| `02-goals-and-measures.md` | Delivering business goals, Setting measurable objectives, Adaptive planning | SMART goal, actionable metrics, two levels of measurement, adaptive plan | 47-58 |
| `03-roles-and-problems.md` | The role of impact maps, Three key roles, Impact maps solve common problems | Strategic planning, quality definition, roadmap management; five ailments that a map dissolves | 35-46 |
| `04-iterative-delivery.md` | Iterative delivery, User stories, Design thinking, Effective meetings, Switch from cost to investment | What the map changes in an iterative flow, in the backlog, in workshops and in budget negotiation | 59-76 |
| `05-building-the-map.md` | Creating an impact map, preparation 1-3, mapping 1-4, measurements, Rinse and repeat | The full sequence in two sessions and seven steps, where measurements fit, the revision loop | 77-108 |
| `06-typical-mistakes.md` | Typical organisational, facilitation, mapping mistakes | Eight named mistake figures, with symptom and fix | 109-123 |
| `07-limits-and-place.md` | Where next?, bibliography, outside the text | What the book does not give, collisions with the other skills, provenance | 124-133 |

## The levels of the map

| Level | Question | What is written there | Success criterion | Page |
|---|---|---|---|---|
| Center | **Why?** | the business goal of the milestone | SMART, problem-oriented, tied to money | 18-20 |
| 1 | **Who?** | the actors who can produce, block or suffer the effect | a precise role, never "users" | 21-23 |
| 2 | **How?** | the expected behavior changes | a change relative to today, not a feature | 24-26 |
| 3 | **What?** | deliverables, features and organizational activities | high-level options, never a complete list | 27-29 |

Levels 4 and beyond exist: a high-level deliverable is later broken down into user stories, *spine stories*, base or extension use cases (p. 28). The book does not describe them; it refers to the cited methods.

## The seven steps

| Step | Name | What it produces | Page |
|---|---|---|---|
| Preparation 1 | Discover real goals | one or more candidate goals, phrased as problems | 80-82 |
| Preparation 2 | Define good measurements | the five measurement points for each goal | 83-85 |
| Preparation 3 | Plan your first milestone | a single goal for the milestone, with its thresholds | 86-88 |
| Mapping 1 | Draw the map skeleton | a few known deliverables, connected to actors and impacts | 89-91 |
| Mapping 2 | Find alternatives | as many actors, impacts and paths as possible, without criticism | 92-94 |
| Mapping 3 | Identify key priorities | the first impacts to support, chosen at level 2 | 95-96 |
| Mapping 4 | Earn or learn | level-3 deliverables, justified or budgeted for learning | 97-99 |

Then two follow-up activities: **placing measurements in the map** (four techniques, p. 100-104) and **repeating** — measure, revise assumptions, stop when the goal is reached (p. 105-108).

## Where to look for what

| Concrete question | File | Page |
|---|---|---|
| "Why a map rather than a backlog?" | `01-the-map-and-its-four-questions.md` | 13-15 |
| "What are the four questions?" | `01-the-map-and-its-four-questions.md` | 16-17 |
| "How do I write the goal at the center?" | `01-the-map-and-its-four-questions.md` | 18-20 |
| "Who do we put at level 1?" | `01-the-map-and-its-four-questions.md` | 21-23 |
| "How do I recognize an impact?" | `01-the-map-and-its-four-questions.md` | 24-26 |
| "What is the difference between impact and deliverable?" | `01-the-map-and-its-four-questions.md` | 27-29 |
| "What does a complete map look like?" | `01-the-map-and-its-four-questions.md` | 30-33 |
| "What exactly is a goal?" | `02-goals-and-measures.md` | 47-50 |
| "How do I make a goal measurable?" | `02-goals-and-measures.md` | 51-53 |
| "Which metrics should I avoid?" | `02-goals-and-measures.md` | 52-54 |
| "How do I react when the market changes?" | `02-goals-and-measures.md` | 55-58 |
| "What is the map used for in an organization?" | `03-roles-and-problems.md` | 35-41 |
| "Can the map define quality?" | `03-roles-and-problems.md` | 39-40 |
| "How do I kill scope creep?" | `03-roles-and-problems.md` | 42-46 |
| "Does the map replace user stories?" | `04-iterative-delivery.md` | 63-66 |
| "What do I say to a sponsor asking for a quote?" | `04-iterative-delivery.md` | 74-76 |
| "How do I prepare the session?" | `05-building-the-map.md` | 77-88 |
| "How do I draw the skeleton?" | `05-building-the-map.md` | 89-91 |
| "How do I avoid criticizing too early?" | `05-building-the-map.md` | 92-94 |
| "How do I choose where to start?" | `05-building-the-map.md` | 95-96 |
| "When is a deliverable justified?" | `05-building-the-map.md` | 97-99 |
| "Where do I put the numbers on the map?" | `05-building-the-map.md` | 100-104 |
| "When do we stop a milestone?" | `05-building-the-map.md` | 105-108 |
| "How many people in the room?" | `06-typical-mistakes.md` | 109-112 |
| "Who are The Jumper, The Astronaut, The Octopus?" | `06-typical-mistakes.md` | 118-123 |
| "What does this book not give?" | `07-limits-and-place.md` | 124-133 |

## Four reading paths

**Agent that must turn a list of features into a plan** — `01-the-map-and-its-four-questions.md` for the structure, then `05-building-the-map.md` for the seven steps. This is the book's path: the map first, facilitation next.

**Agent that must write or repair a goal** — `02-goals-and-measures.md`: SMART, the five measurement points, vanity metrics, the two levels of measurement.

**Agent that must facilitate a session** — `05-building-the-map.md` (sequence) then `06-typical-mistakes.md` (diagnosis). The book is explicit: without decision-makers and technical experts in the room, the exercise is useless (p. 110-111).

**Agent that must place the map among the other practices** — `03-roles-and-problems.md` and `04-iterative-delivery.md`. The map replaces neither user stories, nor tests, nor the backlog: it puts them in context.

## What the book repeats

1. **A map is a chain of assumptions, not a delivery plan.** Each line connects a cause to a supposed effect: deliverable → impact, impact → goal (p. 40, 105-106). A deliverable that supports no impact is a failure, even if it works (p. 39).
2. **Level 3 is the least important.** Adzic says it twice: do not complete it in advance, treat it as options (p. 28-29). The value of the exercise is in levels 1 and 2.
3. **One goal per milestone.** Five consecutive milestones with one goal each are better than one milestone that partially satisfies five (p. 86). Several goals at once kill focus (p. 123).
4. **Actors are precise or they do not exist.** "Users" is an explicit refusal; you go down to the individual, the persona, the role or the group (p. 22-23).
5. **Behavior reads as a change.** "Sell tickets" describes the present; "sell tickets five times faster" is an impact (p. 25).
6. **Negative impacts are mandatory.** "Who can obstruct us?" is one of the four divergence questions (p. 92); a map without a blocking branch is a named mistake, *The Optimist* (p. 121).
7. **The map is measured and revised.** Connections are assumptions; you deliver a few items, measure, continue or change branch (p. 105-107).
8. **Once the goal is reached, stop.** Even if the budget has not been spent — in fact, that is even better (p. 107).

## What the book does not give

- **No estimation technique.** No cost, duration or velocity. On the contrary, Adzic proposes replacing the cost question with that of value and investment (p. 74-76).
- **No story format or slicing.** The book refers to Cohn and Patton (p. 65, 98). For slicing: `story-slicing`; for format and readiness: `user-stories`.
- **No testing method.** The book says the role of tests is to prove that a deliverable supports a behavior (p. 39), without describing how to write that test. For acceptance testing: `outside-in-tdd`; for product experimentation: `testing-assumptions`.
- **No statistical measurement model.** Thresholds are set by negotiation (constraint and target, p. 84); the book does not say how to sample or how much confidence to place in a difference.
- **No prioritization formula.** Kano and *purpose alignment* are cited as options for "more structure", without being developed (p. 96).
- **No minute-by-minute agenda.** The only time markers are regrouping groups every 20 minutes (p. 90, 92) and a learning budget of one day to one week (p. 97).
- **Nothing for maintenance projects.** Adzic explicitly excludes this case: impact mapping is not applicable to a project in maintenance mode (p. 38).
- **No organizational change model.** Organizational mistakes are listed (p. 109-112), not addressed.
- **No scaling framework beyond two levels of maps.** For a larger organization, the book proposes a vision map whose deliverables are milestones, each with its own map (p. 107-108).

## Place in the kit

| Question | Skill |
|---|---|
| Which outcome to pursue, and how to measure it? | `framing-outcomes` |
| Which impact must change, for which actor, through which deliverable? | `impact-mapping` |
| Which assumption is riskiest, and what is the smallest test? | `testing-assumptions` |
| Is this story ready, and how should it be sliced? | `user-stories` then `story-slicing` |
| Which complete scenario, with which branches? | `use-cases` |
| Who owns this decision, and which artifact makes it inspectable? | `scrum` |
| Which acceptance test proves that the deliverable supports the impact? | `outside-in-tdd` |
| What job is the customer trying to accomplish? | `defining-core-functional-jobs` then `mapping-jobs` |

The book provides the **missing link between the goal and the backlog**: it decides neither which goal to choose (`framing-outcomes`), nor how to test an assumption (`testing-assumptions`), nor how to slice a deliverable into increments (`story-slicing`). It provides the structure that makes those three decisions possible and comparable.

## Provenance

Leanpub PDF of 4 December 2014, 140 pages, extractable text, figures absent from the extraction. The book was published in 2012 by Provoking Thoughts (ISBN 978-0-9556836-4-0, mentioned p. 132) and this electronic version dates from 2014. No full text is reproduced: quotations are short, attributed and paginated, for internal documentation purposes. The source remains outside the repository.
