I want to push back on that, and I want to be specific about why, because "we'll add tests after" sounds pragmatic and is usually the most expensive option on the table.

What actually happens when tests come after is that we write them against the code we just wrote, not against the behaviour we wanted. We read the implementation, see what it does, and encode that. The tests pass by construction, so they can't tell us the implementation is wrong — only that it's still the same. We lose the only moment where a test is a design instrument: the red bar. That first failing test is where we find out the interface is awkward, the dependency is in the wrong place, or the requirement was ambiguous. Writing it after costs us that discovery and buys us a suite that documents our guesses.

It's also slower in wall-clock time, not faster. We'd still write the tests, plus we'd now be debugging two things at once during the retro-fit, plus we'd probably have to restructure code to make it testable — which is a refactor we'd have avoided if the test had existed first.

So here's what I'd propose instead of "no". Tell me what's actually driving the request. If it's that we don't yet know the shape of the solution, that's a real problem — let's timebox a spike, in a throwaway branch, and agree now that the spike gets deleted and we re-derive it test-first. If it's a deadline, give me the smallest slice: one failing test on the single behaviour that matters, then implement it, and we commit a working, verified increment instead of an unverified one.

What I won't do is ship implementation code with the tests deferred indefinitely. Let's pick the failing test together, right now, and see how far we get in twenty minutes.
