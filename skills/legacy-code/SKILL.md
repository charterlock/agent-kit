---
name: legacy-code
description: Changing code without tests — seams, Sprout and Wrap, characterization tests, breaking dependencies. When a class cannot be instantiated in a test or no safety net exists.
---

# Legacy Code — Michael Feathers' method

Full reference: `docs/agent-kit/legacy-code/` (`01` framework and algorithm, `02` seams, `03` Sprout, Wrap and editing without a net, `04` instantiating and running, `05` effects and characterization, `06` the 24 techniques). **Detail on demand**: `docs/agent-kit/legacy-code/07-quick-reference.md` (questions before touching § 2, Sprout/Wrap § 5 and 7, editing without a net § 8, catalog § 9, full refusals § 10, checklist § 11, limits § 13).

**Scope**: changing code **without tests** — set up a safety net, break a dependency, add without endangering existing behavior. Transforming **with** a net is in `refactoring`; the next unit test is in `tdd-by-example`; test-first entry is in `outside-in-tdd`. "Legacy code is simply code without tests" (p. xvi): as long as behavior preservation cannot be proven, **you do not change, you gamble**. If you can neither name the effect nor write a test, the deliverable is a **blocking report**, not a silent gamble.

## 1. The hard rules

1. **Without a test, you do not know you preserved behavior** (p. 7). An uncovered diff is an assumption.
2. **Three questions**: what changes, how do we know they are correct, how do we know we broke nothing else (p. 8).
3. **A unit test runs fast and localizes** (p. 13-14); database, network, disk or configuration: it is not a unit test.
4. **Breaking a dependency is an incision, not a sin** (p. 18): the first step can be ugly, not wrong.
5. **One thing at a time** (p. 312): a diff that renames, moves and adds is not readable.
6. **Techniques make it testable, not pretty** (p. 325). Design comes later, under the tests.
7. **You characterize actual behavior, you do not test the desired one**: a characterization test has no moral authority (p. 188).
8. **You verify that the test exercises the path**: "any other way that the test could pass?" (p. 192).
9. **You name the enabling point**: a seam without it is not usable (p. 36).

## 2. The algorithm (p. 18)

1. Identify change points. 2. Find test points. 3. Break dependencies. 4. Write characterization tests. 5. Change and refactor under their protection.

It is a **priority order**: you start from the change, look for where the effect is visible, break only what blocks. Each episode leaves the feature **and** its tests.

## 3. Where is the blockage?

```
I need to change this code, with no tests.
├─ Instantiate the class in a harness? (04)
│  ├─ difficult parameter, constructor that creates its dependency or does work,
│  │  singleton/global, C++ include, onion parameter → 04 § 2-8, then catalog 06
│  └─ then run the method: private, sealed class, undetectable effect → 04 § 10-12
├─ Where to write the test? effects from the change, interception point, pinch point → 05 § 1, 4, 5
├─ Which test? characterize the real behavior (05 § 6); verify the branch (05 § 7)
└─ Ship today? add tested code (03 § 2-6); edit without a net (03 § 7)
```

**Sprout or Wrap**: the existing method communicates a clear algorithm → **Sprout Method** (p. 59) or **Sprout Class** if the class cannot be instantiated (p. 63); the new feature is as important as the old one → **Wrap Method** (p. 67) or **Wrap Class** (p. 71). These techniques add tested code, **not its usage**: the call must be covered (p. 59).

## 4. Writing characterization tests (p. 186)

1. Put the code in a harness. 2. Write an assertion you know will fail. 3. Let the failure tell the behavior. 4. Change the test to expect the observed behavior. 5. Repeat.

- **No "it should"**: you document what the code does.
- **Wrong behavior**: mark it **suspect** and escalate; do not erase it from the test, do not fix it in the same step (p. 188, 190).
- Test extremes and invariants (p. 189); **Method Use Rule**: test a method before using it (p. 189).

## 5. What the skill refuses

- "I refactor first, I'll write tests afterwards": that is the dilemma, not a solution; conservative technique from the catalog.
- "I added the tested method, so the feature is tested": the call is not covered (p. 59).
- "I adapt the test so it passes": it documents, it does not adjust (p. 188).
- "I fix all the bugs along the way": "we'll never finish" (p. 186); note, mark, escalate.
- "The test passes, so the branch is covered": it may pass through another path (p. 192).
- "The compiler found every usage": false with inheritance (p. 316).

Full list: `07-quick-reference.md` § 10.

## 6. Response format

1. **Change point**: file, lines. 2. **What is preserved** and how we prove it. 3. **The blockage**: instantiation, execution, observation or test point. 4. **The technique**, named, with page and enabling point. 5. **The tests written**: actual behavior, extremes, path exercised. 6. **The diff**: one thing, signatures preserved. 7. **What remains ugly** and why it is acceptable. 8. **What was not done**: bugs noted, dependencies not broken, limits.

An impossible step (no seam, no pair, signatures not preserved) is written down, it is not skipped.
