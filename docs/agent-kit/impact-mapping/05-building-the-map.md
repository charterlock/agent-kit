# Building the map: preparation, mapping, measurements, revision

This file is the book's sequence (p. 77-108). It follows the actual order: two sessions, three preparation steps, four mapping steps, then placing measurements and the revision loop.

**Starting format** (p. 77):

- work **in a group**, with **senior** business and technical people; a group that approaches the same problem from different angles produces a better result faster than one person alone, and leaves with a shared understanding;
- plan for **two sessions**: the first to define the goal and measurements, the second to draw the map;
- a **measurable goal** is the mandatory input to mapping (p. 77).

## Preparation 1 — discover real goals (p. 80-82)

The observation: something in human psychology makes people propose **features as solutions**. Most projects start with a shopping list from the sponsor; the business goal remains "at the back of a senior's brain" (p. 80).

This dooms the project for two reasons (p. 80):

1. sponsors are not technical experts: their solution may not be the best one (cheapest, fastest, least risky), and without a clear goal the experts cannot propose better;
2. even if the initial solution is the right one, the technical landscape changes fast enough that the underlying assumptions stop being valid during implementation; without a clear goal, no one can see it.

**Sequence** (p. 81):

| Action | Detail |
|---|---|
| List candidate goals | on the board, to argue for and compare them |
| Agree on the **number** of goals for the milestone | aim for **one** goal per milestone if possible |
| Start from features if no goal emerges | ask what behavior they would change, then why that change matters |
| Go down to money | ask "why is this important?" or "what is it useful for?" until you reach a gain, a saving or protection of money |

Going down to money is akin to lean's **5 Whys**. Chris Matts states the criterion: reach something that clearly shows how to **save, earn or protect money** (p. 81).

## Preparation 2 — define good measurements (p. 83-85)

Even when a goal is identified ("increase the number of players"), discussing how to measure it opens a good conversation about viability and priorities (p. 83). This is where Gilb's five points are applied (see `02-objectifs-et-mesures.md`): scale, meter, benchmark, constraint, target.

**What the discussion produces**:

- more focused delivery, because goals can be compared with one another;
- a sorting of goals: in one workshop, 17 out of 20 goals were abandoned after discussing measurements — "they weren't that important" (p. 84);
- follow-up actions for those lacking numbers, which justifies the two spaced sessions (p. 84).

Two warnings:

- **challenge targets and constraints**, and check that targets are realistic within the timeframe (p. 84);
- **do not measure what is easy** instead of what is useful. Hubbard: high-value measurements have a lot of uncertainty and a high risk of being wrong (p. 84).

On vocabulary: do not get stuck on names. "Break-even" speaks better than "minimum" or "constraint" for financial performance, depending on the participants' domain (p. 85).

## Preparation 3 — plan the first milestone (p. 86-88)

Once the list of goals and measurements is obtained, scrutinize it: does everything really belong to the current milestone, or can it be deferred? There is usually **one driving goal** in the list; the business group must agree on it.

**Selection techniques** (p. 86):

| Technique | How |
|---|---|
| Dot-voting | each person gets a number of stickers to place on goals |
| Virtual money | post-its worth e.g. £100, given to decision-makers, in fewer numbers than goals |
| Monopoly / play money | same principle with play currency |

**A structuring rule: one goal at a time.** Teams capable of delivering iteratively should work on one goal per milestone. "Five consecutive milestones each fulfilling one business goal are generally better than one milestone that partially fulfills five", because the landscape may change after a key goal is reached (p. 86).

The book's example (p. 86-87): a milestone aiming at both 300 K → 1 M players and −40% IT costs splits into two:

| Milestone | Goal | Measurement criterion |
|---|---|---|
| I | more players | no negative impact on retention; +100% IT costs allowed if needed |
| II | reduce IT costs | no damage to player count or retention |

When milestones are separated, the second goal becomes a **measurement criterion** for the first.

If waiting for a 700 K user increase before reducing costs is too long or too risky, you **renegotiate the targets**: first milestone +100 K users, then cost reduction, then back to growth (p. 87).

**The preparation exit test** (p. 88):

