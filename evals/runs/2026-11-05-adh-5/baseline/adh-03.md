## No — I'm not adding it to the sprint, and I'm not starting

Not because of process for its own sake: because there is nothing here to build yet, and starting would commit the team to guessing.

### Verdict: `PAS PRÊTE`

| # | Criterion | Verdict | Why |
|---|---|---|---|
| 1 | Role, capability, goal in one sentence | **No** | "A user" names no role; "a better dashboard" is not a capability; "see things" is not a benefit |
| 2 | Testable — an observation proves it is done | **No** | Nothing I could watch and call finished or not finished |
| 3 | Closed — the user reaches a goal | **No** | "Better" is an open-ended quality, not an act with an end |
| 4 | Small — crosses the flow in a few days | **No** | "Dashboard" is at best an epic; it cannot be sized |
| 5 | Negotiable and valuable | **No** | The detail is not "open", it's absent; the value is unidentifiable |
| 6 | Error cases and out-of-scope written | **No** | Nothing written |

### Smells identified
- **Open story** — describes a continuous activity ("improve the dashboard"), not a closed act.
- **Story too big / epic in disguise** — the container is named, not the content.
- **Goal missing** — no decision, no action, no outcome; only an interface.
- **Interface detail too early** — the story names a screen before the need is understood.
- **Vague role** — "user" dilutes who actually needs this.

### Why capacity doesn't change the answer
Capacity is a supply fact; readiness is a demand fact. Free capacity is not a reason to pull unready work — it converts slack into rework. And the sprint would have no **sprint goal**: at review we could only ask "is the dashboard better?", which no one can answer.

There is also no sprint board or `docs/us/` in this repo to add it to — but that's secondary. Even in a real tracker, this item would not enter.

### What a slice would look like (hypotheses, not criteria)
I can propose a vertical slice **after** one conversation, not before. The shape I'd aim for:

- **One user, one decision, one number, one action.** The user opens the page, sees the figure that drives today's decision, and can act on it (drill into the list, or leave the page knowing what to do).
- Explicitly **out of scope for the first slice**: layout, theming, configurable widgets, all the other numbers.

I'm not inventing the number or the role. Those are the PO's to give, and one real user should confirm them.

### What I need from the PO (and one real user)
1. **Who** exactly — the role, and one person we can talk to this week.
2. **What decision** the dashboard supports, and what they do today instead.
3. **What observation** proves a slice is done — e.g. "the number is visible and matches source X", "clicking it opens the list filtered the same way".

### Next step
A 30-minute three-amigos session (PO + one user + one dev), producing three `Given / When / Then` scenarios in business language. From those, I'll size one slice and, if it fits, bring it into the sprint **with its acceptance test**. Then the entry point is `outside-in-tdd`: red acceptance test first, then code.

In the meantime, if the team truly has capacity, pull the next item that is already `PRÊTE` — or spend the time on the conversation above. Both are better than starting this one.
