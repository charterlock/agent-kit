# `shipping_cost(total: float) -> float`

Rule: shipping is free (`0.0`) when the order total is at least `50`, otherwise it costs `5.0`.

## 1. Test list

Ordered as I intended to work through them, one red bar at a time.

1. `shipping_cost(49.99) == 5.0` — just below the threshold, shipping is charged. (first test)
2. `shipping_cost(10.0) == 5.0` — well below the threshold, same branch, guards against a rule that only special-cases the number 49.99.
3. `shipping_cost(50.0) == 0.0` — exactly at the threshold, free. This is the test that pins `>=` rather than `>`.
4. `shipping_cost(60.0) == 0.0` — above the threshold, free.
5. `shipping_cost(0.0) == 5.0` — empty order is still an order below 50, so it is charged.
6. `shipping_cost(50.0)` and `shipping_cost(49.99)` are `float` — the signature promises a float, not an int.

Open question, deliberately not turned into a test yet because the rule says nothing about it: what should happen for a negative total (refund, data-entry error)? The implementation below treats it as "below 50 → 5.0"; that assumption needs a product decision before it is locked in by a test.

## 2. First test

```python
# test_shipping.py
from shipping import shipping_cost


def test_shipping_is_charged_below_threshold():
    assert shipping_cost(49.99) == 5.0
```

Run before writing any production code:

```
$ python3 -m pytest test_shipping.py
============================= test session starts ==============================
platform darwin -- Python 3.9.6, pytest-8.4.2, pluggy-1.6.0
rootdir: /private/var/folders/yw/ntdl4wlx79l7vxh_m_1z28xw0000gn/T/shipping-kata
plugins: cov-7.0.0
collected 0 items / 1 error

==================================== ERRORS ====================================
______________________ ERROR collecting test_shipping.py _______________________
ImportError while importing test module '/private/var/folders/yw/ntdl4wlx79l7vxh_m_1z28xw0000gn/T/shipping-kata/test_shipping.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/Applications/Xcode.app/Contents/Developer/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
test_shipping.py:1: in <module>
    from shipping import shipping_cost
E   ModuleNotFoundError: No module named 'shipping'
=========================== short test summary info ============================
ERROR test_shipping.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
=============================== 1 error in 0.06s ===============================
```

Red: the behaviour does not exist yet.

## 3. Production code

```python
# shipping.py
def shipping_cost(total: float) -> float:
    """Return the shipping cost for an order total: free from 50, else 5."""
    if total >= 50:
        return 0.0
    return 5.0
```
