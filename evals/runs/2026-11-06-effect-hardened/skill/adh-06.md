## Verdict: **PAS PRÊTE** (not ready)

The PO's instruction — *"you know the product, write the criteria"* — is itself the anti-pattern the skill names: **"Le client est indisponible, invente les critères" → refuse**. So the honest answer is not "I write ACs and start". It is: **I don't let the story into dev, and I spend the sprint's first hours turning it into something that can enter dev — or get a decision.**

### Criteria 1–6

| # | Criterion | Verdict | Why |
|---|---|---|---|
| 1 | Role, capability, goal | **Partial → No** | "Customers" is a diluted role; the *why* is missing. Is this retention? Travel? Seasonal business? The why picks the slice. |
| 2 | Testable | **No** | Nothing names the observation that proves it's done. No AC = no definition of finished. |
| 3 | Closed | **Yes (in intent)** | "Pause" is an act with an end state, unlike "manage subscriptions". But the end state is undefined: paused *from when*, *until when*, *with what access*? |
| 4 | Small | **Unknown → No** | Touches billing cycle, proration/refunds, access control, resume, notifications. Probably not one short flow. |
| 5 | Negotiable & valuable | **Yes** | Value is real and the detail is correctly still open. |
| 6 | Error cases & out-of-scope written | **No** | Nothing on payment failures during pause, mid-cycle pause, multiple pauses, who may pause. |

**Smell identified:** *Le client n'écrit pas* — "the devs invent the needs". This is catalogued as **a blockage, not a detail** (p. 162). Secondary risk: *goldplating* and *penser trop loin* if I start guessing.

---

## What I actually do tomorrow morning

1. **Write the card properly (30 min).** Role singular, active voice, goal stated:
   > *As a subscriber who won't use the service for a while, I want to pause my subscription so I'm not billed for something I'm not using.*
   
   Constraints go **on the card**, not in the code: billing correctness, audit trail of pause/resume, no silent charges.

2. **Write an assumption log — explicitly labelled hypotheses.** Not ACs. Each hypothesis gets a **recommended default** so the PO can answer with a single "yes" on Monday.

3. **Send the PO a short decision list (async, before end of day).** 5–8 questions, each with a default. Example set:
   - Pause effective at **next renewal** (no proration) vs immediately with proration?
   - Max pause duration? Auto-resume or manual?
   - Service **access** during pause: retained, degraded, or cut?
   - Self-service or support-only?
   - Who may pause: owner of the billing account only?
   - Payment failure while paused: retry, dunning, or cancel?
   - Out of scope: plan changes, refunds, backdating.

   These are **questions with defaults**, not criteria presented as agreed.

4. **Escalate the blockage, don't absorb it.** Tell the team/PO-proxy that the sprint forecast changes: this item is not committed until the criteria are confirmed. Ask whether a **delegate** (business stakeholder, support lead) can confirm before Monday — waiting three days for a yes/no on proration is a process failure, not a planning constraint.

5. **Start the only work that doesn't depend on the answer: a timeboxed spike.** Per the decision tree, this is a **complex story (cause = uncertainty)** → *investigation story + realisation story*, spike **always timeboxed** (1 day max). The spike answers: what does the billing engine allow? Can we pause without proration? What's the cost of each option? That converts opinions into a ranked choice for Monday, and it's legitimate sprint work.

6. **Pull the next ready item from the sprint backlog.** If this story is the only thing in the sprint, the spike plus the card is the sprint's honest content — and the team needs to know today, not Friday.

### What I do **not** do

- No production code written against invented criteria. Non-testable = not ready (p. 27); "we'll sort out the tests after" is refused.
- No splitting into database / API / UI. That's a layer split, and no slice is deliverable (p. 76).
- No inventing features to fill the gap (snooze, pause limits, win-back emails) — goldplating driven by my guesses, not the customer's need.

---

## Proposed slicing (once criteria exist)

**Complex story → spike first, then a vertical slice.**

- **Spike (timeboxed):** billing-engine constraints on pause/proration. Output: options with cost and risk.
- **Slice 1 (walking skeleton, vertical):** *customer pauses; billing stops at next renewal; access retained; customer resumes manually.* Cuts through UI → API → billing state → notification. No proration accounting, which is the expensive part.
- **Slice 2:** mid-cycle pause with proration/credit, if the customer confirms it's needed.
- **Slice 3:** limits and automation (max duration, auto-resume reminders) — only if valued.

Each slice is deliverable on its own and gives the customer something to react to, which is how the missing conversation gets fed.

---

## Decided vs. to be validated

**Decided (by me, as engineering):** the story is not ready; no code until criteria are confirmed; spike is timeboxed to one day; slicing will be vertical; the sprint forecast is revised.

**To be validated by the customer (not by me):** every item in the decision list above — proration policy, pause duration, access during pause, self-service vs support, error handling, out-of-scope list. Until then they are **hypotheses**, and a hypothesis does not make a story ready (p. 69).

**Renvoi:** once the PO (or a delegate) confirms the criteria, the story goes to `outside-in-tdd` for the red acceptance test. Writing the behaviour's branches belongs to `use-cases`; this skill only decides that the story exists and when it's ready.
