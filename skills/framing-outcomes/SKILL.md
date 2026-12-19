---
name: framing-outcomes
description: Measurable product outcome from a business objective — outcome vs output, leading metrics. When a business metric must become actionable every week.
---

# Framing an outcome — Teresa Torres

Full reference: `docs/agent-kit/continuous-discovery/00-index.md` for the map, `docs/agent-kit/continuous-discovery/02-outcomes.md` for chapter 3.

**Scope**: this skill owns **choosing and formulating the outcome to pursue**. It does not own the opportunity map (`mapping-opportunities`), nor conducting interviews (`conducting-weekly-customer-interviews`), nor prioritizing branches to explore (chapter 7, not digested), nor slicing into stories (`user-stories`).

**Reading postulate**: an outcome is a **change in human behavior**, not a delivery (p. 54, citing Josh Seiden). If the sentence describes what the team will ship, it is not an outcome.

## 1. Hard rules

1. **An outcome describes a behavior change**, in a named actor. "Ship an Android app" is not one; "increase mobile engagement" is (p. 69).
2. **An outcome is expressed as a number**, even when we do not yet know how to measure it. Otherwise it is an intention (p. 69).
3. **One outcome per trio at a time.** Several outcomes scatter effort and move none of them (p. 68).
4. **The same outcome is held over several quarters.** Changing outcome resets the learning curve and the catch-up cost (p. 62-63, 68).
5. **A product outcome, not a business outcome.** The trio does not control revenue or overall retention; it controls what the product contributes to them (p. 59-60).
6. **A product outcome is a leading indicator of the business outcome.** If you cannot say which business outcome it precedes, the link is a belief, not framing (p. 59).
7. **A usage metric is not a discovery outcome.** It is legitimate for optimizing an already understood solution, or for a junior trio (p. 61).
8. **The outcome is negotiated.** Leadership brings the business context, the trio brings customer and technical knowledge and a credible range — never a promise of features (p. 61-63).
9. **Learning goal first, performance goal second**, when the metric is new (p. 63-64).
10. **Every outcome carries its health metrics.** A single goal without guardrails drifts (p. 69-70).

## 2. The three objects — do not confuse them

| Object | What it measures | Test | Example |
|---|---|---|---|
| **Business outcome** | The company's progress | Is it shared across several functions? | 90-day retention, revenue |
| **Product outcome** | What the product contributes to that progress | Can the trio move it alone? | Number of dogs that like the food |
| **Usage metric** | Usage of a specific feature | Do we already assume which solution to build? | Participation in the food-switch calendar |

A hierarchy, not three equals: the business outcome is the distant target, the product outcome is the
work objective, the usage metric is an optimization instrument (p. 57-61).

## 3. Decision tree — is this an outcome?

```
Does the sentence describe a delivery ("ship", "release", "migrate")?
├─ yes ..................................... OUTPUT: ask what effect it will produce (p. 69)
└─ no
   Is it a number, or can it become one?
   ├─ no .................................. INTENTION: rephrase as observable behavior (p. 69)
   └─ yes
      Is it shared with other functions (revenue, cost, market share)?
      ├─ yes ............................... BUSINESS OUTCOME: look for the product outcome that precedes it (p. 59-60)
      └─ no
         Do we already assume the solution to build?
         ├─ yes ............................ USAGE METRIC: is an outcome only if discovery is done (p. 60-61)
         └─ no ............................ PRODUCT OUTCOME: check leading, control, health metrics
```

If the result is a business outcome, the work continues: it must be linked to a product outcome
before discovery can start. This is exactly the path the tails.com team went through
(p. 54-55).

## 4. Negotiating — who brings what

| Question | Expected answer |
|---|---|
| "Which business outcome should this initiative move?" | Leadership names the outcome, not the solution |
| "Which product outcome do we believe is a leading indicator?" | The trio proposes, with the reasoning |
| "How far can we move the metric this quarter?" | A credible range, not a facade number |
| "What should be removed or added to hold this ambition?" | The trade-off is negotiated: resources or competing tasks |
| "Which solutions will you build?" | Refusal: they will come from discovery |

**The ambition trap.** Asking for stronger impact is asking for bigger bets, hence
a higher risk of failure. Saying so is part of the negotiation (p. 62).

## 5. Learning or performance?

| Situation | Goal to set |
|---|---|
| Metric new to the team | **Learning**: discover which strategies can move it (p. 64) |
| Known metric, identified strategy | **Performance**: a specific, ambitious number (p. 63-64) |
| Simple, direct task | S.M.A.R.T. works (p. 63) |
| Complex task without a strategy | An ambitious goal can degrade performance; "do your best" does better (p. 63-64) |

A learning goal is not an admission of weakness: it is what keeps you from locking yourself into
a poorly chosen metric. The tails.com team changed metric twice — 90, 30, then
5 days — before finding the right product outcomes (p. 54-55).

## 6. Explicit refusals

| Request | Answer |
|---|---|
| "Our outcome is to ship the Android app" | Refusal: that is an output. What behavior must change, and in whom? (p. 69) |
| "Our outcome is +10% revenue" | Refusal as a trio goal: that is a shared business outcome. Which product outcome precedes it? (p. 59-60) |
| "We are pursuing five outcomes this quarter" | Refusal: one at a time, otherwise none is moved (p. 68) |
| "We change outcome every quarter based on complaints" | Refusal: the learning curve starts over every time (p. 62-63, 68) |
| "Each member of the trio has their own goal" | Refusal: the outcome belongs to the trio, not to its members (p. 69) |
| "We commit to these three features to hit the goal" | Refusal: solutions come from discovery, not from outcome negotiation (p. 62) |
| "Give us a number from the first quarter on this metric" | Refusal if the metric is new: learning goal first (p. 63-64) |
| "We optimize calendar participation, that's our outcome" | Refusal if discovery is not done: that is a usage metric that assumes the solution (p. 60-61) |

## 7. Response format

```text
Outcome         : <behavior change, in which actor>
Type            : business | product | usage
Metric          : <name, current baseline, direction>
Leading for     : <which business outcome it precedes, and why>
Scope           : <segment, region, product included>
Goal            : learning | performance — <formulation>
Health metrics  : <what must not degrade>
Out of scope    : <what this outcome does not aim at>
Uncertainty     : <what we cannot yet measure or link>
```

## 8. Warning signs

- The outcome contains a product, screen or technology name: it is an output (p. 69).
- The metric is revenue or cost: it is a business outcome, not a trio goal (p. 59-60).
- The team does not know which behavior to observe: the outcome is not measurable (p. 69).
- Three "priority" outcomes: scattering is already there (p. 68).
- The number is demanded before any discovery: the cycle will be short-circuited (p. 63-64).
- No health metric: optimization can destroy the rest (p. 69-70).
- The outcome changes every quarter: the learning curve is lost (p. 68).