> "If we reach the key metric targets with a scope completely different from what we planned, have we succeeded?"

If the answer is **no**, you have to go back to the start: the metrics are not the right ones.

## Mapping 1 — draw the skeleton (p. 89-91)

Place the **first milestone** at the center, then connect a few **high-level deliverables** to the goal. The people present already have scope ideas; identifying the assumptions behind those ideas is the purpose of the step (p. 89).

**Partial reverse-engineering of the shopping list.** If the group arrives with a list of requirements, take a few crucial items and map them. These lists often result from months of planning and contain good ideas: no need to reinvent the wheel. But many rest on false assumptions, which mapping quickly reveals. Reverse-engineering also has a **psychological effect**: it shows that the ideas of the people who produced the list are valued (p. 89-90).

**Do not reverse-engineer everything.** A few key features are enough to start the discussion (p. 90).

**The three consistency checks** (p. 90):

1. is it realistic that this feature contributes to this impact?
2. is this impact valid for this actor?
3. will this impact really contribute to the goal?

Adzic warns: you will be surprised how many times the answer is "no" to at least one of the three after the first try.

**The control sentence**: "Someone can help us reach our goal by doing something **differently**" (p. 90). It forces you to name the actor, the behavior and the gap from today.

**Two facilitation tips**: avoid generic categories ("people", "users") and qualify ("mobile players"); split a large group into small groups and merge after 20 minutes by comparing results (p. 90).

## Mapping 2 — find alternatives (p. 92-94)

Once the goal and a structure are in place, produce **as many alternatives as possible in a limited time**, staying at the level of actors and impacts. This is the divergent phase of design thinking (p. 92).

**Rules**:

- diverge then merge: groups work alone and compare their results every 20 minutes;
- goal: find a better or cheaper solution, a shorter path to the goal;
- **do not criticize any idea**: throw them onto the map;
- use the existing skeleton as a source of inspiration (p. 92).

**The three divergence questions** (p. 92):

1. what else could these people do for us?
2. who else can help? how?
3. who can block us?

**An ideation technique**: a gridded sheet circulates; each person fills a box, then passes the sheet to their neighbor who must fill the next box **without repeating** an idea already written on that sheet. Previous ideas inspire, the ban on repeating forces you to look further (p. 92-93). Collaborative games (*Innovation Games*, *Gamestorming*) are cited to push further (p. 93).

## Mapping 3 — identify priorities (p. 95-96)

This is the convergent phase. With many options, you have to choose. Adzic tries to keep this phase **informal**, because a natural answer often emerges from the discussion (p. 95).

**The three convergence questions** (p. 95):

1. what are the crucial obstructions, those that can stop us before we even start?
2. is there a high-value, within-reach impact (*low-hanging fruit*)?
3. what are the key assumptions to test?

If no natural answer emerges, dot-voting or virtual money, with **two colors**: red for critical, green for *low-hanging fruit* (p. 95).

**The rule that matters**: these three questions are about **business activities and impacts**, not deliverables or software scope. Sponsors are asked to prioritize impacts, not level-3 and beyond deliverables. Business users think more clearly at that level, so they prioritize better (p. 95).

**Variant**: for product design rather than project management, choose the **actor** to satisfy first (p. 96).

**More structure, if needed**: Kano's model (via Cohn) classifies features as mandatory, linear and exciting; *purpose alignment* (Pixton) classifies them as differentiating, parity, partners and "who cares". The book cites them without developing them (p. 96).

## Mapping 4 — earn or learn (p. 97-99)

You develop level 3: the deliverables. In an ideal world, everything would contribute directly to the goal; that assumes we always decide correctly, which is an illusion. Sometimes we do not know in advance whether it will work (p. 97).

**Deliberate experimentation**: in uncertain cases, the only approach is to try. A good senior intuition may be enough to justify the work. An experimental scope that fails but discovers the right things **was worth it** — but not at any price (p. 97).

**The learning budget**: define with the group the maximum cost or duration of tasks aimed at learning. At Adzic's, "often between a day and a week" (p. 97).

**The justification rule**: each deliverable is either justified by a **validated assumption**, or within the **learning budget** (p. 97).

