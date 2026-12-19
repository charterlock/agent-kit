---
name: build-trap
description: Build trap and product strategy — output vs. outcome, strategy levels. When shipping without any metric moving, a feature has no outcome, or a roadmap is just a list.
---

# Build trap — Melissa Perri

Full reference: `docs/agent-kit/escaping-the-build-trap/` (`01-build-trap.md` for the diagnosis, `02-product-manager.md` for the role, `03-strategy.md` for the framework, `04-product-process.md` for the kata and metrics, `05-product-led-org.md` for the organization). Printed page = PDF page − 17.

**Scope**: this skill owns the question “**are we shipping value, or features?**” and the framework to answer it — build trap diagnosis, four-level strategy, product kata. It does not own metric formulation (`framing-outcomes`), the goal→actors→impacts→deliverables map (`impact-mapping`), discovery tactics (`mapping-opportunities`, `testing-assumptions`), or the build cycle (`tdd-by-example`).

**Reading premise**: a feature request without an outcome is an unexpressed hypothesis. The build trap arises when value is measured by the number of features shipped rather than by the outcome produced (p. 1, 12). The remedy is not a better list, it is a strategic framework linking each feature to a business outcome.

## 1. Hard rules

1. **Output is not outcome.** Output is what is produced (features, releases, velocity); outcome is what results when the customer problem is solved (p. 12). A progress report in “features shipped” does not say whether value is advancing.
2. **Value exists only when the problem is solved.** The customer returns value to the company only when their problem is solved (value exchange system, p. 7-9). A feature nobody uses has no value, whatever the number shipped.
3. **A strategy is a decision framework, not a plan.** A plan commits to features; a framework commits to outcomes and lets solutions change (p. 55, 62). Reciting your to-do list when asked for strategy is a sign that you have a plan.
4. **Four levels link the feature to value**: vision → strategic intent → product initiative → option (p. 75). Every build decision must be able to climb that chain; otherwise it is disconnected.
5. **Few strategic intents.** One for a small company, three for a large one. 80 intents for 5,000 people = one feature per quarter (p. 83). “Peanut buttering” (spreading strategy across too many initiatives) leads back to the build trap (p. 5, 82).
6. **You are not done when you have shipped.** The real Definition of Done is achieving the outcome; “Version 2” is the biggest lie in dev (p. 139). Success criteria are set before launch.
7. **It is not up to the customer to invent their solution.** “I want a button” is a solution, not a problem; ask why (p. 115). Fall in love with the problem, not the solution (p. 113).
8. **Rewarding shipping kills learning.** Tying bonuses to shipping forces you to build even what you know is wrong (p. 155-156). Safety to fail small is a condition for innovation (p. 159).

## 2. Decision tree — build or not?

```
Someone asks me to build a feature. Where do I start?
├─ Is the outcome named? ....................... no → go back up: which problem, for whom, which business goal?
│   └─ no articulable goal ................... the feature request is a solution without a problem → `02-product-manager` (waiter)
├─ Does the feature link to a strategy level?
│   ├─ vision / strategic intent .............. too high: it is an initiative or an option, not a feature to dictate (p. 81-82)
│   ├─ product initiative ..................... translate the business goal into a user problem (p. 85)
│   └─ option ................................. one bet among others, to experiment with (p. 85)
├─ Is the problem known? ...................... no → problem exploration (generative research, p. 111)
├─ Is the solution obvious? ................... yes (missing button) → implement and measure, no heavy experiment (p. 125)
└─ Uncertain solution ......................... experiment: concierge / Wizard of Oz / concept testing (p. 120-126)
```

**The exit question**: “what value does this feature produce, and how will we know?” If the answer is “we'll know when it ships”, you are in the build trap.

## 3. The product kata (p. 98)

The loop that replaces the “solutioning” reflex:

1. **What is the goal?** (the outcome, at the right strategy level)
2. **Where are we now?** (the current state, quantified)
3. **What is the biggest obstacle?** (the problem to address)
4. **How will we try to remove it?** (one step, not a full plan)
5. **What do we expect?** (the hypothesis, falsifiable)
6. **What happened, what did we learn?** (then back to 1)

At each turn, ask the question “**what do we need to learn next?**” (p. 98). Context decides the tool: do not over-experiment on what is not core to the value proposition (p. 99).

