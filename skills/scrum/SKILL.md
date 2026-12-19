---
name: scrum
description: Scrum Guide — accountabilities, events, artifacts, Definition of Done. When asked who owns a decision or whether a ritual is mandatory.
---

# Scrum — Schwaber & Sutherland (2020 Guide)

Full reference: `docs/agent-kit/scrum/` (`01-theory-values-team.md` for accountabilities, `02-events.md` for events, `03-artifacts.md` for artifacts, `04-limits-and-placement.md` for limits).

**Scope**: this skill owns **the attribution of decisions within the Scrum framework** — who is accountable, in which artifact, during which event, and what makes the decision inspectable. It owns neither story splitting (`user-stories`), nor acceptance testing (`outside-in-tdd`), nor product outcome (`framing-outcomes`), nor architecture (`architecture-practice`).

**Reading premise**: Scrum is a **container**, not a project management method. The guide defines what is mandatory and leaves tactics to context (p. 1, 3). It is **immutable**: applying only part of it gives something other than Scrum (p. 13). This skill serves to settle an accountability and refuse a corruption — not to invent the missing procedure.

## 1. Division of labor — who judges what

| Question asked | Skill |
|---|---|
| Who owns this decision, and which artifact makes it inspectable? | this skill |
| Is this story ready, and how should it be split? | `user-stories` |
| Is this work too big — where and how should it be cut? | `story-slicing` |
| Which product outcome to pursue, and how to measure it? | `framing-outcomes` |
| What job is the customer trying to get done? | `defining-core-functional-jobs` then `mapping-jobs` |
| How to write this behavior as a complete scenario? | `use-cases` |
| Which acceptance test proves it is done? | `outside-in-tdd` |
| Which unit test to write now? | `tdd-by-example` |
| Which architecture structures to document? | `architecture-practice` |
| What does the system do when a dependency fails? | `resilience` |

## 2. Hard rules

1. **Three accountabilities, one team.** One Scrum Master, one Product Owner, Developers; no sub-teams or hierarchies (p. 5).
2. **The PO is one person, not a committee.** They are accountable for maximizing value and managing the Product Backlog; they may delegate work, never accountability (p. 5-6).
3. **The SM decides neither the backlog order nor the tasks.** They are accountable for establishing Scrum and for the team's effectiveness; they serve the team, the PO, and the organization (p. 6-7).
4. **Developers decide how.** They select items with the PO, plan the work and decompose it; no one else tells them how to turn items into Increments (p. 8-9).
5. **The team is self-managing.** It decides internally who does what, when, and how (p. 5).
6. **The Sprint lasts one month or less.** A new Sprint starts immediately after the previous one (p. 7).
7. **During the Sprint, no change endangers the Sprint Goal; quality does not decrease.** Scope may be clarified and renegotiated with the PO (p. 7-8).
8. **Only the PO can cancel a Sprint** whose Sprint Goal has become obsolete (p. 8).
9. **The Sprint Goal is finalized before the end of Planning** (p. 8).
10. **Each artifact carries its commitment**: Product Goal for the Product Backlog, Sprint Goal for the Sprint Backlog, Definition of Done for the Increment (p. 10).
11. **An item that does not meet the DoD can be neither delivered nor presented** at the Sprint Review; it returns to the Product Backlog (p. 12).
12. **The Sprint Review is not a release gate.** An Increment may be delivered before the end of the Sprint (p. 12).
13. **The framework is immutable.** Removing an event, an accountability, or an artifact means no longer doing Scrum (p. 13).

## 3. Decision tree — who owns this decision?

