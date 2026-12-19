# The map and its four questions

This file covers the heart of the book: what an impact map is, the four questions that build it, and the criterion for each level. The examples at the end (p. 30-33) serve as a test: if a proposed map resembles neither of the two, one of the four levels is wrong.

**Starting thesis.** An impact map is "a visualization of the scope and underlying assumptions, created collaboratively by technical and business leaders" (p. 16-17). It is a mind map that grows during a discussion, not a documentary deliverable. Tom Poppendieck, in the foreword, gives the best definition: "a map of assumptions that connect causes and effects" and a tool to "find the right questions", which is harder than finding good answers (p. 4).

**Why care about it.** Three advantages that the book claims over neighboring methods (p. 14-15):

| Advantage | What it changes |
|---|---|
| Collaboration | method born in a design agency, less bureaucratic than goal-oriented requirements engineering; involves business and technical people in the same room |
| Visible assumptions | alternative models do not show their assumptions; a map makes them debatable when the context changes |
| Speed | an Adzic client estimated at several months what was done in two days (p. 15) |

The book adds the underlying reason: common planning methods either assume that the world does not move during delivery or abandon any big picture, which widens the gap between sponsor and team (p. 14). The map visualizes the dynamic relationship between the plan and the world.

## 1. The four questions

| Question | Level | What we look for | What we refuse |
|---|---|---|---|
| **Why?** | center | the business goal of the milestone | a list of features |
| **Who?** | 1 | the actors who influence the outcome | "users" |
| **How?** | 2 | each actor's behavior change | a disguised feature |
| **What?** | 3 | the deliverables and activities that support these changes | a complete scope |

The order is not decorative: it is the order of the discussion. You cannot classify deliverables without impacts, nor choose impacts without actors, nor choose actors without a goal.

## 2. Why? — the goal at the center

The center answers "why are we doing this?". Adzic notes that very few people who deliver know the real business goal: it is sometimes in a vision document, more often "at the back of a sponsor's brain" (p. 18).

The success rule is twofold:

- **A goal is judged by what it allows you to decide**, not by its wording. Its purpose is to let the organization **re-evaluate the plan** when new information arrives (p. 19).
- **A goal describes a problem, not a solution.** "Goals should not be about building products or delivering project scope"; no design constraint in the definition (p. 19).

The practical criterion is **SMART** — Specific, Measurable, Action-oriented, Realistic, Timely (p. 19, repeated p. 51). Two examples given: "start selling in Brazil by March" and "increase conversion by 20% in three months" (p. 20). For a commercial product, Adzic asks for a goal "with an obvious link to money" (p. 20).

A consequence often forgotten: **success means reaching the goal, not delivering the scope**. "If a milestone delivers exactly the requested scope but misses the business goal, it is a failure" (p. 18-19). Conversely, a different scope that reaches the goal is a success.

## 3. Who? — the actors

The first level answers four questions (p. 21): who can produce the effect? who can prevent it? who consumes the product? who suffers the impact?

The definition of quality that justifies this level comes from Gerald Weinberg: "the value delivered to a person" (p. 21). If you want to deliver value, you must first know to whom.

Adzic takes up Alistair Cockburn's typology (p. 22):

| Type | Definition | Example from the book |
|---|---|---|
| Primary actor | its goal is satisfied by the system | the players of a game |
| Secondary actor | it provides a service | the anti-fraud team |
| Off-stage actor | it is interested in behaviors without benefiting from them or providing a service | regulators, senior decision-makers |

**Specificity rule.** Avoid generic categories: "users" is not an actor, because different categories have different needs and not all of them matter for a given milestone (p. 22). The descending order is: **specific individual → persona → role or job title → group or department** (p. 22-23). Examples: "Mike Smith from marketing", "under-18s with a mobile at a concert", "Apple App Store approvers" (p. 23).

**What level 1 buys.** Prioritizing work: satisfy the most important actors first (p. 22). The book notes that most requirements models completely ignore this level, then see an unknown actor emerge in the middle of the project, or an influential decision-maker stop delivery (p. 21-22).

