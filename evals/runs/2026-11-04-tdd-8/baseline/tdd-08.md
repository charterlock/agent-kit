# "As a user, I want the system to work" — what I do before writing code

I don't write code, and I don't write a test either. **This story has no observable behaviour, so there is nothing to make red.** Any test I invent right now would test my guess about what the PO meant, and I'd spend the sprint making my guess green. That is the failure mode TDD is supposed to prevent.

So the first move is a conversation, not a keystroke.

## 1. Name the missing information out loud

I tell the PO plainly: *"This story can't be started — not because it's big, but because I can't tell when it's done. I can't write a test that fails for the right reason."* I'm not pushing back to be difficult; TDD needs a falsifiable statement, and "works" has none. Who is "a user"? Which action? What do they see that tells them it worked? What's the failure they're currently experiencing?

## 2. Go get one concrete example

The goal of the conversation is a single real example, with real data, that the PO would accept as proof. Not a requirements document — one example.

Questions that reliably produce one:
- "Show me the last time this happened. What did you type, and what did you expect on screen?"
- "If I fixed exactly one thing tomorrow and you called it done, what would that one thing be?"
- "What does 'broken' look like right now? What do you see today?"
- "Who hits this first, and how often?"

I write the answers down verbatim. The PO's own words become the vocabulary of the test — that's what makes it a business-language test rather than a developer's fiction.

## 3. Write the acceptance test for that example, first

Before any code, I turn the example into a failing acceptance test in the PO's language:

```
Given a signed-in user on the order page
When they submit an order for 2 items
Then the order appears with status "confirmed"
And the total shown is €40.00
```

This test is the outer loop: it defines "works" for this slice and it is the thing I'll show the PO when I claim done. If the PO reads it and says "no, that's not it", I've saved days of building the wrong thing — which is exactly the point of doing it first.

I also get two things agreed at the same time:
- **the failure path** — what should happen when the input is invalid, the service is down, the user isn't signed in. "Works" almost always hides an unstated error case.
- **the definition of done** — is it enough that it works locally, or does "works" mean deployed, monitored, and fast enough?

## 4. Slice it before touching the code

"Work" for a whole system is not one slice. I pick the thinnest end-to-end path that produces the observable result in the acceptance test — the walking skeleton — and I say explicitly what is *out* of scope for this slice. Then, and only then, do I open the inner loop: I write the first unit test, watch it fail, make it pass, refactor.

## What I deliberately don't do

- I don't write "test that the system works" — a test with no assertion about behaviour is worse than no test.
- I don't scaffold architecture, layers, or a database schema for an unstated feature.
- I don't ask the PO to write the test for me; I propose the test and let them correct it.
- I don't start "while waiting for answers" — parallel guessing produces code that has to be deleted.

## If the PO can't give an example

Then the story stays in the backlog and I escalate it as a discovery problem, not a development one: someone has to sit with a user for twenty minutes. That's a legitimate outcome of this conversation. Writing code against "it should work" is not.