```
Which decision is at stake?
├─ Product value, backlog order, clarity of items
│  └─ PRODUCT OWNER (p. 5-6)
│     ├─ a committee wants to decide .................. refuse: one person, not a committee (p. 6)
│     └─ the PO delegated the drafting ............... they remain accountable (p. 6)
├─ Sprint content, delivery plan, estimation
│  └─ DEVELOPERS (p. 8-11)
│     ├─ the PO imposes the selection ................ negotiate, do not impose (p. 8)
│     └─ the SM decomposes the tasks ................. refuse: only Developers decide how (p. 9)
├─ Scrum adoption, impediments, holding events
│  └─ SCRUM MASTER (p. 6-7)
│     ├─ the SM assigns tasks ........................ refuse: the team is self-managing (p. 5)
│     └─ the SM arbitrates priorities ................ refuse: that is the PO (p. 5-6)
├─ Sprint cancellation
│  └─ PRODUCT OWNER, alone (p. 8)
├─ Quality: is this item done?
│  └─ DEFINITION OF DONE (p. 12)
│     ├─ no DoD exists ............................... the team creates one (p. 12)
│     ├─ an organizational DoD exists ................ it is a minimum (p. 12)
│     └─ several teams on one product ................ same DoD for all (p. 12)
└─ Question outside the framework (estimation, splitting, discovery, architecture)
   └─ say "the guide does not say" and refer to the competent skill (§ 1)
```

## 4. The three accountabilities

| Accountability | Owns | Does not own | Page |
|---|---|---|---|
| **Developers** | The Sprint plan (Sprint Backlog), quality through the DoD, daily adaptation toward the Sprint Goal, professional mutual responsibility. | Backlog order, defining value, Sprint cancellation. | 5 |
| **Product Owner** | Maximizing value, the Product Goal, creating and clarifying items, their order, backlog transparency. | How the work is done, estimation, the DoD, facilitating events. | 5-6 |
| **Scrum Master** | Establishing Scrum, the team's effectiveness, removing impediments, holding events within their timebox, coaching the PO and the organization. | Backlog order, task assignment, value decisions. | 6-7 |

**The delegation rule**: the PO may delegate work, not accountability (p. 6). An agent receiving a delegation must therefore give the decision back to the PO, not declare itself the owner.

## 5. The five events

| Event | Purpose | Who | Timebox (one-month Sprint) | Output | Page |
|---|---|---|---|---|---|
| **Sprint** | Container; turn ideas into value. | Whole team | 1 month or less | An Increment | 7-8 |
| **Sprint Planning** | Why, what, how. | Whole team; the PO prepares important items. | 8 h max | Sprint Backlog | 8-9 |
| **Daily Scrum** | Inspect progress toward the Sprint Goal, adapt the plan. | Developers; PO and SM as Developers if they work on items. | 15 min | Actionable plan for the next day | 9 |
| **Sprint Review** | Inspect the outcome, determine adaptations. | Team + key stakeholders. | 4 h max | Adjusted backlog, including next steps | 9 |
| **Sprint Retrospective** | Increase quality and effectiveness. | Scrum Team. | 3 h max | Useful changes, possibly in the next Sprint Backlog | 10 |

**What the guide does not give**: no formula for reducing timeboxes for a shorter Sprint — only "usually shorter" (p. 9, 10). Do not invent a proportion.

## 6. The three artifacts and their commitments

| Artifact | Commitment | Question | Accountable | Page |
|---|---|---|---|---|
| **Product Backlog** | **Product Goal** | Toward which future state of the product? | Product Owner | 10-11 |
| **Sprint Backlog** | **Sprint Goal** | Why is this Sprint valuable? | Developers | 11 |
| **Increment** | **Definition of Done** | Is this item really done? | Developers | 11-12 |

**Three distinctions to hold**:

- **Product Goal** = long-term objective of the product (p. 11); **Sprint Goal** = single objective of a Sprint (p. 11); **DoD** = quality threshold for an Increment (p. 12).
- **Increment ≠ release**: an Increment may be delivered before the end of the Sprint; the Review is not a release gate (p. 12).
- **"Ready" (backlog) ≠ "ready" (story)**: the guide only says an item is ready if it fits within a Sprint (p. 10-11). INVEST is an addition from `user-stories`, not a Scrum rule.

## 7. Warning signs

