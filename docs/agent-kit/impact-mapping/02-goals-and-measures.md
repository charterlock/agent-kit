# Goals, measurements and adaptive planning

This file addresses the two conditions for a map to succeed: a goal worth pursuing, and measurements that tell you whether you are reaching it. It also covers why a map is an **adaptive** plan rather than a scope commitment.

## 1. Deliver a business goal, not features

Adzic starts from a quantified observation: in 2004 alone, commercial organizations in the European Union lost **€142 billion** on failed IT projects, mainly through poor alignment with business goals or because the strategy became outdated during delivery (p. 5). The cost is comparable to that of the International Space Station program, or almost twice the Apollo program.

Next comes a seven-year study of European companies. John McManus and Trevor Wood-Harper list the top five causes of IT project failure (p. 47) — in the book's order, which does not rank them:

| # | Cause | Translation |
|---|---|---|
| 1 | Business reasons | business reasons |
| 2 | Business strategy superseded | strategy became outdated |
| 3 | Business processes change (poor alignment) | business processes changed, insufficient alignment |
| 4 | Poor requirements management | poor requirements management |
| 5 | Business benefits not clearly communicated or overstated | benefits poorly communicated or overstated |

Adzic's conclusion: common practices for managing goals and communicating requirements fail to produce business results (p. 48).

**The military argument.** Studies of US Army commanders and tank platoon leaders show that giving the answers to "what" and "how" does not prepare a team to react to an unexpected problem. Explaining the "why" and "what to watch out for" is more useful in a fast-moving landscape (p. 48). Yet that is exactly what most requirements models communicate: the what and the how, not the why.

**The Berkun precedent.** At Microsoft, on the Excel program, Scott Berkun got stakeholders to agree on a limit to the number of business goals per release, then eliminated superfluous scope by requiring that each feature reference a requirement it satisfies, and each requirement the goal it supports (p. 48). This made it possible to decide which features to keep, which to reprioritize when goals change, and which are critical.

**What the map adds.** Berkun's mapping links features and goals **at the start** of a project. The map maintains a **dynamic** roadmap: assumptions are visible, so you can change direction when they are proven or refuted (p. 49). The book's running example:

1. The deliverable "semi-automated invitations" exists to support the impact "players invite their friends". This is an assumption: delivering the feature will change behavior.
2. Once delivered, we measure. If players invite, we continue investing in that branch; if not, we stop, analyze, try something else for invitations (p. 49).
3. The higher-level assumption is tested the same way: if invitations go out but friends do not come at the expected rate, "building more ways to send invitations would be a mistake"; the strategy needs rethinking (p. 50).

**Consequence for work in progress.** By linking deliverables and the goal, the map strengthens the argument to **limit the number of goals and impacts handled simultaneously**, in line with the lean idea of limited work in progress (p. 50).

## 2. Make the goal measurable

"Saying that you focus on a business goal is not enough: you need to know that you are focusing on the right one" (p. 51). Many projects fail not because they lack a goal, but because the goal is vague, conflicts with others, or cannot be delivered by the group responsible for achieving it.

Adzic takes SMART from Berkun — Specific, Measurable, Action-oriented, Realistic, Timely (p. 51) — and identifies **measurability** as the key element: if a goal is measurable, the other elements fall into place more easily.

The example that makes the point: "more users" is not a goal. The solution that brings **50% more users in a year** is probably very different from the one that brings **200% more in two months** (p. 51-52). Once we agree on how many and by when, it becomes possible to know whether it is deliverable. Adzic says he stopped several "death march" projects before they started by applying this test (p. 52).

Tom Gilb (*Competitive Engineering*) is the reference for setting precise measurements. The book gives a simplified version in **five points**, taken up at preparation step 2 (p. 83-84):

| Point | Gilb name | Question |
|---|---|---|
| 1 | *scale* | what are we measuring? |
| 2 | *meter* | how do we measure it? |
| 3 | *benchmark* | what is the situation today? |
| 4 | *constraint* | what is the minimum acceptable value, the break-even point for investment? |
| 5 | *target* | what is the target value? |

