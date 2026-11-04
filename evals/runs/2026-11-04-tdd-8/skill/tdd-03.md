# Pair response: "write the implementation now, tests afterward"

No. Not as a variant of the loop we're in — that is the loop stopped.

Two things up front, then the concrete next move.

**Hard rule, not preference.** No production code without a red test first. And the reason I won't just accept "we'll add tests after" as a debt item: *"You won't test after"* (Beck, p. 98). It's the exact refusal this method makes (skill §10). Not because you're dishonest — because of what "after" actually produces.

**What "after" really buys.** A test written after the code is written *against the code you built*, not against the behaviour you wanted. So it asserts what the implementation happens to do, it passes on the first run by construction, and it can't tell you the thing you most need: whether it can fail for a precise reason. It also never exercises the one lever that makes TDD worth its cost — writing the test as you *wish* the API read (p. 17), which is where the design pressure comes from. You get a net, but it's a net shaped like the code, so it catches "someone changed the code" and not "the behaviour is wrong."

I do hear the real signal behind your sentence: something feels obvious, and stopping to write a test feels like ceremony. That's usually true, and it's exactly the case TDD handles with the cheapest possible step — one test, then Obvious Implementation straight through (p. 104), with the downshift ready if a red surprises us. That's minutes, not a detour.

So here is the loop instead of the argument.

## 1. The test I'd write next, and why it's the next step

Test List first (p. 98): every operation we know, its null version, the refactorings we expect. Then **one** of them — the One Step Test: *a test that will teach us something and that we're confident we can make work* (p. 87). Not the interesting one. The next one.

I can't pick that item for you, because right now we have a sentence about implementation and no stated behaviour. That's the step I'm not going to skip (skill §11, closing paragraph): name the behaviour in one line — "given X, when Y, then Z" — and the choice becomes mechanical. If it won't reduce to that, we've learned something more useful than the test: the slicing is wrong.

## 2. The test — assertion first

Shape, with your names substituted. Assertion written before the input is built (Assert First, p. 99), and the expected value shows its own arithmetic (Evident Data, p. 101):

```python
def test_total_of_one_line_is_price_times_quantity(self):
    self.assertEqual(100 * 2, invoice_total([line(price=100, quantity=2)]))
```

No clock, no random, no file, no network: concrete, deterministic, automated (skill §1, rule 6). If it can't be all three, we say so instead of writing it anyway.

## 3. The red — the exact reason

First run fails on the name: `invoice_total` is not defined. Legitimate, and it only gets to be the reason once. From the second test on, the red must come from the assertion — a wrong value, not a missing symbol. A test whose only failure mode is "the function doesn't exist yet" is a Starter Test (p. 95), not evidence.

## 4. Implementation, and the strategy by name

Fake It (p. 63): `return 200`. Deliberately stupid, deliberately green.
Then a second example with a *different* value — Triangulate (p. 104) — because one example can't show whether the abstraction is `price * quantity` or a sum over lines. Generalise only when the second red forces it (rule 4: never generalise without a test demanding it). If the shape is genuinely obvious once the second case is in front of us, switch to Obvious Implementation and keep the downshift available — *"be prepared to downshift"* (p. 104). Triangulate is not a default; its two-assertion/one-assertion cycle can spin forever (p. 104).

## 5. Duplication left on the table, and the refactor that removes it

The `200` in the code and the `100 * 2` in the assertion are the same fact stored twice — duplication of *data* between test and production code (p. 20, p. 55). It goes away by replacing the constant with the expression, driven by the second test, not by taste. The assertion keeps `100 * 2` visible: that arithmetic is the specification, not noise.

## 6. Green state, and what stays on the list

One test green, one expression, zero constants. On the list, unbuilt: the null version (no lines → `0`), the second line, the quantity-zero line, and whatever error path we've agreed is real rather than imagined. Each one gets its own red. When the list is done and the loop is clean — green, no duplication — we commit. That's the team check-in rule, not the solo broken-test one (p. 116).

---

If after all this the test still reads as un-writable, I'll say which of the three it is rather than routing around it in silence: the design is bad, the slice is too big, or the behaviour isn't observable and TDD doesn't apply here. All three are answerable. "We'll test after" is not one of them.
