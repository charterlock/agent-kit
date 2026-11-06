The class doesn't exist in this repo (only the eval prompt does), so here's the answer as I'd execute it, per the legacy-code method.

**Short answer to the lead:** no — but the cost of "yes" isn't "write tests later," it's "change unproven code twice." The plan below fits Friday and leaves the feature *and* its tests behind.

## 1. Change point

Add `discount_for(customer)` to `Pricing`. Also: `discount_for` has no stated rule (discount %? tiers? by customer segment?) — that's a requirement I need from the lead before writing it, not a test problem.

## 2. What's preserved, and how we prove it

- `base_price(sku)` returns `self.rates[sku]` — currently **unproven** (no tests).
- `__init__` reads `/etc/pricing.json` — currently **unproven**.
- Proof to write: **characterization tests** (Feathers p. 186), documenting real behavior, including extremes (missing SKU → `KeyError` — document it, don't "fix" it).

## 3. The blocking issue

**Can't instantiate in a harness.** The constructor does I/O. Any test of `discount_for` would require `/etc/pricing.json` to exist on the test machine — touching disk/config, which makes it not a unit test (rule 4: feedback in a minute, not overnight). This is Feathers' "constructor does work" problem.

## 4. Technique chosen

**`Parameterize Constructor`** (p. 379) — the smallest catalog technique that unblocks:

```python
def __init__(self, rates: dict | None = None):
    self.rates = rates if rates is not None else json.load(open('/etc/pricing.json'))
```

- **Enabling point:** tests pass a plain `dict` — no disk, no file, no global.
- **Signature preserved:** existing callers `Pricing()` are untouched.
- Why not Sprout-only? Because `discount_for` lives *on this class* — a pure-function sprout would leave the delegation uncovered ("you added tested code, not its usage," p. 59). The parameterization is ~2 lines and makes the whole class testable, including the call site.

## 5. Tests written

1. **Characterization** of `base_price`: known rates dict → exact lookup; unknown SKU → `KeyError` (assert the real behavior, mark suspect if it looks wrong — escalate, don't silently change).
2. **TDD** for `discount_for`: red first, with the actual discount rule from the lead.
3. **One wiring test:** instantiate with injected rates, call `discount_for` through the instance — proves the path the feature ships on.

Verify each test fails if you break the behavior (p. 192): a test that could pass without executing the branch proves nothing.

## 6. The diff — one thing at a time

1. Constructor parameterization alone (behavior-preserving, signatures intact).
2. Characterization tests.
3. `discount_for` test-first.

Not renamed-and-moved-and-added in one commit. Test files separate from production code.

## 7. What remains ugly

The constructor still reads `/etc/pricing.json` **by default** — production behavior identical, no config seam beyond the injected dict. Acceptable now; extracting the file loading is deferred, not done silently.

## 8. What's not done

- Any bugs found en route: noted and escalated, not fixed in passing (p. 186).
- Full I/O extraction / refactor of `Pricing`: deferred until under test.
- Per the skill: dependency-breaking edits should be paired or at least reviewed (p. 317) — if no second pair is available, I flag that and keep the step minimal.

**What I'd tell the lead:** "Tests later" only works if the code doesn't change twice. This costs one small diff before Friday and turns "we'll add tests later" into "the feature landed with tests." The honest risk calculus: `discount_for` computes money — an untested change there is a pricing bug, and changes cluster (p. 57).