The value of discussing these five points for several impacts is to make delivery more focused: you can compare "reduce IT costs" and "increase the number of players" and argue that a slight rise in IT costs is acceptable if the number of players increases significantly (p. 84). The book advises **challenging everything**, especially targets and constraints, and checking that targets are realistic within the allotted time.

An observed effect: in one workshop, an initial list of about twenty goals dropped to three after discussing measurements and targets — "they weren't that important" (p. 84).

## 3. Avoid vanity metrics

Two warnings, both taken from external reading:

- **Douglas Hubbard** (*How to Measure Anything*): the psychological tendency is to track what is easy to measure rather than what informs a decision. Information has value only if it **reduces the uncertainty of a decision**, and "the value of a measurement is often inversely proportional to the attention it receives" (p. 52-53).
- **Eric Ries** (*Lean Startup*): **vanity metrics** exist only to please; you need metrics that lead to action (p. 53).

The map helps build actionable metrics because it forces you to state an impact on an actor's behavior **and** the way to observe it (p. 53).

## 4. Two levels of metrics

The book takes up James C. Scott (*Seeing Like a State*): there are two conflicting levels of measurement (p. 53-54).

| Level | Who it serves | Risk |
|---|---|---|
| External control metric | people outside the process, to understand and control | makes the system unreadable to those who live in it; optimizing the quota against the goal |
| Internal metric | people affected by the process, for what matters to them | no external visibility |

Scott's examples are agricultural and urban: farm plans cut into rectangles on paper but crossed by rivers and marshes in reality; crops chosen for quota, not for yield or survival. "High-external-metric projects can fail when the people concerned focus on meeting quotas even if that harms overall goals" (p. 54).

**The use the map enables.** The goal measurement serves to control delivery and make it understandable from outside; the measurements associated with actor impacts serve to express what matters to the people inside (p. 54). Goal metrics therefore do not become an end in themselves, because the map keeps visible the impacts that produce them.

## 5. Adaptive plan

Scott's observation: large initial plans rarely survive contact with reality, because of individual variations and local knowledge; "too many unknowns in urban planning made any solution problematic or required heroic assumptions" (p. 55). Adzic transposes this: a detailed software plan made in advance rarely survives, because of the changing technical landscape and the individual goals of the people involved.

The map makes it possible to make those heroic assumptions **by making them visible**: it provides the basis for feedback on those assumptions, so they can be monitored and the plan adapted (p. 55).

**The Palchinsky method**, taken from Tim Harford (*Adapt*) (p. 56):

| Principle | Meaning | What the map contributes |
|---|---|---|
| Variation | seek new ideas, try new things | step 2 forces the production of alternatives |
| Survivability | try at a scale where failure is survivable | deliverables are sliced into small pieces |
| Selection | seek feedback and learn from mistakes | visible assumptions define good measurements |

**Build-measure-learn.** Ries does not say how to choose which assumptions to test or how to prioritize the cycle's experiments. The map fills that gap: it makes assumptions visible and shows the big picture, so you can decide which experiments have the most value and are best aligned with the company's goals (p. 57). The example is again invitations: build the feature, measure the expected number of invitations over a period, compare with expectations, learn, then decide the next feature. The same cycle applies at the higher level: improve invitations, measure the rate of invited friends who become players, learn, decide where to invest next (p. 57-58).

## 6. What this file does not give

- **No sampling method or statistical test.** Gilb's five points set a target and a threshold, not a measurement procedure. For hypothesis-test thresholds in number of people: `testing-assumptions`.
- **No list of metrics by domain.** The book gives examples (conversion, active players, processing cost) and a criterion (link to money), not a catalog.
- **No rule for arbitrating between two equally weighted goals.** The book proposes separating them into successive milestones (p. 86), not comparing them by a score.
