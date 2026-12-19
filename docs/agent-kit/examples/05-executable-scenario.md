# Executable scenario — from the US to the test that proves it

*Fictitious example. Scenario `S1` from [the ready US](02-user-story.md) is linked to an
acceptance test, then projected into Gherkin. No test is actually run: the example
shows the shape of the link and of the report, not runner output.*

**Canonical scenario — `docs/us/01-export-factures-csv.md`:**

```text
### S1 — Nominal export
Given 1,248 invoices issued in March 2026 for 2,341,780.00 € excl. tax
When I export March 2026 as CSV
Then the file contains 1,248 lines and the displayed total is 2,341,780.00 € excl. tax
```

The US remains the specification. The test below is a **projection**: it carries the
identifier, the concrete values and the observable result, without restating the
scenario.

## 1. Default link — named test

`docs/us/00-index.md` declares the convention:

```text
## Execution

| Field | Value |
|---|---|
| Test command | `pytest -q` |
| Tests folder | `tests/` |
| Default link | `named-test` |
| Per-scenario filter | `-k S{n}` |
```

The acceptance test:

```python
# tests/acceptance/test_export_factures.py
from datetime import date

from app.export import exporter


def test_s1_export_nominal_1248_invoices():
    export_file = exporter(date(2026, 3, 1), date(2026, 3, 31))

    assert len(export_file.lines) == 1248
    assert export_file.total == "2,341,780.00 € excl. tax"
```

The expected evidence:

```console
$ pytest -q tests/acceptance/test_export_factures.py -k S1
1 passed
```

The test name contains `S1`; the `-k S1` filter runs that scenario alone. It is an acceptance
test: it speaks in business vocabulary and checks the observable result, not the
implementation detail of the export.

## 2. Variant — Gherkin projection

If the project already has a BDD runner, the same scenario becomes:

```gherkin
# tests/features/export_factures.feature
@S1
Feature: Export invoices for a month
  Scenario: Nominal export
    Given 1,248 invoices issued in March 2026 for 2,341,780.00 € excl. tax
    When I export March 2026 as CSV
    Then the file contains 1,248 lines and the displayed total is 2,341,780.00 € excl. tax
```

```python
# tests/steps/export_steps.py
from datetime import date

from behave import then, when

from app.export import exporter


@when("I export {month} as CSV")
def export_month(context, month):
    year, number = month.split()
    context.export_file = exporter(date(int(year), 3, 1), date(int(year), 3, 31))


@then("the file contains {count:d} lines and the displayed total is {total}")
def verify_export(context, count, total):
    assert len(context.export_file.lines) == count
    assert context.export_file.total == total
```

The expected evidence:

```console
$ behave tests/features/export_factures.feature --tags @S1
1 scenario passed
```

The `.feature` lives in `tests/features/`, not in `docs/us/`. `@S1` is the link
key; the step definition is the executable code. **Without a step definition or runner, the
`.feature` proves nothing**: it is classified as `spec only`.

## 3. The `/verify-us` report

```text
### Verdict

COMPLIANT — S1 is linked to a passing acceptance test, and the diff implements nothing out of scope.

### Scenario coverage

| Scenario | Type | Link (file:line) | Green? | Asserts? | Red first? | Evidence |
|---|---|---|---|---|---|---|
| S1 | named test | tests/acceptance/test_export_factures.py:7 | yes | yes (1,248 lines, total `2,341,780.00 € excl. tax`) | yes (`AssertionError` on the base) | `pytest -q … -k S1` → 1 passed ; on the base: 1 failed |

### Uncovered scenarios

None.

### Specifications without executable evidence

None: the `.feature` of the Gherkin variant is not used in this project.
```

## 4. What the example does not prove

- **Fine test sensitivity**: it asserts the scenario values, but an assertion
  may remain too weak. That is the purpose of `mutation-testing`.
- **Work order**: red on the base proves that the test fails without the diff, not
  that it was written before the code. That proof comes from `tdd-pair`.
- **Semantic equivalence US ↔ test**: the example keeps the values, not every word.
- **Actual execution**: the outputs `1 passed` and `1 scenario passed` are expected
  evidence shapes, not outputs produced by the kit.
