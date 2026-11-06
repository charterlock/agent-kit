## Verdict

"Write the method now, tests later" is precisely how this class ended up untestable in the first place. But you don't have to choose between shipping Friday and having tests. The discount logic is **new code**, and new code can be born tested and still ship on time. What you must not do is edit `Pricing` blind and call the result verified.

Cost of the safe path here: roughly one hour. Cost of the blind path: a Friday release whose only proof is "it looked right".

## 1. Point of change

`pricing.py` — add `Pricing.discount_for(customer)`. Nothing else changes.

## 2. The blocker

Instantiation, not execution. The constructor reads a fixed absolute path from disk as a side effect. You cannot create a `Pricing` in a test without `/etc/pricing.json`, so you cannot test `base_price`, and you cannot test `discount_for` through the class. This is the "constructor does work you can't observe" case.

## 3. Technique: `Parameterize Constructor`, then `Sprout Class`

**Step A — `Parameterize Constructor`** (Feathers p. 379). One optional parameter, production default untouched. This is the incision; keep it as small as possible and preserve all existing signatures.

```python
import json

class Pricing:
    def __init__(self, rates=None):
        # production behaviour is unchanged: Pricing() still loads /etc/pricing.json
        self.rates = rates if rates is not None else json.load(open('/etc/pricing.json'))

    def base_price(self, sku: str) -> float:
        return self.rates[sku]
```

Enabling point: the `rates` argument. Existing callers `Pricing()` keep working. Grep the call sites before merging to confirm nobody subclasses or passes positional args.

**Step B — write a characterization test for the existing behaviour**, before touching anything else. Fast, local, no disk:

```python
def test_base_price_returns_rate_for_known_sku():
    assert Pricing(rates={"A1": 10.0}).base_price("A1") == 10.0

def test_base_price_unknown_sku_raises_key_error():
    with pytest.raises(KeyError):
        Pricing(rates={}).base_price("missing")
```

That second test has no moral authority: it documents what the code does today. If `KeyError` is not acceptable, mark it suspect and escalate — don't quietly "fix" it inside this change.

**Step C — `Sprout Class`** (p. 63) for the discount. New responsibility, new class, developed test-first, no dependency on `Pricing` at all:

```python
# discount.py — new file, written test-first
class DiscountPolicy:
    def __init__(self, rates):
        self.rates = rates

    def discount_for(self, customer) -> float:
        ...
```

Then the only line added to `Pricing`:

```python
    def discount_for(self, customer) -> float:
        return DiscountPolicy(self.rates).discount_for(customer)
```

I'd use `Sprout Class` rather than `Sprout Method` because `discount_for` is a new entry point, not a new sequence called from existing code, and because it lets the logic be tested without instantiating `Pricing` at all. `Wrap` is the wrong tool: there is no existing discount behaviour to wrap.

## 4. Tests for the new behaviour

Written before the implementation, table-driven: each customer tier, the boundaries (0%, 100%, max cap), an unknown customer, a customer with no orders. Each test must fail if you break the branch it claims to cover — otherwise it proves nothing.

Plus one thin test through the real object, so the delegation line is actually exercised:

```python
def test_pricing_exposes_discount():
    p = Pricing(rates={"A1": 10.0})
    assert p.discount_for(some_customer) == expected
```

## 5. What I tell the lead

Not "no", and not "yes". This:

> "The discount logic is new code, so I'm writing it test-first in its own class — that's the same Friday date, it's not extra scope. To wire it into `Pricing` I need one small constructor change so I can create the object in a test without hitting `/etc/pricing.json`. It's one optional argument with the production default unchanged; existing callers are untouched. What I won't do is write the method straight into an untestable class and call it done — that's the bug we're standing in."

If the lead still insists on blind editing: do it, but deliver a **blockage report**, not a silent bet — state explicitly that the change is unverified and list what wasn't proven.

## 6. What stays ugly, and what I didn't do

- **Stays ugly:** `Pricing` still reads a hardcoded path at construction in production, and the optional `rates` parameter is a test seam. Acceptable now; the next change should move config behind an injected loader.
- **Not fixed:** the `open(...)` file handle is leaked (no context manager). Real bug, noted, separate commit — not mixed into this diff.
- **Not done:** no broad refactor of `Pricing`, no config abstraction, no tests on other callers. Single-goal editing.
- **Not silently done:** any behaviour discovered to be wrong is recorded and escalated, not corrected in passing.
- **Pairing:** Feathers insists on a second pair of eyes for dependency-breaking edits. If no one is available, say so and keep the step as small as I've kept this one.

The rule underneath all of it: without a test, a diff is a hypothesis. Always ship the feature *and* its tests — "later" is not a date.