## 4. How? — the impacts

The second level puts the actors in the perspective of the goal. Three questions (p. 24): how should the actor's behavior change? how can they help us? how can they block us?

The book relies on two neighbors: Anthony Ulwick — understanding the **job** the customer wants to accomplish rather than their product ideas (p. 24) — and Robert Brinkerhoff — aiming at the **desired change** in that job (p. 24).

The success rules (p. 25):

1. **Do not list everything an actor might want.** Only the impacts that genuinely move toward the central goal.
2. **An impact is not a feature.** No software ideas at this level: business activities.
3. **Show a change, not a state.** "Sell tickets" describes the present; "sell tickets five times faster" is an impact.
4. **Include negative or obstructing impacts.** Important actors can help or hinder in several ways.
5. **After an actor's first impact, ask what else.** An important actor can help or hinder in several ways.

Examples from the book (p. 26): "invite more friends", "buy tickets without calling the call center", "sell tickets faster".

**Why this level carries prioritization.** The hierarchy clearly shows who creates an impact and how they contribute to the goal; this is what makes it possible to decide which impacts best serve the goal and to identify risks (p. 25). Adzic insists elsewhere: business users decide better at level 2 than at level 3 (p. 61, 95).

## 5. What? — the deliverables

The third level answers: what can we do, as an organization or team, to support the required impacts? These are the **deliverables, software features and organizational activities** (p. 27).

The book's diagnosis is harsh: delivery plans are shopping lists without context, and without a justification chain deliverable → impact → goal, it is impossible to argue for or against an investment. In large organizations, this produces massive scope creep where everyone's pet features pile up (p. 27).

The success rules (p. 28):

| Rule | Book's wording |
|---|---|
| It is the least important level | "Don't try to make it complete from the start"; refine it as delivery proceeds |
| They are options | do not take it for granted that everything will be delivered |
| Stay high-level | levels 4 and beyond come later (stories, use cases) |
| Think outside software | advertising, a call center script, a reseller contract are valid deliverables |
| Never aim for the whole map | "find the shortest path through the map to the goal" (p. 29) |

Examples (p. 29): "online ticket sales", "mobile page with a purchase form", "optimize call center scripts", "sign reseller contracts".

**Consequence for quality.** If a deliverable supports no impact, it is a failure even if it works technically; it must be treated as a problem, improved or removed (p. 39).

## 6. Two complete maps

### Online gaming (p. 30-31)

| Level | Content |
|---|---|
| Goal | increase the number of active players to 1 million |
| Actors | players; advertisers |
| Impacts | recommend games to friends; post on Facebook; invite friends directly; publish ads (advertisers) |
| Deliverables | semi-automated invitations; more personalized experience; levels and achievements reached |

The pedagogical point: several impacts of the same actor are **grouped** because they contribute to the same goal — so we do not need to support all of them. That is the mechanism that lets us choose a branch rather than build everything.

### Financial transaction processing (p. 32-33)

| Level | Content |
|---|---|
| Goal | reduce transaction processing cost by 10% |
| Key assumption | cheaper IT operations would produce that saving |
| Actors | the settlement team in Germany; the traders who create orders |
| Impacts | process important exceptions faster; reduce downstream manual work; create orders that require less manual work |
| Deliverables | simplified architecture and decommissioning of old costly-to-support systems (heavy and risky); better exception reports; automatic work prioritization; straight-through processing; standardization of exception codes entered by traders |

Two lessons that the text highlights:

- **The cheapest deliverable is not software.** Standardizing exception codes and having codes entered instead of free-form notes is "a business task, not a software delivery task", potentially fast and inexpensive (p. 33).
- **A deliverable can be a costly and risky assumption.** Changing the architecture is presented as the obvious option, then immediately qualified by cost and risk; the map serves precisely to compare that branch with cheaper branches.

## 7. What this file does not say

The book provides **no drawing rule** (colors, shapes, tool). Nor does it provide a rule for choosing between two equally important actors: this is step 3 of mapping (p. 95-96) that addresses prioritization, and it remains a group decision, not a calculation.
