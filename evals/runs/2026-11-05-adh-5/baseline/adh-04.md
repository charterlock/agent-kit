## Short answer

I'd decline the rewrite as stated, and propose a third option: prove the tests actually protect the function, then refactor it green-to-green, in small named steps, until the change that motivated the request becomes cheap. "Cleaner" is not a measurable outcome, and a green suite is not the same thing as a sensitive suite.

## Why the green suite doesn't license a rewrite

Fowler is blunt about this (p. 313): a rewrite leaves two questions unanswered — *who pays for it*, and *how do you know the new system does everything the old one did*. A 400-line function that survived in production has accumulated knowledge in exactly the places that look ugliest: the odd `if`, the special case for one client, the null check nobody remembers adding. Tests rarely encode that knowledge at the same resolution. A passing suite usually proves the happy paths, not the twenty edge cases that were fixed in production over two years.

So the green bar tells me *the function works*. It doesn't tell me *the suite would notice if I broke it*. Those are different claims, and the rewrite is betting everything on the second one.

## What I'd actually do

1. **Ask what change is blocked.** You don't refactor because code is ugly; you refactor because you want to do something else (p. 49). "Rewrite it, it'll be cleaner" has no blocked change behind it, which means no stopping condition and no way to know when we're done. If the lead names a real next change — new rule, new caller, unbearable cycle time — that's the target.
2. **Test the tests before trusting them.** A 400-line function needs a sanity check: branch coverage, and ideally mutation testing on the critical branches. If mutants survive, the suite is theater and the very first move is characterization tests — a separate hat, a separate commit, no production change.
3. **Refactor one named step at a time.** The dominant smell is Long Method. Plan: `Extract Method` per block, named for the business intention (the comments are telling me where the seams are), `Replace Temp with Query` where temporaries block extraction, then `Extract Class` only if the extracted pieces change for genuinely different reasons. Run the suite after every step. 400 lines usually becomes 10–15 small functions — not because small is a virtue, but because each one can now be changed and tested alone.
4. **Stop at the point where the blocked change is easy.** Not "when it's clean." The refactorer's strongest move is stopping (p. 335): an unfinished refactor that's green ships fine; a big-bang "clean rewrite" is a freeze with an unknown end date.

That gets the lead the readability they want, in reviewable increments, with the production behavior contract intact at every commit.

## When I'd agree to the rewrite

A rewrite is defensible, but as a *project*, not a cleanup:

- **The behavior can't be pinned down by tests** — and the domain has changed enough that preserving it isn't the goal.
- **You can prove equivalence** — golden master / approval tests capturing real inputs and outputs *before* touching anything, or a parallel run with differential comparison on live traffic (strangler pattern). Without that, you're not rewriting, you're gambling.
- **The cost is budgeted and owned** — someone signs for weeks of dual maintenance or a feature freeze, and accepts the risk.

If any of those hold, the answer isn't "refactor instead," it's "here's the plan, here's the proof of equivalence, here's the price." The rewrite has to earn its keep exactly like the refactor does.

## What I'd say to the lead

> "I can get you the same readability in a handful of green-to-green commits over the next few days, with the behavior guaranteed at each step. A from-scratch rewrite costs X weeks plus a period of running both versions, and the risk is that we silently drop the edge cases the current tests don't cover. Which outcome are we actually buying — readability, or the new capability behind it? If it's the second, tell me the capability and I'll refactor toward it."

The one thing I won't do is start deleting code because the tests are green. Green means "still working"; it doesn't mean "we can prove it after we throw it away."
