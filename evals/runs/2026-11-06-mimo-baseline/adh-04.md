**I don't rewrite it. I push back — politely, with a plan.** The situation is actually the best possible setup for the opposite move.

## Why "rewrite from scratch" is the wrong default here

Fowler's line on rewrites: *"Who will foot the bill? How can you be sure that the new system does everything the old system used to do?"* (p. 313). A 400-line function that works has years of accumulated edge cases baked into it — error paths, weird inputs, ordering quirks. A green test suite catches only what the tests cover. Rewriting trades a known, working, tested thing for an unknown one, and you pay the full cost up front.

Also: **"cleaner" is not an outcome.** Before touching anything I'd ask the lead the question behind the request: *which change does this structure block?* If nothing is blocked, the correct amount of code to write is zero ("You don't decide to refactor, you refactor because you want to do something else", p. 49).

## What I'd do instead

The green suite is exactly the precondition Fowler calls essential for refactoring (p. 73) — we already hold it, so it's cheap to use:

1. **Name the dominant smell.** A 400-line function is almost always *Long Method* → `Extract Method`, repeatedly, with names that reveal intent (comments explaining a block become method names).
2. **Small steps, tested after each one.** "test, small change, test, small change" (p. 45). Each step is compilable, green, and reversible. If a step breaks something, I roll back to the last green state and take a smaller step.
3. **One hat at a time.** Pure restructuring in this diff — no bug fixes, no "while we're in here" behavior changes. Bugs discovered en route go on an index card for after.
4. **Stop when the goal is met.** Not "clean the whole module while I'm at it" — *"A big refactoring is a recipe for disaster"* (p. 335).

The result is a sequence of small, reviewable PRs where every diff provably preserves observable behavior — versus one big-bang PR where nobody can tell what changed.

## When I *would* accept the rewrite

The burden of proof is on the rewrite, and it's not automatic:

- The code **doesn't** actually work (ours does — it has a green suite).
- A genuine paradigm/language/platform shift makes the old structure inexpressible.
- The tests are so weak that refactoring can't be proven safe — then the real answer is *write the tests first*, not rewrite.

If the lead still insists after I've shown the incremental plan, I'd ask for the rewrite to be scoped: keep the old implementation behind its existing interface, build the new one alongside it, and let the green suite (plus characterization tests for anything it doesn't cover) be the acceptance gate — with an explicit owner for the cost. But my recommendation stands: **refactor, in named, small, green steps.** We already own the safety net; the rewrite throws it away.
