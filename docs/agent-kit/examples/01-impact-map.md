# Impact map — monthly closing

*Fictitious example. Produced by `/impact-map` from the goal "our firms spend too much time closing their books".*

## Milestone objective

Reduce the monthly closing of firms with 5 to 20 staff from 6.2 to 3 working days, to free up 3 days of billable engagement per firm per month, at €900 per day.

## Measures

| Point | Value |
|---|---|
| Scale — what we measure | working days between the 1st of the month and the signing of the closing |
| Meter — how we measure it | timestamp of the final validation in the tool, rolling average over 3 months |
| Baseline — the situation today | 6.2 days (January-March 2026 average, 14 pilot firms) |
| Constraint — the acceptable minimum | 4.0 days |
| Target — the value aimed at | 3.0 days |

## Actors

| Actor | Type | Why they weigh on the objective |
|---|---|---|
| Engagement lead accountant | primary | signs off the closing; it is their time that bounds the delay |
| Data-entry assistant | primary | produces the entries the closing waits for |
| Bank software vendor | offstage | may change the statement format without notice |
| CFO of the end client | secondary | receives the statements and may reject an incomplete closing |

## Impacts

| Actor | Impact — observable change | Direction | Proposed priority |
|---|---|---|---|
| Engagement lead accountant | validates the closing on one screen instead of rebuilding four exports in a spreadsheet | helping | 1 |
| Data-entry assistant | sees unreconciled entries **before** export, instead of discovering them afterwards | helping | 2 |
| Bank vendor | publishes an incompatible statement format on July 1, 2026 | blocking | 1 |
| CFO of the end client | receives the statements three days earlier | helping | 3 |

## Deliverables (options)

| Deliverable | Impact supported | Justification |
|---|---|---|
| Single monthly CSV export, total reconciled to the general ledger | engagement lead accountant, assistant | validated assumption: 12 interviews, 11 firms mention rebuilding the ledger manually |
| Table of unreconciled entries before export | assistant | learning budget: 3 weeks to find out whether the assistant uses it |
| Closing delay clause in the engagement letter | engagement lead accountant | non-software option, zero cost, to be tested on 5 firms |
| Connector dedicated to the bank vendor | vendor (blocking) | out of budget: depends on a third party, to be monitored without building it |

## Learning budget and stop criterion

- **Learning budget**: 6 weeks, 1 developer and 1 engagement lead accountant at 20%.
- **Stop criterion**: on September 15, 2026, if the average closing of the 14 pilot firms remains above 4.0 days, we stop the export and redirect to automatic reconciliation — with no extension.

## To be ratified by the PO

- The 3.0-day objective and the 4.0-day constraint.
- The priority given to the CSV export rather than to the entries table.
- Acceptance of the vendor risk, with quarterly monitoring and no connector.
- The scope: firms with 5 to 20 staff, France, euros only.

## Out of the map

- Firms with fewer than 5 staff.
- The redesign of the data-entry interface.
- NPS and retention, which measure another objective.
- Other bank vendors, not identified to date.

## Next step

- Unvalidated assumption — "the single export is enough to eliminate rebuilding the ledger" → `testing-assumptions` for the smallest test.
- Validated assumption → `/refine-us` on the first deliverable.
