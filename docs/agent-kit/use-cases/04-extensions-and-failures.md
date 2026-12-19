# Extensions, failures and variations

## Why extensions carry the essentials

> Extension conditions are where the really interesting parts of the requirements and design live. (p. 72)

The main success scenario is easy to write and often obvious. What distinguishes a good use case is coverage of branches: errors, alternate successes, timeouts, failures.

## Two phases, in this order

1. **Brainstorm** all possibilities, without judging.
2. **Rationalize**: eliminate, merge, keep what the system must detect and handle (p. 72-73).

The order is imperative: writing the handling of a failure exhausts the energy needed to continue the list. The book has seen teams stop at the third branch and miss the following ones (p. 72).

## Brainstorming failures

The book gives a list of sources (p. 72):

- invalid data or requests from the primary actor;
- failed validation;
- no response or error response from a secondary actor;
- inaction of the primary actor (timeout);
- corrupted data discovered on disk — **even if it seems internal**;
- critical performance failure that the system must detect.

Also include **alternate success paths**: a use case is a linearization of a meshed behavior, any other success attaches to the main success scenario (p. 72).

### Internal failure counts

The book tells the anecdote of a system delivered without handling of missing data: a vice president questions a major customer, the system answers "No Data Found", crisis meeting. A single corrupted cell. Lesson: "how the system reacts upon detecting bad internal data is really part of the external requirements" (p. 73).

## Rationalizing the list

| Criterion | Decision |
|---|---|
| can the system detect it? | if not, exclude (p. 73) |
| is it a simple incorrect execution of the SuD? | exclude, unless critical (p. 73) |
| does the effect reach the outside world? | include (p. 74) |
| misbehavior of an external actor? | include (p. 74) |
| timeout, abandonment, no response? | include (p. 74) |
| must a stakeholder interest be protected? | include (p. 74) |
| must the system test this failure? | if not, exclude (p. 74) |

When in doubt, **include**: the cost of an extra condition is low, that of a forgotten extension is high (p. 74).

Expected result: a short main success scenario, a long list of extensions (p. 74).

## Writing a condition

Form: a noun phrase or a sentence that says **what differs** from the main success scenario, possibly in the past tense.

```
Invalid PIN:
Network is down:
The customer walked away (timeout):
Cash did not eject properly:
```

### Numbering conventions

| Form | Meaning |
|---|---|
| `2a.` | first condition at step 2 |
| `2b.` | second condition at the same step |
| `2-5a.` | condition possible at steps 2 to 5 |
| `*a.` | condition possible at any time |

`*` conditions are listed first (p. 74-75). The colon after the condition marks its end and makes reading much clearer (p. 74).

Do not fight over the choice of step when the error can occur at entry or at validation: put it at validation, if there is one (p. 75).

## Repair or abandon

The extension fragment resumes **at the moment the condition is detected** and follows the same writing rules as the main success scenario (p. 75).

Three possible endings (p. 75):

1. **the step is repaired**: the narrative resumes as if nothing had happened;
2. **the step restarts**: the problem is cleared, we resume at the beginning of the step;
3. **the use case fails**: "the use case ends", "fail!".

In the first two cases, there is no need to write where we resume: it is obvious. In the third, the steps have already put interests in safety. Writing "go to step xxx" makes the text heavier and is rarely necessary (p. 76).

### Indentation

```
2a. Insufficient funds:
    2a1. System notifies customer, asks for a new amount.
    2a2. Customer enters new amount.
```

### Failure within failure

Continue indentation and numbering as long as it is readable, then extract a sub-use case (p. 76).

Book example (p. 76):

```
6a. Clerk decides to exit without completing minimum information:
    6a1. System warns Clerk it cannot finalize the form…
        6a1a. Clerk chooses to continue entering loss or to save as "intermediate".
        6a1b. Clerk insists on exiting…: System discards saves and exits.
```

**Practical limits**: about **3 pages** of text and **4 levels of indentation**. Beyond that, extract (p. 77). Creating a use case has a real cost: header, label, tracking, maintenance (p. 77).

## Propagating failures

A low-level failure propagates as a high-level failure. The caller does not want to know *why* the subgoal failed, only **that it failed** (p. 77).

The book's image: the "striped trousers". The belt is the goal; each leg is the set of success or failure scenarios; each stripe is a scenario. A sub-use case is a small pair of trousers: the caller looks only at the output, left leg (success) or right leg (failure) (p. 78).

This mechanism avoids the combinatorial explosion of scenarios (p. 77).

## Technology or deferred variations

A separate section, rarely used: mark a difference in **means**, not in behavior — "what we do is fundamentally the same, how we do it differs" (p. 79).

Examples: paying by check, transfer or credit note; identifying the customer by card, fingerprint or eye scan (p. 79).

The marker goes on the relevant step, without polluting the main success scenario:

```
1. Customer identifies self, bank and account #.

Technology variations
1a. Customer identification is done with one of
    - bank card and PIN
    - eye scan
    - fingerprint
```

Careful: if conditions and actions are put there, the section is misused (p. 79).

## Extension use cases

An exceptional variant: move a whole branch into its own use case, with its triggering condition in the *Trigger* field, without the base use case naming it (p. 80-81).

The book has seen **three justified uses in six years** (p. 81). The typical case: many asynchronous services that do not disturb the main flow — a word processor's spell checker, for example, so team A does not have to modify "Write text" for each new service (p. 81-82).

Cost: the base use case does not know who extends it; without a tool, you cannot know (p. 81).

**Recommendation**: normal link by goal name in the step. Extension use cases remain the exception (p. 81).

## The `if` trap

The book is categorical: do not write `if` in scenarios (p. 69). A single one might pass; from the second on, the reader loses the thread, and there is always a third, then an `if` inside the `if`. Everyone who tried came back to extensions (p. 69).

Book counter-example: a "Perform clean spark plugs service" use case with 17 steps and nested `if`s — unreadable, and to be rewritten (p. 69).