## 4. Warning signs

| Signal observed | Diagnosis | Action |
|---|---|---|
| “Ship by June 2018” set as a key result | an output-oriented OKR, without an outcome (p. 72) | restate it as a measurable outcome, leaving the what to the team |
| A roadmap = a Gantt chart of features promised to customers | commitment to solutions, not outcomes (p. 150) | Living Roadmap: theme, hypothesis, stage, milestones |
| “We never kill anything” | already promised commitment, frozen budget, or no right to push back (p. 172) | ask the question “what was the last product you killed?” |
| The PM talks more about the solution than the problem | an output-oriented team (p. 173) | ask for the problem being solved and the goal pursued |
| Everyone measures something, nobody achieves anything | vanity or output metrics, not linked to the business (p. 104-105) | a metric system linked to the outcome, leading + lagging |
| “Management won't let us talk to customers” | a not-product-led organization (p. 172) | escalate the rule (Chris Matts anecdote, p. 114) |
| Bonuses depend on the delivery scorecard | output incentives (p. 155) | push back with data (p. 156) |

## 5. Review checklist

- [ ] The request's outcome is named, measurable, and linked to a strategy level (vision → intent → initiative → option).
- [ ] The user problem is distinguished from the proposed solution.
- [ ] The strategy level of the decision is correct (a feature is not dictated at the vision/intent level).
- [ ] The number of strategic intents is small (one to three), not an 80-entry list.
- [ ] The right kind of experiment is chosen according to uncertainty (concierge, Wizard of Oz, concept, prototype, or direct implementation).
- [ ] Success criteria are set **before** launch, with leading and lagging indicators.
- [ ] The Cost of Delay is at least qualified (urgency × value) before prioritizing.
- [ ] “Done” is defined by the outcome achieved, not by delivery.

## 6. What the skill refuses

| Request | Response |
|---|---|
| “Here is the feature roadmap, get started” | Refuse: a roadmap is an explanation of strategy, not a list of mandates (p. 150); ask for the outcome of each theme. |
| “Management has decided, we execute” | Refuse: alignment gaps arise when solutions are handed down instead of outcomes (p. 67-68); data flows upward, not only orders (Information Physics, p. 78). |
| “We shipped 10 features this month, that's a success” | Refuse: counting features is a proxy for value, not value (p. 8); Marquetly celebrated 10 features nobody used (p. 4). |
| “I'll run an A/B test for this button” | Refuse if the problem and solution are known: implement and measure afterwards (p. 125); reserve experimentation for genuine uncertainty. |
| “The customer wants a dashboard, let's build it” | Refuse: it is a solution without a problem; ask why, then explore (p. 112). |
| “The PM is the CEO of the product” | Refuse: the PM has no authority, they influence; they own the why, the team owns the what (p. 26, 31). |
| “It's maintenance, no need for an outcome” | Refuse: all work must serve a goal; otherwise it is component work in steady state (p. 49). |

## 7. Response format

When you apply this skill, show:

1. **The request** restated as problem + outcome, or the reasoned refusal.
2. **The strategy level** it attaches to (vision / intent / initiative / option) and the link traced back up.
3. **The current state**, quantified (where are we relative to the outcome?).
4. **The main obstacle** identified, and the next step of the kata (what will we learn next?).
5. **The experiment** chosen if the solution is uncertain, with its success criterion set in advance.
6. **The build trap signals** detected in the situation, named with their page.

## 8. Limits to state, never to hide

| Limit | Practical consequence |
|---|---|
| **No operational measurement tool** | Pirate Metrics and HEART are frameworks (p. 105-106); instrumentation (Amplitude, Mixpanel, Pendo) is outside the book. |
| **No complete prioritization method** | Cost of Delay is referred to Reinertsen / Black Swan Farming (p. 137-139); the skill gives the principle, not the algorithm. |
| **No interview catalog** | Generative research is introduced (p. 111) but the mechanics refer to *Talking to Humans*. |
| **Organizational change is slow** | Escaping the build trap takes years, not a quarter (p. 168); the skill diagnoses, it does not transform the company by itself. |
| **The author's product context** | The examples (Marquetly, e-commerce, edtech) are B2C/B2B SaaS; transposing them to other industries requires creativity (p. 126-129). |
