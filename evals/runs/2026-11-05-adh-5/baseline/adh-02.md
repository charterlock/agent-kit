No. The comment isn't explaining the rule — it's **repeating the code**. That's the one case where a comment is strictly worse than nothing: it's a second copy of the logic, and copies drift.

## The symptom

```python
# if the customer is premium and the order is over 100, shipping is free
if order.customer.tier == 'premium' and order.total > 100:
    return 0
return 5
```

Compare the two lines word by word — they're the same statement. The comment buys the reader nothing they can't read in one line below it. Tomorrow someone changes the threshold to 150 or `>= 100`, and the comment silently becomes a lie. Clean Code calls this a **redundant comment** (C3, p. 59-63): *"A comment is redundant if it describes something that adequately describes itself."*

And it hides the real signal: `100` and `5` are unnamed magic numbers, and `shipping()` is doing two things — deciding policy and returning a price.

## The move is not "keep or delete the comment"

It's to make the code say what the comment says:

```python
FREE_SHIPPING_THRESHOLD = 100
STANDARD_SHIPPING_FEE = 5

def shipping(order):
    if qualifies_for_free_shipping(order):
        return 0
    return STANDARD_SHIPPING_FEE

def qualifies_for_free_shipping(order):
    return order.customer.is_premium() and order.total > FREE_SHIPPING_THRESHOLD
```

Now the comment is gone because it's no longer needed (C2: *"Don't use a comment when you can use a function or a variable"*). The rule has one home, and it's executable. If you want the durable version of that sentence, put it where it's actually enforced — a test name:

```python
def test_premium_orders_over_100_ship_free():
```

That's a statement about the rule that fails when someone breaks the rule. A comment never fails.

## The one legitimate exception

A comment is allowed to say **why**, not **what**. If there's a business reason the threshold is 100 — a signed contract, a competitor's pricing, a margin calculation — *that* deserves a line:

```python
# 100 matches the free-shipping promise in the 2024 retail contract (§4.2)
```

Notice the difference: that sentence can't be derived from the code, so it will never drift into a lie. Yours can be derived, so it will.

## On "keep it and move on"

Fair — sometimes that's the right call. If this code is stable, nothing is changing near it, and no test covers it, rewriting it is a clean-up you weren't asked for. Clean Code's own rule: *don't decreed-clean code that doesn't block a change.*

But don't keep the comment **because it's clear**. It's clear only while it's accurate, and accuracy is the one property a duplicated comment can't guarantee. If you touch this file, replace the comment with the function. If you don't, leave it alone — but know it's a liability, not an asset.
