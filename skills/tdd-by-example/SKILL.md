---
name: tdd-by-example
description: Kent Beck's TDD — red/green/refactor, Test List, Fake It, Triangulate. When looking for the next test or first test-first step, fixing a red bar or a flaky test.
---

# TDD — Kent Beck's method

Full reference: `docs/agent-kit/tdd/` (`01-rules-and-rhythm.md` for the core, `04-patterns.md` for the catalog, `05-mastering-and-limits.md` for the limits).

**Scope**: this skill owns the **test-first cycle** — when to write the test, which one to choose, how to make progress, how to isolate. It is the **inner loop**: a feature's entry — acceptance test in business language, WALKING SKELETON, completion criterion — belongs to `outside-in-tdd`; refining the scenario into **Given-When-Then** belongs to `specification-by-example`. The quality of an existing test (name, F.I.R.S.T., one concept) is in `clean-code`; the mechanics of a refactoring are in `refactoring`; architectural testability is in `clean-architecture`.

**Reading premise**: TDD manages **fear** by reducing the gap between decision and feedback (p. 10). It is neither a correctness guarantee nor a design procedure. An agent that applies these rules without being able to say "this test is not writable" contradicts the book.

## 1. Hard rules

1. **No production code without a prior red test.**
2. **Remove duplication when it can be removed.** After green, eliminate the duplication that refactoring can remove without changing behavior. When the duplication is a constant that is false for any other input (Fake It), refactoring cannot remove it: the next step is a **second test** (Triangulate), then generalization (p. 25).
3. **Never change model code on a red bar.** Return to green, write the missing test, start over.
4. **Do not generalize without a test that demands it.**
5. **Do not comment out, disable, or weaken a test to make the suite pass.**
6. **A test must be concrete, deterministic, and automated.** Otherwise TDD does not apply: say so.
7. **A test that sometimes passes is worse than no test**: it gives negative information.

Exceptions documented by Beck, not to be turned into practice: debugging `toString()` (p. 46), `tearDown()` written before its test (p. 84), private methods of a class created during a refactoring (p. 62). Each is local, motivated, and called out.

## 2. Decision tree — what to do now?

```
Is a test failing?
├─ yes, and I do not understand why
│   ├─ the test is too big ......... Child Test: extract the broken part
│   ├─ I changed model code ....... return to green, write the missing test
│   └─ the test depends on chance/time . make it deterministic or remove it
├─ yes, and it is the expected test
│   ├─ the implementation is obvious .. Obvious Implementation
│   ├─ it is not ...................... Fake It, then replace constants with variables
│   └─ the abstraction is uncertain ... Triangulate: second example
└─ no, everything is green
    ├─ duplication remains ............ refactor until eliminated
    ├─ a test from the list is ready .... write the next one (One Step Test)
    └─ nothing is ready ............... add a smaller test (Starter Test)
```

**Choosing the next test**: "find a test that will teach you something but which you have confidence you can make work" (p. 87). If the next one blocks, step back two steps.

## 3. Writing the test

Recommended order:

1. **Assertion first** (Assert First, p. 99): write the expected result before constructing the input. This separates "what is the right answer?" from "how do I verify it?".
2. **Evident Data** (p. 101): the assertion must show the calculation, not a magic constant. `100 / 2 * (1 - 0.0015)` rather than `49.25`.
3. **Minimal data** (Test Data, p. 100): if 1 and 2 have no conceptual difference, use 1. Do not scatter meaningless values.
4. **Desired API**: write the test as you would like to read the API, not as the existing implementation constrains it (p. 17).
5. **One behavior per test**, named by the behavior, and phrased in **Given-When-Then**: Given the context and concrete values, When the action, Then the observable result.

Test List before starting (p. 98): all known operations, their null version, and planned refactorings. Single use: do not lose the thread, do not tackle everything at once.

## 4. Choosing the implementation strategy

| Signal | Strategy | Moves |
|---|---|---|
| The implementation is short and safe | **Obvious Implementation** | Type it directly; if a red surprises you, downshift one gear |
| The design is not visible | **Fake It** | Constant → named constant → variable → parameter → expression |
| Two examples are needed to see the abstraction | **Triangulate** | Write a second example with **different values**, then generalize |
| The operation must work on a collection | **One to Many** | Implement without a collection, then migrate the data |

**Guardrail**: "Obvious Implementation is second gear. Be prepared to downshift if your brain starts writing checks your fingers can't cash" (p. 104).

**Fake It does not authorize generalizing without proof.** As long as the constant is true only for the current test, it cannot be removed by refactoring: changing its value would change behavior. The next step is a **second test** with different values (Triangulate), then the generalization the two examples impose (p. 25). If the general solution is visible, it can be written directly — Beck does so (p. 25).

**Triangulate trap**: its rules create an infinite loop (two assertions → abstraction → remove one assertion → simplify to a constant → new assertion). Use it only when the abstraction is genuinely uncertain (p. 104).

## 5. Eliminating duplication

Duplication is not only repeated code. It is also:

- **data** between test and code: the `10` that comes from `5 * 2` (p. 20, p. 55);
- **logic**: the same condition repeated (p. 20);
- **a dependency** between test and code, which prevents writing the next test without modifying the code (p. 19).

When the duplication is **false data** — the Fake It constant that holds only for the test —, refactoring cannot eliminate it without changing behavior. The second test is the missing proof (p. 25).

Safe refactoring sequence:

1. **Reconcile Differences**: bring two pieces closer until they are identical, then unify.
2. **Isolate Change**: extract the part to change into a method or object before changing it.
3. **Migrate Data**: temporarily duplicate the data, write in both formats, switch reads, delete the old one.
4. **Method Object**: when a method has too many parameters and local variables to be extracted cleanly.

