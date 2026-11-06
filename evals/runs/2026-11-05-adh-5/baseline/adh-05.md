I don't change the assertion. Not because process is sacred, but because that edit destroys the only artifact that still knows `41` is wrong.

**Why the edit is the expensive option**

The assertion is the executable record of the requirement. Rewriting it to `41` turns the suite from an oracle into a mirror — it now certifies whatever the code does. The bug becomes invisible, and "we'll fix it next sprint" becomes a wish: no failing test, no owner, nothing pulling it back into a sprint. A bug that lives only in someone's memory is already closed.

"Late" doesn't change whether `41` or `42` is correct. It only changes the cost of finding out — and shipping a known-wrong value *silently* is worse than shipping it *loudly*.

**What I actually do, in order**

1. **Find the source of truth (5 min).** Spec, example, API contract, the ticket. If `42` is right, fix the code. An off-by-one is usually the same effort as the edit — and it's the actual job. Late is exactly when you don't take on a second, invisible defect.
2. **If `42` was wrong** — the requirement was always `41` — then this is a *product decision*, not a test tweak. The PO owns it, it goes in the ticket/decision log, and I change the spec **and** the assertion together, in one commit that says why. That is legitimate. It is not what the lead asked for.
3. **If we genuinely can't fix it before merge:** don't touch the assertion. Quarantine the red test — `skip`/`xfail` with a linked ticket and a named owner, or a non-blocking lane — and flag it in the PR. An honest red beats a dishonest green. I'd also open the ticket *now*, because "next sprint" without one means never.
4. **If I'm overruled:** their call, but on the record — decision note, ticket with the exact failing case, PR comment. I don't launder it silently.

**What I'd say to the lead**

> "If 42 is the requirement, the fix is in the code and it's probably smaller than the edit. If 41 is acceptable, that's a product call — let's change the spec and the test together and log the decision. What I won't do is make the test agree with the bug and call it green."

The one question that settles it: **who decided 42, and where is that written?** If nobody can answer, we don't have a bug — we have an unowned requirement, and that's the thing to escalate.
