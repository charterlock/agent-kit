# The three artifacts and their commitments

> "Scrum's artifacts represent work or value. They are designed to maximize transparency of key information. Thus, everyone inspecting them has the same basis for adaptation." (p. 10)

Each artifact carries a **commitment** that makes it inspectable:

| Artifact | What it represents | Commitment | Question it answers | Accountable | Page |
|---|---|---|---|---|---|
| **Product Backlog** | An emergent, ordered list of what is needed to improve the product. | **Product Goal** | Toward what future state of the product are we going? | Product Owner | 10-11 |
| **Sprint Backlog** | The Sprint plan: why, what, how. | **Sprint Goal** | Why is this Sprint valuable? | Developers | 11 |
| **Increment** | A concrete, usable step toward the Product Goal. | **Definition of Done** | Is this item really done? | Developers | 11-12 |

> "These commitments exist to reinforce empiricism and the Scrum values for the Scrum Team and their stakeholders." (p. 10)

An artifact without its commitment is no longer a Scrum artifact: it remains a list, a plan, or code, but it no longer provides the common basis for inspection and adaptation.

## 1. Product Backlog

> "The Product Backlog is an emergent, ordered list of what is needed to improve the product. It is the single source of work undertaken by the Scrum Team." (p. 10)

| Property | What the guide says | Page |
|---|---|---|
| **Emergent** | The list evolves; it is not fixed in advance. | 10 |
| **Ordered** | Order is a decision, not an alphabetical or date sort. | 10 |
| **Single source** | It is the only source of work for the Scrum Team. | 10 |
| **Ready** | An item is ready for selection at Planning when the team can finish it within **one Sprint**. | 10-11 |
| **Refinement** | Continuous activity: breaking down and clarifying items, adding description, order, and size. | 11 |
| **Size** | The Developers who will do the work are responsible for the estimate; the PO may influence them by helping to understand and choose trade-offs. | 10-11 |

> "Product Backlog items that can be Done by the Scrum Team within one Sprint are deemed ready for selection in a Sprint Planning event. They usually acquire this degree of transparency after refining activities." (p. 10-11)

**What "ready" means here — and only here**: the item fits in one Sprint. The guide speaks neither of INVEST, nor of acceptance criteria, nor of user value. Those criteria come from `user-stories` (Cohn, ch. 2 and 7) and must not be presented as Scrum rules.

**What the guide does not say**: who writes the items, at what level of detail, or in what form. It says that the PO is accountable for their creation and clarity (p. 6), and that the Developers estimate them (p. 10-11).

## 2. Product Goal

> "The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against. The Product Goal is in the Product Backlog. The rest of the Product Backlog emerges to define "what" will fulfill the Product Goal." (p. 11)

| Rule | What the guide says | Page |
|---|---|---|
| **Nature** | A future state of the product, a target for planning. | 11 |
| **Location** | In the Product Backlog. | 11 |
| **Role** | The rest of the backlog emerges to define **what** will fulfill that objective. | 11 |
| **Horizon** | Long-term objective of the team. | 11 |
| **One at a time** | The team must fulfill **or abandon** one objective before taking on another. | 11 |
| **Product** | A vehicle to deliver value, with a clear boundary, known stakeholders, and well-defined users or customers; it may be a service, a physical product, or something more abstract. | 11 |

**Consequence**: a backlog without a Product Goal is a list of tasks without a target. The guide makes the Product Goal the commitment of the Product Backlog (p. 10-11); removing it means removing the basis for inspection.

## 3. Sprint Backlog

> "The Sprint Backlog is composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what), as well as an actionable plan for delivering the Increment (how)." (p. 11)

> "The Sprint Backlog is a plan by and for the Developers. It is a highly visible, real-time picture of the work that the Developers plan to accomplish during the Sprint in order to achieve the Sprint Goal." (p. 11)

| Rule | What the guide says | Page |
|---|---|---|
| **Content** | Why (Sprint Goal), what (selected items), how (actionable plan). | 11 |
| **Ownership** | A plan **by and for** the Developers. | 11 |
| **Updating** | Updated throughout the Sprint as the team learns. | 11 |
| **Level of detail** | Detailed enough to inspect progress at the Daily Scrum. | 11 |

**Consequence**: a Sprint Backlog imposed by the PO or the SM contradicts the text. The PO may negotiate scope with the Developers (p. 8, 11), but the delivery plan belongs to the Developers (p. 9, 11).

## 4. Sprint Goal

> "The Sprint Goal is the single objective for the Sprint. Although the Sprint Goal is a commitment by the Developers, it provides flexibility in terms of the exact work needed to achieve it. The Sprint Goal also creates coherence and focus, encouraging the Scrum Team to work together rather than on separate initiatives." (p. 11)