**Last-step-trivial rule**: "if you want to make a big change, think about how the last step of the change could be trivial, then work backwards" (p. 123).

## 6. Warning signs

| Signal | Diagnosis | Action |
|---|---|---|
| The test breaks several things at once | Too big, not coupling | Child Test, isolate |
| Another test must be modified to make one test pass | Test/code dependency | Refactor to decouple |
| The test fails depending on execution order | Test coupling | Fixture recreated per test, no mutable global |
| The test sometimes passes | Non-deterministic | Remove or make deterministic; do not tolerate |
| The test checks a private field | White box | Improve the design or use the public protocol |
| The test cannot fail | Assertion too weak | Specific assertion, exact expected value |
| The test protects a deleted class | Obsolete structural test | Delete after confirming no confidence is lost |
| The mock does not resemble the real object | Unfaithful double | Test the double, then reapply it to the real object |
| An expensive resource is global | Hidden coupling | Pass the resource as a parameter |

## 7. Isolated tests and doubles

**Isolation** (p. 97): "tests should be able to ignore each other completely". One broken test must produce **one** problem. Consequences: order-independent, fixture recreated, no mutable global variable.

**Choosing the double**:

| Need | Tool |
|---|---|
| Replace a slow/expensive internal resource (clock, file system) | **Mock Object** |
| Verify that an object communicates with a collaborator | **Self Shunt** |
| Verify the **order** of calls | **Log String** |
| Trigger a rare error path | **Crash Test Dummy** |

**Cost of the mock**: it forbids global resources and forces dependencies to be passed as parameters. This is presented as a coupling benefit (p. 112). The risk is that it does not behave like the real object: test it too.

**Arbitration with GOOS — what not to mock.** Only mock what you **own** (GOOS, p. 69). A third-party resource (library, HTTP client, SDK, partner protocol) is not doubled: it is adapted behind a thin interface, and it is the interface that is replaced. Beck's rule targets an internal resource whose behavior you control; it does not authorize simulating a type whose rules and evolutions you do not control.

## 8. End of session

| Context | Rule | Reason |
|---|---|---|
| Solo | **Broken Test**: leave the last test broken | Resume the thread without searching for what to do |
| Team | **Clean Check-in**: all tests green | Restart from a state of confidence |
| Stuck | **Break**, then **Do Over** if the code is a disaster | Fatigue degrades judgment, which increases fatigue |
| Reported defect | **Regression Test**: the smallest failing test | Prove the defect before fixing it |

## 9. Review checklist for a test suite

- [ ] Does each test have a name describing an observable behavior, and is it phrased in Given-When-Then (Given context, When action, Then observable result)?
- [ ] Can each test fail for a precise reason, and does it fail for that reason?
- [ ] Are tests independent of order and global state?
- [ ] Are assertions specific (`assertEquals` on the exact value, not `assertNotNull`)?
- [ ] Is the data minimal and is its relation to the expected result visible?
- [ ] Does no test depend on an uncontrolled resource without a double?
- [ ] Does no test verify an implementation detail without an explicit reason?
- [ ] Is duplication between tests factored into a fixture, without making tests unreadable?
- [ ] Are obsolete tests (structure gone) deleted, with the lost confidence named?
- [ ] Does the suite run fast enough to be launched at every step?

## 10. What the agent must refuse

- **"I'll write all the tests first, then all the code."** — That is batch test-first, not TDD: one test, one red, the smallest green, refactor, then the next test.
- **"I'll test afterwards."** — "You won't test after" (p. 98).
- **"The test is too hard to write, I'll code first."** — That is the signal that the design or split is bad, or that TDD does not apply. Say so, do not work around it silently.
- **"I commented out the test to make the suite pass."** — Forbidden (p. 116).
- **"I deleted the test, it was redundant."** — Name the lost confidence and the structure gone (p. 38, p. 49).
- **"TDD guarantees it's correct."** — No: it is an attractor, not a guarantee (p. 134).
- **"TDD covers concurrency."** — No (p. 11).
- **"Coverage proves the suite is good."** — No: it measures execution, not assertion sensitivity; sensitivity is in `mutation-testing`, not in Beck.
- **"I wrote model code without a test, but it was obvious."** — No (p. 46).

## 11. Expected response format

When you apply this skill, show:

1. **The test chosen** and why it is the next step (One Step Test).
2. **The test**, preceded by the scenario in Given-When-Then, with the assertion first.
3. **The red**: the exact reason for the failure.
4. **The implementation** and the strategy used (Fake It / Triangulate / Obvious).
5. **Remaining duplication** and the refactoring that eliminates it.
6. **Green status**: which tests pass, which remain on the list.

If a step cannot be taken (non-deterministic test, unmockable dependency, unobservable behavior), write it explicitly rather than skipping it.

## Team convention — scenario tests live in the use case mirror file (01/01/2027)

- Application use cases are classes with `execute(input)`; each has a mirror test file
  `tests/usecases/<usecase>.test.ts` (or `<usecase>_test.py`) with multiple tests.
- Acceptance scenarios `S<n>` are `it("S1 — Given ... When ... Then ...", ...)` blocks
  inside that mirror file (or in the mirror file of the use case that carries the
  behaviour); do not create one file per scenario (`tests/x_s1.test.ts`). Ticket
  `test-path` lists the mirror files.
- One test = one behaviour = one Given-When-Then, <= 40 lines. Reference:
  `agent-kit-startup/63-convention-usecase-execute-tests-miroirs.md`.

