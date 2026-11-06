## Short answer

I don't rewrite it. I push back once, with a question, and then offer the incremental path. A 400-line function that works, behind a green suite, is the best possible starting position for refactoring — and the worst possible thing to throw away.

## Why "rewrite from scratch" fails the skill's own test

- **"It will be much cleaner" is not a driver.** Fowler: *"You don't decide to refactor, you refactor because you want to do something else"* (p. 49). Cleanliness is not an observable outcome; "this function blocks change X" is.
- **A rewrite leaves two questions unanswered** (p. 313): *Who pays for it?* and *How do you know the new version does everything the old one did?* The green suite answers the second only for the behaviors it actually asserts — not for the whole 400 lines.
- **400 lines is a counter, not a verdict.** *"No set of metrics rivals informed human intuition"* (p. 63). Length is a smell only once it blocks a specific change.
- **"Big refactoring is a recipe for disaster"** (p. 335). A big rewrite is the same bet with worse odds.

## What I actually do, in order

**1. Ask for the blocked change.**
> "What change are we trying to make that this function makes hard? And when?"

If the answer is "nothing, it's just ugly" — no slot, no work. If the answer is real (a new case, a new caller, a test that's painful to write), that names the target and the stopping point.

**2. Audit the net before touching anything.**
Green ≠ sensitive. I check that the suite actually fails when the behavior breaks: coverage of the 400 lines, and ideally mutation testing on that zone. If the suite only covers the happy path, the first "step" is characterization tests — and that's a hat change, declared as such, not smuggled into the refactor.

**3. Diagnose, then name the refactoring.**
Long method with explanatory comments → `Extract Method`. Temporaries in the way → `Replace Temp with Query`. Behavior sitting away from its data → `Move Method`. Whatever it is, it gets a name in the commit. An unnamed diff is suspect.

**4. Small steps, compiled and tested after each one.**
`test, small change, test, small change`. If a step goes red, I don't debug forward — I go back to the last green configuration and replay smaller. One refactoring per commit, each one reversible.

**5. Stop when the blocked change is unblocked.**
Not "while I'm in there". Unfinished-but-green ships; uncertain gets reverted.

## What I say to the lead

> "Rewriting from scratch means we can't prove the new one does what the old one did, and we pay twice. Let me spend two hours extracting the parts that are actually in the way of [the real change]. If after that the function still blocks us, we'll have a much better case — and a characterization suite we'd need for a rewrite anyway."

## The one legitimate rewrite path

If the design is genuinely a dead end (wrong framework, wrong language, no seam anywhere), it's not a refactoring, it's a re-engineering project, and it gets run like one:

- freeze the current behavior into characterization tests first,
- build the new implementation behind the same interface (strangler fig),
- migrate call sites incrementally,
- run both in parallel until they agree,
- delete the old path only after.

That is a budgeted decision with an owner and a proving ground. "Rewrite it, it'll be cleaner" is neither.

**Not done, and noted rather than hidden:** I haven't seen the function or the test suite, so I can't name the dominant smell or claim the net is adequate. Both are the first two things I'd check.
