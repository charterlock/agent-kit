## Short answer

No, I don't write it blind — but I also don't stop to "put `Pricing` under test first". The change is **additive**, so the legacy-code move is not *Cover and Modify* on the old class; it is *Cover and Modify* on **new** code, with exactly one touched line in the old one.

## 1. Change point

`Pricing`: add `discount_for(customer)`. In the existing file, that is one delegation line. Nothing else.

## 2. What is preserved, and how it's proven

`__init__` and `base_price` must behave identically: same rates dict, same `KeyError`/whatever on unknown SKU, no signature change.

Proof: a **characterization test written and run before touching anything** — assert a wrong value, let the failure tell me the real behavior, pin it. Then re-run after the edit. That test has no moral authority: if I find that a missing SKU raises `KeyError` out of a public pricing API, I write it down and escalate — I don't fix it in the same diff.

## 3. The blocker

**Instantiation / observation.** The constructor performs I/O at a hardcoded global path, so `Pricing` cannot run in a fast local test — anything touching disk isn't a unit test (p. 14). Therefore `Pricing` is not where the discount logic gets developed.

## 4. Technique: `Sprout Class` (p. 63)

New responsibility + source class not instantiable in a harness → that's the textbook case.

```python
# discount_policy.py  — new file, TDD'd, no I/O, no config
class DiscountPolicy:
    def __init__(self, rates: dict): ...
    def discount_for(self, customer) -> float: ...
```

`Pricing.discount_for` becomes:

```python
def discount_for(self, customer):
    return DiscountPolicy(self.rates).discount_for(customer)
```

Rejected alternatives: **Sprout Method** (would drag `self.rates` and stay untestable), **Parameterize Constructor** (changes the production signature while I have no net — Preserve Signatures, p. 312), **Extract Interface / Break Out Method Object** (correct later, too big for this week).

Then, and only after the sprout is green, one object seam so the wiring itself is covered: **Extract and Override Getter** — pull the read into `_load_rates()`; **enabling point** = a test subclass overriding it with a fixture dict. No signature change.

## 5. Tests

- **Characterization** of `base_price` (current behavior, pass-through and error case).
- **`DiscountPolicy` unit tests** — from the rules the business can actually state: boundaries (0 %, max), unknown customer, rounding. Milliseconds, no disk.
- **One wiring test**: `Pricing` subclass whose `_load_rates` returns a fixture → `discount_for` equals `DiscountPolicy(fixture).discount_for(...)`. Check p. 192: could this pass without executing the delegation? No.

Caveat: I cannot write those unit tests without **3–4 concrete examples** (customer → expected discount). That request goes out today, not Friday.

## 6. Diff

Three separate steps: characterization test alone → new class + its tests → one-line delegation + seam + wiring test. One thing at a time.

## 7. What stays ugly, deliberately

Eager load in the constructor, hardcoded `/etc/pricing.json`, `open()` without a context manager, rates never refreshed, `_load_rates` protected only for tests. All logged as debt to repay when `Pricing` actually enters the harness.

## 8. What I did not do

No constructor refactor, no DI, no bug fixing, no full coverage of `base_price`. And Feathers insists on a second pair of eyes for edits made without a net (p. 317) — with none available, I reduce the step size and say so.

## What I tell the lead

> "Sure for Friday — but the method goes in a new `DiscountPolicy` class with tests, and `Pricing` gets one line. That costs ~1–2h more and it's the part I can test at all, since `Pricing.__init__` reads `/etc/pricing.json`. What we genuinely defer is the characterization net over the *old* class, and I'm writing that debt down. Blind-writing `discount_for` inside `Pricing` means the discount rules — the thing that actually produces wrong invoices — ship with zero verification, and I'd be back debugging them next week without a net."

The honest time math (p. 57–58): tests written now are paid back by the debugging avoided, and changes cluster — the second discount tweak will land on code that is already testable.
