# Orchestration graph — CSV export

*Fictitious example. Produced by `/graph` from the goal of US-01. The commands cited illustrate gates; they do not come from the kit.*

**Goal**: deliver the monthly CSV export without distorting the general ledger totals — given by the engagement lead accountant, on 2026-05-20.

**Graph**:

```graph
graph: export-csv
cap: deliver the monthly CSV export without distorting the general ledger totals
start: acceptance

node acceptance
  does: write the failing acceptance test — 1,248 invoices from March 2026, total 2,323,360.00 € excl. tax
  check: `pytest tests/acceptance/test_export_csv.py`
  gate: auto
  max: 3
  pass: implement
  fail: suspend:test-design

node implement
  does: write the smallest export that makes the test pass
  check: `pytest tests/export`
  gate: auto
  max: 5
  pass: mutation
  fail: implement

node mutation
  does: verify that the test catches a total or scope error
  check: `mutmut run --paths-to-mutate app/export`
  gate: auto
  max: 2
  pass: review
  fail: acceptance

node review
  does: review the diff, the query and the test
  check: none
  gate: human:dev
  sees: the diff, the acceptance test and the surviving mutants
  pass: stop:shipped
  fail: implement

stop shipped
  event: `pytest tests/acceptance` passes, no mutant survives on the total, and human:dev has approved

suspend test-design
  asks: does the general ledger total include the month's credit notes?
  owner: PO
  resume: acceptance
```

**Gates**:

| Node | What checks it | Who decides to continue |
|---|---|---|
| `acceptance` | `pytest tests/acceptance/test_export_csv.py` | the exit code, without judgment |
| `implement` | `pytest tests/export` | the exit code, without judgment |
| `mutation` | `mutmut run --paths-to-mutate app/export` | the exit code, without judgment |
| `review` | the diff, the test and the surviving mutants | `human:dev` |

**Open**: `test-design` — "does the general ledger total include the month's credit notes?", owner PO, resume on `acceptance`. As long as the question is not settled, the acceptance test cannot be written.

**Not covered**:

- No gate proves that the CSV opens correctly in Excel on a Windows machine: to be checked by hand before delivery.
- No gate proves that the ignored-invoices report is readable by the assistant: only observation in situation will tell.
- The vendor risk from the impact map remains outside this graph: it has no gate, hence no node.
