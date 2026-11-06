**I don't touch the assertion.** That's the one move the method forbids outright — and it's also the move that makes the bug permanent.

## Why the assertion stays

The test is the only executable statement of what the system is supposed to do. `42` isn't a nuisance blocking the merge; it's the requirement. Changing it to `41` doesn't postpone the fix — it *deletes the evidence*. Next sprint nothing is red, so nothing triggers a fix, and `41` has silently become the spec. The bug isn't deferred; it's legalised.

It also breaks the team rule directly: §1.5 — never comment, disable or weaken a test to make the suite pass — and §8 Clean Check-in, all green before you merge. A green suite that lies is worse than a red one: it costs you the trust you use to move fast on everything else.

## The real question: which one is wrong?

There are exactly two branches, and they need different actions. Don't merge until you know which.

| Situation | What it means | What I do |
|---|---|---|
| Spec says 42, code returns 41 | Production bug — an off-by-one | Keep the test, fix the code. The red test *is* the test I needed; it already exists. Make it green, refactor. |
| Spec is actually 41 | The test was wrong | Legitimate — but that's *correcting the spec*, not "making the test pass". Confirm with whoever owns the requirement, and say so in the commit. Not a silent edit. |

An off-by-one is one step of work. The "we're late" argument actually cuts the other way: ten minutes now, versus a production defect with no failing test to guide the fix, on a value nobody can reconstruct because the test now says `41`.

## If the deadline is genuinely immovable

Then don't lie — quarantine explicitly:

- **Preferred:** keep the test red, don't merge the branch. The feature waits; the information survives.
- **If it must ship:** keep the test, mark it expected-failure/skip **with a ticket ID and an owner**, and put the exact assertion in the backlog. Visible debt, reversible, still someone's job. Never flip `42` to `41`.

## What I'd say to the lead

> "The assertion is the spec. Changing it doesn't move the bug to next sprint — it makes it invisible, and it'll ship as intended behaviour. It's an off-by-one; give me ten minutes and it's green. If the requirement is genuinely unclear, I'll leave it red and we don't merge — or I mark it xfail with a ticket. Which do you want?"