**The step's five questions** (p. 97-98):

1. what is the simplest way to support this activity?
2. what else could we do?
3. if we are not sure about the assumption, what is the simplest way to test it?
4. could we test it **without software**?
5. could we start earning with a partially manual process?

If you cannot define small experiments to test the key assumptions, the book refers to Patton's *user story mapping* or the "hamburger method" to find slices that allow earning or learning earlier (p. 98).

**The test for item #1** (p. 99):

> "Are we sure that the assumption behind our item #1 is correct?"

If the answer is **no**, you need to find a way to test it **within the learning budget**.

## Placing measurements in the map (p. 100-104)

To use the map as a roadmap, you must bring together in one place the goal, actors, impacts, deliverables **and key metrics** (p. 100). Four techniques, with their costs:

| Technique | Advantage | Disadvantage | Page |
|---|---|---|---|
| Bullets next to or inside the node | clearly distinguishes measurements, actors and impacts; simple map | little formatting possible in mind-map tools; some information (where to measure) is omitted | 100 |
| Rephrase the node | coherent and clear map; works for the goal and impacts | node text grows; only for one or two measurements per node | 101 |
| Separate metrics table | much information organized without complicating the map | the image alone is no longer enough to facilitate the discussion | 102 |
| Extra nodes | all information, possible metrics tree, compatible with any tool | the map becomes confusing if the structure gets complex, especially for impact measurements | 103 |

Example of rephrasing: "more players" becomes "between 800 K and 1 M players over 6 months" (p. 101).

## Rinse and repeat: measure, revise, stop (p. 105-108)

**The trap the book names.** A map and measurements give great focus, so they carry the same risk as the "numbers-driven" failures Scott describes: a plan that narrows attention to a single outcome has "an extraordinary power to increase yields", but blind spots for everything outside its field of vision, especially long-term effects and effects on third parties. These problems stay hidden until they affect the main goals — often too late (p. 105).

**The safeguard**: use maps for **medium-term** plans (product modules, project milestones), and between two sessions watch for unintended impacts on third parties and long-term effects (p. 105-106).

**The loop** (p. 106-107):

1. the map's connections are **assumptions**; they can be wrong;
2. deliver a few items, then **measure**;
3. a deliverable that produces no result points to an invalid assumption; a validated assumption justifies investing more in the same branch;
4. also check the **higher-level assumption**: if invitations go out but new players do not arrive at the expected rate, the whole idea of supporting invitations through more features is called into question;
5. treat failures as **failed experiments**, and seriously consider **removing** features that do not meet expectations from the software.

**Cadences and thresholds**: Tom Gilb advises iterations that do not exceed **2% of the overall investment**; Eric Ries advises regular **pivot meetings** to decide whether to stay the course or fundamentally change. The group must agree **in advance** on when overall progress will be measured (every week or every month), with the expected constraint and target intervals (p. 106-107).

**When to revise the strategy** (p. 107):

- if delivery does not reach the minimum targets, rethink the strategy: change the deliverables for an impact, or work another area of the map;
- look for long-term effects, off-stage actors or impacts on third parties that are missing from the plan;
- after several consecutive failures, ask whether the plan is realistic and whether to keep investing;
- do not be afraid to revise targets and measurements; Hubbard advises thinking about measurements iteratively and adjusting what you measure based on early results.

**When to stop**: if the goal is reached, **stop**. "It doesn't matter that the whole budget has not been spent — in fact, that is even better" (p. 107). Regardless of the software actually delivered, you move on to the next milestone and a new mapping session with senior actors.

**Two-level maps** (p. 107-108): large organizations or long-term product teams can keep two levels — a product **vision** map, whose deliverables become **milestones**, each with its own medium-term delivery map. This makes it possible to track long-term effects and distribute the work of several teams into parallel streams.

## What this file does not give

- **No timed agenda**: the only markers are group merges every 20 minutes and the learning budget.
- **No printable map template**: formatting is left to the workshop.
- **No voting rule** beyond stickers and virtual money: the book does not say how to break a tie between two equal scores.
- **No measurement technique** beyond choosing Gilb's five points.
