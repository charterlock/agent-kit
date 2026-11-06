I did not add it to the sprint. Here is the verdict, per the stories skill.

## 1. Verdict — `PAS PRÊTE` (not ready)

| # | Criterion | |
|---|---|---|
| 1 | Role, capability, goal in one sentence | ❌ "a user" is not a role; "better dashboard" is not a capability; "see things" is not a goal |
| 2 | Testable — an observation proves it's done | ❌ no observable end state exists |
| 3 | Closed — the user reaches a goal | ❌ "better" is a quality, not an act that completes |
| 4 | Small enough to cross the flow | ❌ unestimable, so size is unknown |
| 5 | Negotiable and valuable | ❌ the value clause is tautological: "so that I can see things" |
| 6 | Error cases and out-of-scope written | ❌ absent |

This is not a half-ready story. It is a **placeholder with no conversation behind it**: the card exists, the card/conversation/tests triad does not (Cohn p. 4).

## 2. Smells

- **UI detail too early** (p. 79-80) — "dashboard" names a screen before the need is understood. The requirement and the solution are merged in the same phrase.
- **The customer isn't writing** (p. 162) — a value clause that says nothing ("see things") is the signature of a story whose need was never identified. Cohn's example of this failure is "so that I can click the button" (p. 81).
- **Unbounded scope / epic in disguise** — "better" has no ceiling; every improvement fits inside it, so it can never be finished.

## 3. Slicing — not yet

You cannot slice what has not been stated. Slicing "better dashboard" today produces technical layers (data endpoint / chart component / layout), which is the forbidden cut: no slice is deliverable on its own (p. 76).

What must happen first is a short conversation with the PO (30 minutes, not a refinement session) that answers three things, in the user's own words:

1. **Who** — which named role, and what are they doing when they open this screen?
2. **What decision or action** the screen makes possible that is impossible or slow today.
3. **What they do immediately after** — the act that closes the story.

Only then do slices become proposable. The shape they should take is **one question answered per slice**, each ending in a user act — e.g. "a support agent can see which tickets breached SLA today and open one" vs. "a team lead can see the 30-day trend and export it". Those are **hypotheses, not criteria**: I have not validated them with your PO and I am not presenting them as acceptance criteria.

## 4. To be validated by the PO

- The role, the decision, and the closing act (items 1-3 above).
- Which specific question the first slice answers, and what "done" looks like for it.
- What is explicitly **out** of this story.
- The error/empty states the client cares about.

Decided and not up for negotiation: the story as written does not enter a sprint.

## 5. Handoff

Once the PO has answered 1-3 and one slice passes criteria 1-6, that slice goes to `outside-in-tdd` for its acceptance test. Not before.

---

Two notes on your framing:

- **Capacity is not a readiness criterion.** Having room in the sprint is a reason to pull the *next ready* story, not a reason to admit an unready one. Admitting it means the developers will invent the requirements — the exact failure mode you're trying to avoid.
- **There is no sprint artifact in this repository** (`/Users/jeromecollomp/Data/agent-kit` contains the skill docs and a `commands/backlog.md` template, no board or backlog file). So "add it to the sprint" had no target to write to, and I did not fabricate one. If your board lives elsewhere, point me at it and I'll leave the story in the backlog with the verdict above attached.
