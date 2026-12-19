# Pattern 1 — Deriving scope from goals (ch. 5)

## The idea

The F-16 was requested to reach Mach 2-2.5; when asked *why*, the army answered "to be able to escape combat". The design that was retained never exceeded Mach 2, but it won through agility — a better and cheaper solution than what was requested (p. 65-66).

Most business users present their **requirements as solutions**, rarely as goals or problems. The dangerous trap: believing that "the customer is always right" and that their request is set in stone (p. 66).

> If you get the scope wrong, the rest is just painting the corpse. (p. 66)

A scope is already a solution. Successful teams **go back up to the real problem**, then collaborate to design the solution — including the scope. "The hardest single part of building a software system is deciding precisely what to build" (Fred Brooks, cited p. 67).

## Understanding the "why" and the "who"

A user story has three parts: "as a __ I want __ so that __". Understanding **why** something is needed and **for whom** is the key to evaluating a proposed solution (p. 68).

The road sign case (Peter Janssens, p. 68-69): a local Access database per country, manual merges, a call for bids of **€100,000** for a web application, four months selecting a vendor. On the eve of the go/no-go, an engineer asks the *problem*: "your problem is that you waste time merging, for ten users, on data that changes once a year". Solution: add the database to the Citrix server. Cost: zero.

## Where does value come from?

Understanding where value comes from helps prioritization. Rob Park's team (US insurer) raises the discussion to the feature level and asks "how much is that worth, put a dollar value behind it": 25% of calls were about proof of insurance, so generating the PDF saved measurably (p. 69). Raising to the goal level also makes it possible to abandon story estimation in favor of measuring cycle time (p. 70).

## Starting from expected outputs

When goals are vague, start from the system's **outputs**: why are they needed, and how can the software provide them (p. 70). Sabre wrote acceptance tests against the domain layer before the customer saw the UI; four months later, when the UI arrived, the customer thought differently and the domain had to change — "report-first" avoids this rework (p. 70-71).

## Influencing scope without controlling it

Even without controlling scope, you can influence what gets built (p. 72-74):

- **Have developers supply the story's "I want"** (the *when*: when business users trust the team). Business users give the "as a" and the "so that", the team provides the solution (p. 71-72).
- **Ask how it would be useful** — rather than "why", which can sound like a challenge and put the other person on the defensive. The Stuart Ervine case: a performance improvement request turned out to be a painful manual calculation; the team automated the calculation, cheaper than the request (p. 73).
- **Ask for an alternative solution**: "what would you do differently if the system didn't provide this feature?" (Christian Hassa, p. 73-74).
- **Do not look only at the lowest level**: splitting into fine-grained stories without keeping a higher-level view loses sight of when you are done. You need a **hierarchical** backlog: fine specs prove the logic in pieces, a higher-level acceptance test proves everything works together (p. 74).
- **Reorganize into feature teams** that deliver complete features end to end, so you can discuss expected outputs (p. 75).

## What the book does not cover

Emerging techniques — **feature injection**, **effect mapping**, **user story mapping** — are mentioned as leads to explore, not described (p. 76). The kit covers them elsewhere (`impact-mapping` for effect mapping, `story-slicing` for story mapping).
