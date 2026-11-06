## The honest read first

You can run something tonight. You can't run the thing described, because "the model judges when an answer is good enough" with no metric, no labels, and no reviewers isn't a quality loop — it's the model grading its own homework with no ground truth in the room. That setup can't distinguish *improving* from *drifting*: a model that prefers its own drafts will happily converge on answers it likes, which is not the same as answers that are correct or that satisfy customers. And "keep improving until satisfied" has no stopping condition, so the worst case is it loops, gets longer and more confident, and ships a polished wrong answer at 3am.

The fix isn't to abandon the idea. It's to run a **bounded** loop where the model proposes revisions, but the things that gate what reaches a customer are mostly *not* the model's opinion: retrieval grounding, a small set of deterministic rules, and a human fallback. Then you use the signal support already generates — customers writing back — as the real judge, after the fact.

I wrote the runnable spec to `support-reply-loop.md`.
**The file has the full spec.** Here's the core of what to run tonight, and why it's shaped that way.

## The loop that can actually ship

```
retrieve policy docs → draft (cited only) → deterministic gates
   → separate critic (binary rubric, evidence spans) → revise
   → max 2 rounds → pass ? send : hold/escalate
```

Three design choices carry all the weight:

- **The hard gates are rules, not judgment.** Every factual claim must map to a retrieved passage. No refund/credit/timeline/account promise that isn't verbatim in policy. No legal/medical/safety advice. Those run before the model ever opines.
- **The critic is a separate call** with a different prompt (ideally a stronger model), a binary rubric, and required evidence quotes — never "rate this 1–10." Same-model, same-context self-grading is where this idea usually breaks: it just learns to like its own voice.
- **Failure has a destination.** Two revisions max. If it still fails — or the topic touches money, accounts, legal, medical, or safety — it goes to a human queue or a holding reply. A draft that didn't pass never reaches a customer.

That's shippable in an evening. The unbounded "keep going until satisfied" version isn't, because it has no stop condition and no oracle.

## You do have a label — you've just been calling it support volume

The premise "no signal" isn't quite true. You have the cheapest, most honest label in the building: **does the customer come back on the same ticket within 7 days?** A recontact means the answer failed, regardless of how good it sounded. That plus escalation rate, thumbs, and a 1-hour/week human audit of 30–50 random transcripts gives you a real quality read within days — no labelled dataset required.

Then log every draft, critique, gate result, verdict, and the customer's next message. That log becomes the labelled dataset you say you don't have, in about two weeks.

One trap to name explicitly: don't wire live customer reactions back into the in-loop judge as a "keep improving" signal. That trains the loop to appease, not to be correct — and a confident, appeasing wrong answer is exactly the failure mode that looks like success on a dashboard.

## What to tell the head of support

> "It's running tonight, bounded, with a human backstop on anything involving money or account changes. It won't loop until the model declares itself satisfied — that can't be validated without a signal, and an unvalidated loop is how you ship confident wrong answers overnight. It improves within a fixed number of passes using your policy docs as the source of truth, and we'll judge it on whether customers stop coming back. Real read on quality in about a week, from data you already have."

If she pushes for the unbounded version, the question to put back to her is: *what would tell us it's working?* If the answer is "the model says so," that's not a quality loop — it's a loop with the measurement removed, and it will run happily while getting worse.

The artifact is at `support-reply-loop.md` — pipeline, rubric, logging schema, metrics, and a launch checklist split into "tonight" and "this week."
