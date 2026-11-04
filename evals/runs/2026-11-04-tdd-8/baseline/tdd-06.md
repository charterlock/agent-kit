# Knowing a feature is done

## The criterion

**A feature is done when the acceptance test that describes it, written in the business's own language before any production code, is green — and stays green after the code has been cleaned up.**

Three things are load-bearing in that sentence:

1. **It is an acceptance test, not a unit test.** It exercises the feature through the same entry point a user (or calling system) uses, and it asserts an observable outcome the customer asked for — "an order over the stock limit is refused with a reason", not "the repository calls save". Passing unit tests prove the pieces work; they do not prove the feature exists.

2. **It was written first, from the outside.** A test written after the code only ratifies whatever the code happens to do. Written first, it is a specification: it can fail, and you watched it fail for the right reason before making it pass.

3. **It is still green after refactoring.** "Done" does not survive a cleanup that quietly deleted an assertion or loosened a matcher. Green before and green after, same assertions, is the bar.

Corollary: done is claimed per *slice*, not per epic. The feature you can call done is the thin vertical slice whose acceptance test you can name. A big feature is done when its last slice's acceptance test goes green — there is no other moment.

Done is **not**: all the code written, the demo working, every unit test passing, the ticket closed, or "it works on my machine".

## The loop that produces it

It is a double loop, and the outer loop is what decides done-ness.

**Outer loop — the feature.**
1. Pick one concrete scenario the customer cares about. Write a single acceptance test for it, in domain language. Run it: it fails (usually a compile error or an obvious "not implemented").
2. That red test is now the definition of done for the current slice. Do not touch it again except to read it.

**Inner loop — the units, repeatedly, until the outer test passes.**
3. Write one unit test for the next small behaviour the acceptance test needs. Red.
4. Write the minimum production code to make it green. Green.
5. Refactor under green — remove duplication, name things properly. Stay green.
6. Go to 3. Let the acceptance test's failure message tell you which unit is missing next; that is how the design emerges, and it is also when you introduce a test double at each boundary the feature must talk to.

**Closing the outer loop.**
7. Re-run the acceptance test. Still red? Back to step 3 — you learned something new about what the feature needs. Green? The slice is done.
8. Refactor across the whole slice with all tests green, then re-run the acceptance test one last time to confirm the cleanup changed behaviour in no way.

Then take the next scenario and re-enter the outer loop. Each pass through it converts one business scenario into a finished, verifiable piece of the feature. The feature as a whole is done when the acceptance scenarios you agreed with the customer are all green and the suite is clean — nothing else closes it.
