# Boundary gate — when the test is green and the dependency is inverted

*Fictitious example. The monthly closing domain imports the ORM to move faster. The
suite is green, review has not started yet, and the `design-gate` gate rejects the diff.
No command is actually run: the example shows the shape of the declaration, of the
proof and of the return to the cycle, not tool output.*

The full contract is in [Code boundaries](../boundaries.md). Scenario `S1` comes
from [the ready US](02-user-story.md); the test that carries it is described in [the executable
scenario](05-executable-scenario.md).

## 1. The project declaration

`docs/architecture/boundaries.md`:

```text
## Layers

| Layer | Paths | Owns | Cannot import |
|---|---|---|---|
| domain | src/domain/ | entities, invariants, domain ports | src/application/, src/adapters/, sqlalchemy, fastapi |
| application | src/application/ | use cases, outbound ports | src/adapters/, sqlalchemy, fastapi |
| adapters | src/adapters/ | port implementations | — |

## Ports

| Port | Owner | Adapters | Evidence |
|---|---|---|---|
| InvoiceExporter | domain | CsvInvoiceExporter | the port is in src/domain/, the adapter imports it |
| InvoiceRepository | application | SqlInvoiceRepository | same |

## Commands

| Field | Value |
|---|---|
| Boundary command | `lint-imports` |
| Core command | `pytest -q tests/unit` |
| Baseline | 2026-11-07, 0 violation, no debt |
```

The baseline is green: the project has no boundary debt at the start. The gate can
therefore fail on any new violation.

## 2. The diff that passes the tests

`src/domain/invoice.py`:

```python
from sqlalchemy.orm import Mapped, mapped_column

from src.adapters.db.models import InvoiceRow


class Invoice:
    def __init__(self, number: str, total_cents: int) -> None:
        self.number = number
        self.total_cents = total_cents

    def export_row(self) -> InvoiceRow:
        return InvoiceRow(number=self.number, total_cents=self.total_cents)
```

The acceptance test `S1` is green: the export does produce 1,248 lines and the right total.
The domain unit test is green too, because the database is started in the test
environment. The full suite passes.

```console
$ pytest -q
1248 passed
```

This is exactly the trap: **a green test does not prove the direction of an import**. The domain
knows the ORM and the adapter; the Dependency Rule is inverted.

## 3. The gate on the diff

`tdd-pair` captured the baseline before the first red:

```console
$ lint-imports > /tmp/boundary-baseline.txt; echo $?
0
```

The `design-gate` gate runs the declared commands on the diff:

```console
$ lint-imports
src/domain/invoice.py:1: Import of 'sqlalchemy.orm' is not allowed in layer 'domain'.
src/domain/invoice.py:3: Import of 'src.adapters.db.models' is not allowed in layer 'domain'.
2 violations found.
$ echo $?
1
```

```console
$ pytest -q tests/unit
1 failed
FAILED tests/unit/test_invoice.py::test_domain_has_no_infrastructure
```

```console
$ git diff --name-only --diff-filter=ACM | grep -E '^(src/domain|src/application)/' | xargs grep -lE 'sqlalchemy|fastapi|src/adapters'
src/domain/invoice.py
```

```console
$ grep -rn "class InvoiceRow" src/domain src/adapters
src/adapters/db/models.py:4:class InvoiceRow(Base):
```

Four proofs fail: P1 (import direction), P2 (port provenance — `InvoiceRow`
is declared in the adapter), P3 (core without infrastructure) and P4 (diff scope).
The baseline was green; the two violations are **new**.

## 4. The verdict and the return to the cycle

```text
design-gate — FAILURE
Baseline: 0 violation
Diff: 2 new violations
  - src/domain/invoice.py:1  sqlalchemy.orm
  - src/domain/invoice.py:3  src.adapters.db.models
Decision: fail → tdd-pair (we fix in the cycle, not in the review)
```

The reviewer is not called. They do not have to spend a review on an already
crossed boundary; the cycle must produce a diff that holds the rule.

## 5. The fixed diff

The port is declared in the domain; the adapter implements it and imports the port.

`src/domain/invoice.py`:

```python
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class InvoiceRow:
    number: str
    total_cents: int


class InvoiceExporter(Protocol):
    def export(self, invoice: "Invoice") -> InvoiceRow: ...


class Invoice:
    def __init__(self, number: str, total_cents: int) -> None:
        self.number = number
        self.total_cents = total_cents

    def to_row(self) -> InvoiceRow:
        return InvoiceRow(number=self.number, total_cents=self.total_cents)
```

`src/adapters/csv/exporter.py`:

```python
from src.domain.invoice import Invoice, InvoiceExporter, InvoiceRow


class CsvInvoiceExporter(InvoiceExporter):
    def export(self, invoice: Invoice) -> InvoiceRow:
        return invoice.to_row()
```

`src/adapters/db/models.py`:

```python
from sqlalchemy.orm import Mapped, mapped_column

from src.domain.invoice import InvoiceRow


class SqlInvoiceRow:
    number: Mapped[str] = mapped_column()
    total_cents: Mapped[int] = mapped_column()

    def to_domain(self) -> InvoiceRow:
        return InvoiceRow(number=self.number, total_cents=self.total_cents)
```

Both adapters import the domain; the domain no longer imports either the ORM or
`src/adapters/`.

The gate passes again:

```console
$ lint-imports
0 violations found.
$ pytest -q tests/unit
1 passed
$ git diff --name-only --diff-filter=ACM | grep -E '^(src/domain|src/application)/' | xargs grep -lE 'sqlalchemy|fastapi|src/adapters'
(no output)
```

The acceptance test `S1` remains green; the behavior has not changed, only the dependency
has changed direction. Review can begin.

## 6. What the example does not prove

- **That the port is the right one.** `InvoiceExporter` and its `InvoiceRow` may be at the
  wrong level: that is a decision of `clean-architecture`, not of the gate.
- **That the denylist is exhaustive.** `sqlalchemy` and `fastapi` are declared; another
  framework would pass if the project does not add it.
- **That the acceptance test is sensitive.** It may be green without verifying anything;
  that is the purpose of `mutation-testing`.
- **That the baseline is honest.** Here it is green and dated. A red baseline with
  "accepted" debt would require an owner and a reason, not a blank check.
