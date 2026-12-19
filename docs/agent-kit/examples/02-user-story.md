# US-01 — Export a month's invoices as CSV

*Fictitious example. Produced by `/backlog`, then passed to `/refine-us`. The PO validation is invented to show the shape of a ready US.*

As an engagement lead accountant, I want to export a month's invoices with their total in one go, so that I can close the books without rebuilding the general ledger in a spreadsheet.

**Goal**: C1 — Export a month's invoices with their total
**Impact**: I1 — close the books without rebuilding the general ledger in a spreadsheet
**Source**: impact map of 2026-05-12, deliverable 1.
**Validated by**: Claire Maury, 2026-05-20

## Scenarios

### S1 — Nominal export
Given 1,248 invoices issued in March 2026 for 2,341,780.00 € excl. tax
When I export March 2026 as CSV
Then the file contains 1,248 lines and the displayed total is 2,341,780.00 € excl. tax

### S2 — Credit notes for the month
Given 37 credit notes issued in March 2026 for -18,420.00 € excl. tax
When I export March 2026
Then the 37 credit notes appear as negative amounts and the displayed total is 2,323,360.00 € excl. tax

### S3 — Month with no invoices
Given no invoice issued in February 2026
When I export February 2026
Then the file contains the header only and the displayed total is 0.00 € excl. tax

### S4 — Drafts excluded
Given 12 draft invoices in March 2026
When I export March 2026
Then the 12 drafts are absent from the file and the report states "12 unissued invoices ignored"

### S5 — Double click
Given an export of March 2026 already started
When I click "Export" a second time
Then a single file is produced, with 1,248 lines

### S6 — Unsupported currency
Given 4 invoices in CHF issued in March 2026
When I export March 2026
Then those 4 invoices are excluded from the file and listed in the report as "unsupported currency"

## Separation

| # | Scenario | Business — to be validated by the PO | Technical — dev decision |
|---|---|---|---|
| S1 | Nominal export | scope: invoices issued in the month | CSV format, UTF-8 encoding with BOM for Excel |
| S2 | Credit notes for the month | credit notes count in the month they are issued | negative sign and rounding to two decimals |
| S3 | Month with no invoices | an empty month remains exportable | header only, no error |
| S4 | Drafts excluded | a draft is not an invoice | filter on `issued` status |
| S5 | Double click | — | idempotence: an export in progress does not start a second one |
| S6 | Unsupported currency | the scope is the euro | list of rejected currencies in the report |

## Assumptions

- H1 — the general ledger is kept excluding tax and VAT is tracked separately.
- H2 — a invoice's month is its issue date, not its payment date.
- H3 — a draft invoice does not yet have a final number and must not be output.

## Open questions

None. Q1 — "does a credit note attached to a February invoice count in February or in March?" — was settled by the PO on 2026-05-20: it counts in the month it is issued, like the invoice.

## Out of scope

- Currencies other than the euro (CHF, GBP).
- PDF export and automatic sending to the CFO.
- Cancelled invoices, which appear neither in the file nor in the report.

## Readiness

| Criterion | Yes / No |
|---|---|
| Role, capability and benefit in one sentence | Yes |
| Closed: a goal achieved, not an activity | Yes |
| Testable: the observation that proves completion is named | Yes |
| Small: crosses the flow in a few days | Yes |
| Error cases and limits written | Yes |
| Out of scope written | Yes |
| The PO has validated in this file | Yes |

**Verdict**: `READY`

## Traceability expected at dev time

Each scenario `S1…S6` must be located by a test that carries its identifier. `/verify-us docs/us/01-export-factures-csv.md HEAD~1..HEAD` then returns a `scenario → link → evidence` table and a `COMPLIANT` / `NON-COMPLIANT` / `UNPROVEN` verdict. The `## Implementation` section is written by `/sync-docs`, never by the PO.
