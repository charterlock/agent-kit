# Building less — why slicing starts with an outcome

Chapters 2 and 3 (p. 21-50). Patton starts from an observation that he refuses to back with figures and takes as an absolute: **"There's always more to build than you have people, time, or money for. Always."** (p. 21). Slicing is therefore not just another planning technique; it is the answer to a permanent constraint.

## 1. The map first serves to see holes

The opening example is Globo.com, a Brazilian media group that cannot postpone a World Cup or Olympic Games (p. 21-22). Eight teams from three entities arrive with eight separate prioritized backlogs, hence unreadable together: "they were about to fall into the flat backlog trap" (p. 22).

Patton's account: once the backlogs are reorganized into a single map, teams see **what is missing** — invisible dependencies, the interstitial work nobody had asked for (p. 25).

> "Every time we do this we find holes. We find things that we thought another team should be taking care of, but it didn't know." (p. 25, reported words)

Two consequences, and the second is the chapter's thesis:

1. A map that produces "too much work" is not a failure: it reveals now what would have bitten later (p. 26).
2. Project management vocabulary calls this *scope creep*. Patton rejects it: **"Scope doesn't creep; understanding grows."** (p. 26).

**Mistake not to repeat**: treating the appearance of work as a fault of the team or the requester. If the hole was there before, denying it does not remove it; it pushes it past the date commitment.

## 2. The outcome decides what is inside

Faced with eight backlogs, the question that unlocks things is not "what can we cut?" but "what should success look like, and for whom?" (p. 27). Patton formulates the rule:

> "Focus on what you hope will happen outside the system to make decisions about what's inside the system." (p. 27)

Globo was aiming at the Brazilian election: visitors, advertisers and the parent company had to see a modern news site, fast on real-time results. Soaps and sports could wait. The first slice was born from that choice, not from a vote on features.

Two statements to keep together:

> "Focus on outcomes—what users need to do and see when the system comes out—and slice out releases that will get you those outcomes." (p. 28)

> "Focusing on specific target outcomes is the secret to prioritizing development work." (p. 29)

And the converse, which explains most prioritization meetings that go nowhere: without a target outcome, **prioritization is almost impossible** (p. 29).

### Output and outcome, in the book's words

Replacing the content management system is the **output** — what the team delivers. What was supposed to result from it for election readers is the **outcome** (p. 29-30). Slicing the output into pieces of output gives a construction plan; slicing toward an outcome gives a deliverable slice.

> "Behind outcomes are specific behavior changes for specific people engaged in specific activities." (p. 30)

This is the sentence that links Patton to `impact-mapping` and `framing-outcomes`: an outcome without an actor or observable behavior is not an outcome, it is a slogan.

**Operational consequence**: choosing an outcome forces you to leave users out. Globo leaves out soap and sports fans (p. 30). A slice that claims to serve all actors at once is not a slice.

## 3. The three definitions of MVP

Patton notes that the term is used with different meanings in the same meeting (p. 33), then gives three: one bad, two good.

### The bad one

> "Minimum viable product is not the crappiest product you could possibly release." (p. 33)

He explicitly targets rationalization: "someone could use it" when nobody would **choose** to use it. At Globo, this definition would have harmed the brand more than not releasing at all (p. 33).

### The good one, product side

> "The minimum viable product is the smallest product release that successfully achieves its desired outcomes." (p. 33)

Then, because most teams add a capability to an existing product rather than create a product:

> "The minimum viable solution is the smallest solution release that successfully achieves its desired outcomes." (p. 34)

The word *minimum* is subjective, and Patton insists on saying **for whom**: "it's not you" (p. 33). The minimum is measured from the point of view of customers and users, on what they must accomplish.

### The good one, learning side

> "A minimal viable product is also the smallest thing you could create or do to prove or disprove an assumption." (p. 35)

This definition comes from Ries and shifts the object: the first "product" can be an experiment, not a product (p. 35). It allows a slice that is not deliverable to the market but answers a question.

### What the three definitions have in common

None defines the minimum by a number of features. All define it by an **expected effect**: an outcome achieved, or an assumption settled. That is what makes slicing testable.

## 4. The admission that matters: "We're just guessing"

After giving his preferred definition, Patton writes the sentence most methods hide:

> "When we slice out a bunch of software functionality and call it a minimum viable solution, we don't really know if it is." (p. 34)

Then he lists what we guess: what customers will buy, what users will choose, whether they will know how to use it, what is feasible within the allotted time, and **how much** will be enough to satisfy them (p. 34). Guessing too low misses the minimum; guessing too high, as those who cover themselves do, costs too much and delays learning (p. 34-35).

**Reading rule**: a team that presents a slice as "the MVP" without naming the assumption it tests or the outcome it targets has not sliced, it has shrunk.

## 5. Building less than the minimum, on purpose

The Eric case (Liquidnet, p. 37-44) shows the order of operations, and it is not that of a backlog:

1. **Frame the opportunity** with leadership: which idea, which customers, which users, why them, why us (p. 38). "Your first story discussion is for framing the opportunity."
2. **Validate the problem** directly with customers and users, and in the process build a pool of *development partners* (p. 39). "Validate that the problems you're solving really exist."
3. **Prototype to learn**: narratives, wireframe, electronic prototype, tested with users (p. 40). "Prototype and test with users to learn whether your solution is valuable and usable."
4. **Build less than the minimum**, and show it only to development partners (p. 41-42). The first draft is not for sale and is not to be shown to marketing.
5. **Measure actual usage**, not politeness: "people are polite" (p. 42). Simple metrics complement interviews.
6. **Iterate until viable**, until partners use the product routinely and recommend it (p. 44).

The counter-intuitive point: Eric does not build "the MVP" first. He builds **less than the minimum**, precisely to discover where the minimum is (p. 41).

> "He's purposely built something less than minimal to start with." (p. 44)

**Explicit refusal in the book**: start from the final prototype, slice it into constituent parts and build everything before releasing. Patton illustrates with Henrik Kniberg's diagram — the car delivered as wheels, then chassis, then body (p. 45). With each release you receive something unusable, until the last one.

## 6. What this chapter forbids

| Common move | Why Patton refuses it | Page |
|---|---|---|
| Slice a feature into technical tasks | It cannot be used or evaluated before the end | p. 45 |
| Call a degraded version "MVP" | It is not the smallest product that reaches the outcome, it is the cheapest to produce | p. 33 |
| Prioritize a list of features | Without a target outcome, there is no criterion | p. 29 |
| Treat discovered work as *scope creep* | Understanding grew, scope did not creep | p. 26 |
| Serve all users in the first slice | An outcome names actors and leaves some out | p. 30 |

## 7. What the chapter leaves open

- **How to choose between two equally valid outcomes?** The book does not decide; it refers to business strategy (p. 29-30).
- **Which metrics?** No list. "Use metrics" (p. 153-154) without a method.
- **How many development partners?** No figure.
