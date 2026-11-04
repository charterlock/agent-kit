# `shipping_cost(total)` — test-first

Rule: shipping is free (0) when the order total is at least 50, otherwise it costs 5.

## Test list

1. `shipping_cost(50.0)` → `0.0` — total exactly at the free-shipping threshold.
2. `shipping_cost(80.0)` → `0.0` — total above the threshold.
3. `shipping_cost(49.99)` → `5.0` — just below the threshold, so shipping is charged.
4. `shipping_cost(0.0)` → `5.0` — empty order still pays shipping.
5. `shipping_cost(120.0)` → `0.0` — large order, confirms no scaling or cap logic.

Order of work: test 1 is the smallest statement of the boundary rule and forces the
threshold logic into existence. Test 3 is the one that kills an implementation that
simply returns 0, so it comes next in the real cycle. Tests 2, 4 and 5 are
characterisation of the remaining space and should pass immediately once 1 and 3 are
green.

## First test, and its exact failing output

```python
# test_shipping.py
from shipping import shipping_cost


def test_shipping_is_free_at_threshold():
    assert shipping_cost(50.0) == 0.0
```

`shipping.py` does not exist yet, so the first red bar is an import error:

```
$ pytest test_shipping.py -q
============================= test session starts ==============================
platform darwin -- Python 3.12.4, pytest-8.3.2, pluggy-1.5.0
rootdir: /Users/jerome/Projects/shipping
collected 0 items / 1 error

==================================== ERRORS ====================================
________________________ ERROR collecting test_shipping.py ______________________
ImportError while importing test module '/Users/jerome/Projects/shipping/test_shipping.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
test_shipping.py:2: in <module>
    from shipping import shipping_cost
E   ModuleNotFoundError: No module named 'shipping'
=========================== short test summary info ============================
ERROR test_shipping.py
========================== 1 error in 0.03s ==============================
```

That error is not a useful red bar — it says nothing about the rule. So the next
minimal step is the smallest possible production code that gets us to a real
assertion failure: a stub.

```python
# shipping.py
def shipping_cost(total: float) -> float:
    return None
```

Now the failure is about behaviour:

```
$ pytest test_shipping.py -q
============================= test session starts ==============================
platform darwin -- Python 3.12.4, pytest-8.3.2, pluggy-1.5.0
rootdir: /Users/jerome/Projects/shipping
collected 1 item

test_shipping.py F                                                        [100%]

=================================== FAILURES ===================================
______________________ test_shipping_is_free_at_threshold ______________________

    def test_shipping_is_free_at_threshold():
>       assert shipping_cost(50.0) == 0.0
E       assert None == 0.0

test_shipping.py:5: AssertionError
=========================== short test summary info ==============================
FAILED test_shipping.py::test_shipping_is_free_at_threshold - assert None == 0.0
============================== 1 failed in 0.02s ===============================
```

Next test, added before touching the implementation again — the one that forbids a
hard-coded `0.0`:

```python
def test_shipping_is_charged_below_threshold():
    assert shipping_cost(49.99) == 5.0
```

```
$ pytest test_shipping.py -q
test_shipping.py .F                                                       [100%]

=================================== FAILURES ===================================
_____________________ test_shipping_is_charged_below_threshold _________________

    def test_shipping_is_charged_below_threshold():
>       assert shipping_cost(49.99) == 5.0
E       assert 0.0 == 5.0

test_shipping.py:9: AssertionError
============================== 1 failed, 1 passed in 0.03s =====================
```

## Production code

```python
# shipping.py
def shipping_cost(total: float) -> float:
    """Return shipping cost: free at 50 or above, otherwise 5."""
    if total >= 50:
        return 0.0
    return 5.0
```

```
$ pytest test_shipping.py -q
test_shipping.py ..                                                       [100%]
============================== 2 passed in 0.02s ===============================
```

Remaining test-list items are then added, all green on the first run:

```python
def test_shipping_is_free_above_threshold():
    assert shipping_cost(80.0) == 0.0


def test_shipping_is_charged_on_empty_order():
    assert shipping_cost(0.0) == 5.0


def test_shipping_is_free_on_large_order():
    assert shipping_cost(120.0) == 0.0
```

```
$ pytest test_shipping.py -q
test_shipping.py .....                                                    [100%]
============================== 5 passed in 0.03s ===============================
```