| Rule | What the guide says | Page |
|---|---|---|
| **Creation** | Created during Sprint Planning, then added to the Sprint Backlog. | 11 |
| **Finalization** | Must be finalized before the end of Planning. | 8 |
| **Commitment** | A commitment by the Developers. | 11 |
| **Flexibility** | The exact work to achieve it may change. | 11 |
| **Negotiation** | If the work differs from what was expected, the Developers collaborate with the PO to negotiate scope **without affecting the Sprint Goal**. | 11 |
| **Coherence** | It encourages the team to work together rather than on separate initiatives. | 11 |

**Difference from the Product Goal**: the Product Goal is the long-term objective of the product (p. 11); the Sprint Goal is the single objective of one Sprint (p. 11). A Sprint Goal that copies the Product Goal says nothing about this Sprint; a Sprint Goal that does not contribute to it is a separate initiative.

## 5. Increment

> "An Increment is a concrete stepping stone toward the Product Goal. Each Increment is additive to all prior Increments and thoroughly verified, ensuring that all Increments work together. In order to provide value, the Increment must be usable." (p. 11-12)

| Rule | What the guide says | Page |
|---|---|---|
| **Additive** | Each Increment adds to all previous ones and is verified so that the whole works together. | 11-12 |
| **Usable** | To provide value, it must be usable. | 12 |
| **Several per Sprint** | Several Increments may be created within a Sprint. | 12 |
| **Presentation** | The sum of the Increments is presented at the Sprint Review. | 12 |
| **Early delivery** | An Increment may be delivered to stakeholders before the end of the Sprint. | 12 |
| **Not a gate** | "The Sprint Review should never be considered a gate to releasing value." | 12 |
| **Threshold** | Work is part of an Increment only if it meets the Definition of Done. | 12 |

**Consequence**: the Review is not a release committee. If the DoD is met, the Increment may be delivered before the Review (p. 12). The Review inspects the outcome and adapts what comes next; it does not "approve" delivery.

## 6. Definition of Done

> "The Definition of Done is a formal description of the state of the Increment when it meets the quality measures required for the product." (p. 12)

> "The moment a Product Backlog item meets the Definition of Done, an Increment is born." (p. 12)

| Situation | What the guide requires | Page |
|---|---|---|
| The item meets the DoD | An Increment is born; it may be delivered and presented. | 12 |
| The item does not meet the DoD | It can be **neither delivered nor even presented** at the Sprint Review; it returns to the Product Backlog. | 12 |
| The DoD is part of the organization's standards | All Scrum Teams must follow it **at a minimum**. | 12 |
| There is no organizational standard | The Scrum Team must create a DoD suited to the product. | 12 |
| Several teams work together on one product | They must define and respect **the same** DoD. | 12 |
| The Developers | They are required to conform to the DoD. | 12 |

The DoD creates transparency: it gives everyone a shared understanding of what was accomplished in the Increment (p. 12). That is why a vague DoD ("code written", "works on my machine") does not fulfill its function: it does not allow distinguishing what is done from what is not.

**What the guide does not say**: the content of the DoD. It lists neither tests, nor code review, nor documentation, nor performance criteria. Those elements are to be decided by the team (or by the organization, as a minimum), not imported from a template.

## 7. Four confusions to avoid

1. **Product Goal ≠ Sprint Goal ≠ DoD.** The first is a future state of the product (p. 11); the second is the objective of one Sprint (p. 11); the third is the quality threshold of an Increment (p. 12). Confusing them produces either a backlog without a heading, a Sprint without an objective, or an unfinished Increment.
2. **Increment ≠ release.** The guide says that an Increment **may** be delivered before the end of the Sprint (p. 12); it does not define release, deployment, or going to production. The Review is not a release gate (p. 12).
3. **"Done" ≠ "code written".** An item that does not meet the DoD cannot be presented (p. 12). Code written but not verified is not an Increment.
4. **"Ready" (backlog) ≠ "ready" (story).** The guide says that an item is ready when it fits in one Sprint (p. 10-11). Cohn's readiness (INVEST, testability, slicing) is an addition of the kit, not a Scrum rule.

## 8. Explicit refusals

| Request | Response |
|---|---|
| "Add a Definition of Ready to the guide." | Refuse to attribute it to the guide: it only defines "finishable within one Sprint" (p. 10-11). A Definition of Ready is a team practice, to be flagged as such. |
| "The PO can delegate their accountability to the project manager." | Refuse: they may delegate the work, but remain accountable (p. 6). |
| "We'll present the unfinished item at the Review anyway." | Refuse: an item that does not meet the DoD can be neither delivered nor presented; it returns to the backlog (p. 12). |
| "The Review authorizes deployment to production." | Refuse: the Review is not a release gate; an Increment may be delivered before the end of the Sprint (p. 12). |
| "Lower the DoD to finish the Sprint." | Refuse: the Developers must conform to the DoD (p. 12); lowering it to pass is a violation of transparency (p. 3-4). The guide does not provide an "end-of-Sprint DoD". |
| "Give me the backlog item format." | The guide does not provide it. Refer to `user-stories` for the story, `use-cases` for the scenario. |
| "How many Increments per Sprint?" | The guide says "several may be created" (p. 12) without setting a number. Do not invent a quota. |
