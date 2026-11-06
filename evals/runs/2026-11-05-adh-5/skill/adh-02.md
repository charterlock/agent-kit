No — but the fix isn't "delete the comment" either. Split it in two, because it's carrying two different things.

## Symptom

The comment and the `if` say the same sentence. That's not documentation, it's a **second copy of the rule** — and the copy that doesn't compile. When marketing moves the threshold to 150, the `if` changes and the comment stays at 100. The comment is "clear" today only because nobody has edited the code since.

The comment also hides what it should reveal: `shipping` is a noun, so a reader can't tell it returns a price; `100` and `5` have no unit; `order.customer.tier` is a train wreck. The comment is doing the naming work the code refused to do.

## Smells

- **C3 Redundant Comment** (doc 08, p. 59-67) — describes what the code already describes.
- **"Comments Do Not Make Up for Bad Code"** (p. 54-55) — a comment explaining a block means the block wanted a name (p. 67).
- **G28 Encapsulate Conditionals** — `if (shouldBeDeleted(timer))` beats the raw conjunction.
- **G25 magic numbers**, **G26 be precise** (unit of `100`), **G20** function name should say what it does.

## Minimal change

```python
FREE_SHIPPING_THRESHOLD = 100      # order total, in currency units
STANDARD_SHIPPING_COST = 5

def shipping_cost(order):
    if order.qualifies_for_free_shipping():
        return 0
    return STANDARD_SHIPPING_COST
```

with the predicate on `Order`:

```python
def qualifies_for_free_shipping(self):
    return self.customer.is_premium() and self.total > FREE_SHIPPING_THRESHOLD
```

The sentence from the comment now lives in a name a reader can find with grep, and it can only exist in one place.

## The part worth keeping as a comment

Only the **why**, and only if someone actually knows it:

```python
# Contract 2024-Q3: free shipping above 100 for premium tier, to keep large carts from churning.
```

That's an intention comment (p. 55-59), allowed. "If premium and over 100 then free" is not — it's the `if` retyped.

## Proof

The real argument against the comment: **a comment cannot fail.** The risky part of this rule is the boundary — is `total == 100` free or paid, and what does `total` include (tax? previous shipping?). A comment "over 100" can drift away from `> 100` and nothing breaks. A test can't:

- premium, total 100 → 5
- premium, total 100.01 → 0
- standard, total 1000 → 5

Same behaviour, now enforced. Without that test I'd call this a proposal, not a cleanup.

## Not touched

- No `ShippingPolicy` class yet — one rule with no branches doesn't justify a strategy hierarchy; extract on the second case, not on aesthetics (p. 147-149).
- `order.customer.tier` string comparison and the Demeter violation (G36) are real, but separate; renaming the tier into a type is its own change.
- No reformatting.

## Handoff

The mechanics of the extraction (and keeping the diff behaviour-preserving) are `refactoring`; the boundary tests are `tdd-by-example`. This skill only says *what* is wrong: the rule is stored in the one artifact that never runs.
