# Test-first: `shipping_cost(total: float) -> float`

Rule: free shipping (`0`) when the order total is **at least 50**, otherwise `5`.

This is a pure function: deterministic, no I/O, no clock, no collaborator. TDD applies directly and no test double is needed (skill §7).

## 1. Test list (written before any code)

Per Beck (p. 98): every known operation, its null/zero version, and the anticipated refactorings.

| # | Behaviour | Input | Expected |
|---|---|---|---|
| T1 | a small order pays the flat fee | `10.0` | `5.0` |
| T2 | an order exactly at the threshold ships free | `50.0` | `0.0` |
| T3 | an order just below the threshold pays the flat fee | `49.99` | `5.0` |
| T4 | a large order ships free | `100.0` | `0.0` |
| T5 | the zero/empty order (null version of the operation) pays the flat fee | `0.0` | `5.0` |

Notes on the list:

- **T2 is the discriminating test**, not T4. `50.0 -> 0.0` is the only case that separates `>= 50` from `> 50`. T4 alone would be happy with `if total == 50 or total > 50`, so it is a lock-in test, not the driving one.
- **T3 pins the lower side** of the boundary.
- **T5 is the null version** required by the Test List.
- **Planned refactorings**: name the two magic numbers (`FREE_SHIPPING_THRESHOLD`, `FLAT_SHIPPING_FEE`); no other structure is justified yet (rule 4: do not generalise without a test that demands it).
- **Deliberately not in the list, because the rule does not define them**: negative totals (`-10.0`), `None`, NaN/inf, and monetary rounding of float totals. I will not invent a contract for these; they need a decision from the person who owns the rule.

## 2. The test chosen next, and why

**T1.** One Step Test (p. 87): "a test that will teach you something but which you have confidence you can make work". T1 is the shortest path to a real red, it fixes the return type and the shape of the call, and it cannot fail for any reason I do not understand. T2 would be a bigger first step: it requires the comparison to exist before anything is known to work.

## 3. The test (assertion written first)

`test_shipping.py`:

```python
from shipping import shipping_cost


def test_small_order_pays_flat_fee():
    assert shipping_cost(10.0) == 5.0
```

The assertion was written before the call: I decided *what the right answer is* (`5.0` for a below-threshold order) before deciding how to invoke it. The input `10.0` is concrete and obviously below the threshold, so the relation between data and expectation is visible without a comment.

## 4. The red, exact output

```text
$ python3 test_shipping.py
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'shipping'
```

Exact reason for the failure: **no production module and no `shipping_cost` exist yet**, so the test cannot even reach its assertion. This is the expected first red — a precise, deterministic one, not an accidental error.

## 5. Production code

### Cycle 1 — Fake It

```python
# shipping.py
def shipping_cost(total: float) -> float:
    return 5.0
```

`test_small_order_pays_flat_fee` now passes. Strategy: **Fake It** (p. 103) — the constant is the smallest thing that turns the bar green, and it keeps `total` unused on purpose so that the next test, not my imagination, decides what the parameter is for.

### Cycle 2 — the second test forces the abstraction

Next test (T2), written while green:

```python
def test_order_at_threshold_ships_free():
    assert shipping_cost(50.0) == 0.0
```

Red, exact output:

```text
$ python3 test_shipping.py
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
  File "<stdin>", line 5, in test_order_at_threshold_ships_free
AssertionError
```

Exact reason: the constant `5.0` is returned for every input, so `shipping_cost(50.0)` is `5.0` where `0.0` is required. (Under pytest the same failure prints `assert 5.0 == 0.0`.) The constant must now become a variable expression — this is the point where `total` earns its place in the signature.

### Final code

```python
# shipping.py
FREE_SHIPPING_THRESHOLD = 50.0
FLAT_SHIPPING_FEE = 5.0


def shipping_cost(total: float) -> float:
    if total >= FREE_SHIPPING_THRESHOLD:
        return 0.0
    return FLAT_SHIPPING_FEE
```

Strategy for this second step: **Obvious Implementation** — the conditional is two lines and I am sure of it. I accepted the risk knowingly: had the red surprised me, I would have downshifted to Triangulate.

### Duplication remaining, and how it was removed

1. The bare `5.0` in the first implementation duplicated the fee that the test states. Removing the constant did not mean deleting a value — it meant giving the value one name in production (`FLAT_SHIPPING_FEE`) and one expression of the rule in the test. The literals still appear in both places because one is the **specification** and the other is the **implementation**; that is not duplicated logic.
2. The threshold `50` and the fee `5` each appear exactly once in `shipping.py`; the condition is written once.
3. The two returns (`0.0`, `FLAT_SHIPPING_FEE`) cannot be collapsed without hiding the rule; no further refactoring is warranted by the tests.

No model code was touched on a red bar, and no test was weakened.

## 6. Green state

The remaining tests from the list (T3, T4, T5) are then written, each before any change it requires, and all five pass:

```text
shipping_cost(0.0)    == 5.0
shipping_cost(10.0)   == 5.0
shipping_cost(49.99)  == 5.0
shipping_cost(50.0)   == 0.0
shipping_cost(100.0)  == 0.0
```

Sensitivity check (the tests must be able to fail): mutating `>=` into `>` makes T2 fail with `shipping_cost(50.0) = 5.0`, so the boundary test is not vacuous.

State of the list: **all five tests green, nothing in-scope remains.** Still open, and explicitly not decided by this implementation: behaviour for negative totals, `None`, NaN/inf, and float rounding of money. Those are rule questions, not test-first questions.
