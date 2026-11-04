"I hear you — and I'm not going to die on a hill about ceremony. But 'tests afterward' has a specific failure mode I've been burned by, so give me five minutes to show you the alternative.

The problem isn't that the tests get skipped (though they often do, once the ticket's 'done'). It's that tests written after the code can only ever describe what the code already does. You read the implementation, you write assertions that match it, they go green, and you've proven nothing except that the code is consistent with itself. If I misunderstood the requirement, the test inherits my misunderstanding — it encodes my bug as the spec. And because the implementation is already there, the test never gets to shape the interface: I end up testing a method that takes a flag and returns a tuple because that was convenient to write, instead of the call the caller actually wants.

So here's what I'd like to do instead, right now, in this session:

1. **Tell me the one behavior we're building first** — in a sentence a product person would recognize. Not 'the parser' — 'given an order with two items, the total is the sum of line prices.'
2. **We write that as a failing test**, together, before touching the implementation. It'll be red. That red is the whole point: it tells us the test can fail, which is the only thing that makes green meaningful.
3. **Then I write the dumbest implementation that turns it green.** Not the good one. The dumb one.
4. **Then we look at each other and decide**: refactor now, or write the next test.

That loop is usually *faster* than code-first, not slower — because I'm not guessing at the interface and then rewriting it when the test reveals it's awkward. The test is the first caller, and callers find bad APIs fast.

If you're worried about the clock: let's timebox the first cycle to ten minutes. If red-green feels like overhead after that, we'll talk about where it's genuinely not paying for itself — a throwaway spike, a pure config change, a one-line fix. I'll happily skip TDD there.

But for the real behavior on this ticket, let me write the first test. What's the smallest thing it should do?"
