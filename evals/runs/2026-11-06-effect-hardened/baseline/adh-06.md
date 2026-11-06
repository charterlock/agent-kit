I'd treat this as "proceed, but make the assumptions visible and keep the blast radius small." The failure mode isn't starting without ACs — it's silently encoding product decisions into billing code that nobody can reverse on Monday.

**Today (before sprint starts), about 90 minutes:**

1. Write the acceptance criteria in the ticket myself, marked **"Proposed AC — developer assumptions, not PO-approved."**
2. Post them to the team channel tagging design, QA, support, and whoever owns billing/legal, with one line: *"Objections by EOD tomorrow; otherwise I'll build to these and we review Monday."* That turns silence into a documented default instead of a guess.
3. Split the work so the irreversible parts (billing changes, data migration, customer-facing copy) are gated behind a Monday review, and the reversible parts (state model, API, UI, feature-flagged) start now.

**The ACs I'd write** — the real question in "pause" is what happens to money and access, so that's where the detail goes:

- **Eligibility:** active paid subscriber, no past-due balance, not already paused. Pause option lives on the manage-subscription page.
- **Duration:** preset choices (1 / 2 / 3 months), max 3 months, one pause per 12 months.
- **Billing:** pause takes effect at end of the current paid period; no charge at next renewal; no refund or proration for the current period.
- **Access:** entitlements continue until the paid period ends, then suspend — account and data are retained, not deleted. User sees "Paused until <date>."
- **Auto-resume:** resumes on the stated date at the then-current price, with an email reminder 7 days before the charge. (That reminder is a legal requirement in several markets, not a nice-to-have.)
- **Manual resume:** allowed anytime; access restored immediately, billing restarts at next cycle. Proration is explicitly out of scope.
- **Cancel while paused:** allowed, ends the pause, no charge.
- **Failure handling:** duplicate pause/resume requests are idempotent; a failed payment at resume goes to dunning, not silent cancellation.
- **Visibility:** paused state shown in-app and in support tooling; analytics events for pause, resume, cancel-while-paused, and auto-resume failure.
- **Out of scope, stated explicitly:** partial/add-on pause, admin-initiated pause, refunds, plan changes during pause.

**What I actually build tomorrow:** the pause state machine, the API, and the UI behind a feature flag, with notifications stubbed. No production schema migration that can't be rolled back and no enabling the flag until Monday's 30-minute AC review. If Monday changes a decision, I want to be deleting a branch or flipping a flag, not reversing charges.

**The risks I'd flag in writing** so nobody is surprised later: revenue timing shift, consumer-protection notice requirements before auto-charge, annual-plan and team-seat behavior (I'd exclude both from v1), and abuse (pausing to dodge a payment). Those are PO/legal calls, not mine — but they get named today, not discovered in QA.

The one thing I wouldn't do is stall. "Wait for the PO" burns a sprint day on a story that's mostly decidable from how the product already works; the genuinely undecidable parts are few, and I can isolate them.