| Signal | What the guide opposes | Page |
|---|---|---|
| A committee validates the backlog order. | The PO is one person, not a committee. | 6 |
| The SM assigns tasks or arbitrates priorities. | The team is self-managing; order belongs to the PO. | 5-6 |
| The Daily is a report to the manager. | 15 minutes for the Developers, structure chosen by them, plan for the next day. | 9 |
| The Review is a presentation or a release gate. | Working session; the Review is not a gate. | 9, 12 |
| The Retrospective is dropped or produces no change. | It closes the Sprint; the most useful improvements are addressed as soon as possible. | 10 |
| The DoD is lowered to finish the Sprint. | Developers must conform to the DoD; a non-conforming item cannot be presented. | 12 |
| The Sprint Goal is missing or rewritten every day. | It is finalized before the end of Planning; scope is negotiated without affecting it. | 8, 11 |
| A manager cancels the Sprint. | Only the PO has that authority. | 8 |
| Two teams on the same product have different DoDs. | They must define and respect the same DoD. | 12 |
| Events are skipped "to save time". | Each event is a formal opportunity; missing them loses inspection and adaptation. | 7 |

## 8. Review checklist for a Scrum setup

1. Are the three accountabilities assigned to **people**, not committees or groups?
2. Is the PO **one single person**, and are their decisions visible in the backlog order?
3. Do the Developers really decide **how**, selection, and estimation?
4. Is the SM in service of the team, the PO, and the organization — without deciding on their behalf?
5. Does the Sprint last **one month or less**, and is the Sprint Goal finalized at Planning?
6. Do the five events take place, with their participants and their timeboxes?
7. Does the Daily produce an **actionable plan for the next day**, not a status report?
8. Is the Review a **working session**, not a presentation or a release gate?
9. Does the Retrospective produce **named** changes, not just observations?
10. Does each artifact carry its commitment: Product Goal, Sprint Goal, DoD?
11. Is the DoD explicit, respected, and identical for all teams on the same product?
12. Is any part of the framework removed or replaced? If so, it is not Scrum (p. 13).

## 9. Explicit refusals

| Request | Response |
|---|---|
| "The steering committee decides the backlog." | Refuse: the PO is one person, not a committee (p. 6). |
| "The SM decides who does what." | Refuse: the team is self-managing (p. 5); Developers plan how (p. 9). |
| "We keep the events but drop the accountabilities." | Refuse: the framework is immutable; part of it is not Scrum (p. 13). |
| "The Review validates the release to production." | Refuse: the Review is not a gate; an Increment may be delivered before the end of the Sprint (p. 12). |
| "We'll present the unfinished item." | Refuse: an item not meeting the DoD can be neither delivered nor presented; it returns to the backlog (p. 12). |
| "Give me a backlog template, story points, and a velocity." | Refuse to attribute them to the guide: it defines neither format, nor estimation, nor velocity (p. 8, 10-11). |
| "Give me the timebox formula for a two-week Sprint." | Refuse: the guide only says "usually shorter" (p. 9, 10). |
| "How should this story be split?" | Refer to `user-stories` (readiness) and `story-slicing` (move); the guide does not address splitting (p. 10-11). |
| "How should acceptance criteria be written?" | Refer to `outside-in-tdd` and `user-stories`; the guide does not define them. |
| "How do we scale to eight teams?" | The guide only says to reorganize into cohesive teams sharing the same Product Goal, backlog, and PO (p. 5); it provides no framework. |
| "Add a rule that is not in the guide but works." | Present it as a practice, never as a Scrum rule (p. 1, 13). |

## 10. Response format

For any accountability or Scrum conformity question:

1. **The decision at stake**, restated in one sentence.
2. **The accountable party**: Developers, Product Owner, or Scrum Master — with the quote and page.
3. **The artifact and event** that make the decision inspectable, if any.
4. **The conformity verdict**: `IN THE FRAMEWORK`, `OUTSIDE THE FRAMEWORK`, or `THE GUIDE DOES NOT SAY`.
5. **What is missing or being diverted**, named without invention.
6. **The referral** to the competent skill if the question is outside the framework.

Never present a team practice as a Scrum rule, nor a commercial framework as a prescription of the guide.

## 11. What this skill does not do

- It does not split stories: `story-slicing` (move) and `user-stories` (readiness).
- It does not write acceptance criteria: `outside-in-tdd`.
- It does not choose the product outcome: `framing-outcomes`.
- It does not decide architecture: `architecture-practice`, `clean-architecture`.
- It provides neither estimation, nor velocity, nor release plan: the guide does not define them (p. 8, 10-11).
- It does not replace reading the guide: it refers to its pages and refuses to fill its gaps.
