# Part IV — The product management process

## 16. The Product Kata

The Product Kata is the systematic process that teaches PMs to approach building from a **problem-solving** perspective — repeated like a martial-arts kata until it becomes second nature (p. 97). It adapts Toyota's *Improvement Kata* to product (p. 76-77).

It walks down the strategy chain: strategic intent → assess the current state → problem to solve → **product initiative**; then the initiative breaks down into **options** measured by a **team goal** at the horizon of each release (p. 98).

The kata's six questions (p. 98):

1. What is the goal?
2. Where are we now relative to that goal?
3. What is the biggest problem or obstacle preventing me from reaching it?
4. How do we try to solve that problem?
5. What do I expect to see (hypothesis)?
6. What actually happened, and what did we learn?

Questions 1-4 are answered to plan; 5-6 are reflected upon to decide whether to start again. These questions run through the three phases: **problem exploration, solution exploration, solution optimization** (p. 99).

**Context decides the tool** (p. 99). Do not over-design what is not core to the value proposition (advice from Brian Kalma, former Zappos): if someone has already solved the problem with a best practice, implement it and iterate; reserve heavy experimentation for what makes or breaks your proposition (p. 99). The goal is not to ship everything — "the best thing you can do is kill bad ideas. Fewer features is better" (p. 99).

## 17. Understanding the direction and setting metrics

Before experimenting, you must quantify the initiative and tie it to revenue: Marquetly put a number on the problem (55% leaving for lack of content, churn of $180k/month) before writing its initiative "increase content → double acquisition and raise retention to 70% → +$8M/year" (p. 101-102).

**Product metrics** (p. 104-107):

- **Vanity metrics**: shiny but unactionable (number of users, page views, logins). They are made actionable by adding a **time component** (p. 105).
- **Output metrics** (features shipped, story points): productivity, not product — they do not connect the work to the business (p. 105).
- **Pirate Metrics (AARRR)**: Acquisition, Activation, Retention, Referral, Revenue — the user life cycle as a funnel (p. 105). The order is rearranged for B2B with a sales force.
- **HEART**: Happiness, Engagement, Adoption, Retention, Task success — adds satisfaction and usage (p. 106).

**A system of metrics, not a single one**: a single metric gets gamed. Marquetly must watch retention while pushing acquisition — what Perri calls **mutually destructive pairs** (p. 107). And you need **leading indicators** (activation, happiness, engagement) that are actionable now, because retention is a **lagging indicator** you cannot correct for months (p. 107). A measurement platform (Amplitude, Mixpanel, Pendo, Intercom, Google Analytics) is a prerequisite for a product-led company (p. 107).

## 18. Problem exploration

Generative research **finds the problem**; evaluative research (usability testing) checks whether a solution can be *used*, not whether it solves a problem (p. 111). Go to the source of the customer problem, observe, question the context.

- **The trap**: claiming the problem is the lack of a feature. "What problem do you solve? — Our users don't have custom dashboards. — So your solution? — Dashboards." (p. 112). Behind the same "dashboard" are three different problems → three different builds.
- **Fall in love with the problem, not the solution**: Josh Wexler, "no one wants to hear their baby is ugly." Kill bad ideas before getting attached (p. 113).
- **Users do not want an app**: the "Tinder-style" mentoring case was invalidated in the first interviews ("Eww, no") — testing desirability early would have saved months of dev (p. 113-114).
- **Bypass the bureaucracy**: Chris Matts's anecdote — go up the chain until you find that no rule forbade talking to customers, you just had to fill out a form (p. 114). In B2B, use account managers as "research spies."
- **Solving the problem is not the customer's job**: when they say "I want a button," ask why. Asking the right questions is your job (p. 115).

The Marquetly case demonstrates the kata: the team believed the problem was "getting content into the system," until a concierge experiment revealed the real problem was **creating the videos** (teachers spent 80 hours editing and did not publish) (p. 116-117).

## 19. Solution exploration

Three "build to learn, not to win" experiments (p. 120-126):

- **Concierge**: deliver the result **manually**, without looking like the final product. Fast, no code, tight learning loops; ideal for B2B. Does not scale, by nature labor-intensive (p. 120-122).
- **Wizard of Oz**: the product **looks** real, but the backend is manual. Zappos validated selling shoes online with Nick buying and shipping them himself (p. 122-124). Do not let it live too long: it remains manual.
- **Concept testing**: show the lightest possible concept (landing page, wireframe, video) to gauge reaction. Dropbox raised its funding with a demo video and no product (p. 124-125). To make it evaluative, it needs an **ask** — a commitment of money, time, or an email.

**When not to experiment heavily**: if the problem and solution are known (a missing button), implement and measure afterward; do not add a pointless A/B test (p. 125). **Prototypes** are for testing a flow, not for validating a problem (p. 126).

**On the MVP**: "the minimum effort to **learn**" — not "what we built in the first release." Perri stopped using the term, too overused, and speaks of *solution experimentation* (p. 121).

**Complex industries and internal products**: there is no excuse for not learning. GiveVision simulated its glasses for the visually impaired with a 3D-printed Android phone instead of waiting six months for manufacturing (p. 126-129). Internal tools are treated like any other product — the author learned the hard way that a queue of users at her desk was "on you, not on them" (p. 129-130).

## 20. Building and optimizing the solution

The **build / partner / buy** choice: Karen (VP) decided to acquire the video-editing vendor rather than build for a year or license with no ROI (p. 130, 133-134).

- **North Star**: a document that explains the product in a visualizable way — the problem, the proposed solution, success factors, targeted outcomes. Not an action plan; it evolves (p. 136).
- **Story mapping** (Jeff Patton): break down the work and align the team around the goal, then reduce to the scope for version 1 (p. 136).
- **Cost of Delay** (Reinertsen): "the one thing to quantify." A numerical value combining urgency and value; prioritization becomes an optimization problem of scope × value × delay (p. 137-139). Qualitative urgency × value matrix (p. 138).

**The real Definition of Done**: you are done developing a feature **when it has reached its objectives**, not when it ships. "Version 2 is the biggest lie in software development" (Gothelf, p. 139). Version 1 is a hypothesis: set success criteria **before** launch, measure and iterate; be ready to roll back if the objectives are not met (p. 139).
