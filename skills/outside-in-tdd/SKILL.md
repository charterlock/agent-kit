---
name: outside-in-tdd
description: Outside-in TDD (Freeman & Pryce) — WALKING SKELETON, acceptance test, double loop. When starting a feature test-first or deciding when it is done.
---

# Outside-in TDD — Freeman & Pryce

Full reference: `docs/agent-kit/goos/` (`02-walking-skeleton.md` for getting started and the cycle, `03-object-oriented-style.md` for design, `06-listen-to-the-tests.md` for the smells revealed by tests).

**Scope**: this skill owns **a feature's entry into the cycle** — the acceptance test, the WALKING SKELETON, the order of descent toward units, the role of mocks at boundaries. The unit cycle itself belongs to `tdd-by-example`; test quality as a unit of code belongs to `clean-code`; the direction of dependencies between components belongs to `clean-architecture`.

**Reading premise**: GOOS does not replace Beck, it frames him. Beck provides the inner loop, GOOS provides the outer loop and the completion criterion. An agent applying one without the other produces either clean units in a system that is never integrated, or acceptance tests without fine-grained design.

**Division of labor — who judges what.** The three testing skills overlap; this table settles it.

| Question asked | Skill |
|---|---|
| Is this test well written as a **unit of code**? (name, size, one concept, duplication, F.I.R.S.T.) | `clean-code` § 9 (`docs/agent-kit/clean-code/10-quick-reference.md`) |
| Is this test the **right step of the cycle**? (red first, smallest green, duplication removed) | `tdd-by-example` |
| Is this test the **specification of a feature**? (acceptance, suites, diagnosis, completion criterion) | this skill |

A review that applies all three grids in the same pass produces an unreadable report. Pick one grid and name the others as signals.

**Source limit.** None of the three skills measures assertion **sensitivity**: coverage says which code was executed, not whether a defect would be detected. That question belongs to `mutation-testing`.

## 1. Hard rules

1. **No feature without a red acceptance test.** The test demonstrates that the system cannot yet do it; it is what defines "done" (p. 39-40).
2. **The acceptance test speaks the domain language**, never that of the database, the web server, or a protocol (p. 39).
3. **Separate progress measurement from regression detection.** A new acceptance test is red and measures progress; a green acceptance test only turns red again through regression (p. 40).
4. **A unit test never replaces an acceptance test, and vice versa.** One does the design, the other drives the project (p. 40).
5. **Only mock types you own** (p. 69). A third-party type is adapted behind a thin interface, not mocked.
6. **Only mock peers, never internals** of the object under test: dependencies, notifications, adjustors (p. 58).
7. **A notification is one-way**: it returns no value, does not call back the caller, does not throw (p. 53).
8. **There is no safe default for a dependency** (p. 53). A dependency is passed to the constructor; a notification may have an empty default.
9. **A test that is hard to write is a design defect.** Refactor before continuing, not after (p. 44, 229).
10. **A test names a behavior, not a method** (p. 43, 248).

## 2. Decision tree — where to start?

```
I am starting a feature
├─ the system does not exist yet
│   └─ WALKING SKELETON first (p. 32):
│      the thinnest real slice, built, deployed and automatically tested
├─ the system runs
│   ├─ I know what "done" means ..... red acceptance test (p. 39)
│   └─ I do not know ............... the test IS the definition of done: write it
└─ the acceptance test is red, I go down
    ├─ where to start? ................... from the system's inputs (p. 43)
    ├─ which peer am I missing? .......... budding off: extract the interface as needed (p. 59)
    ├─ the unit test resists ............. listen to the test: fix the design (p. 44)
    └─ I do not know if it is done ....... the list of remaining cases, not intuition (p. 41)
```

**Order of descent**: external events → boundary objects → intermediate layers → domain model → output objects. The reverse order is explicitly discouraged: it builds unnecessary features while receiving the wrong feedback (p. 43).

## 3. The acceptance test

| Rule | Why |
|---|---|
| Business vocabulary only (p. 39) | It survives infrastructure changes and clarifies the need |
| One test per feature, not per screen or method | It is the unit of progress (p. 39-40) |
| The simplest success case first (p. 41) | Failure cases give little feedback and are demoralizing |
| Write the test you would like to read (p. 42) | It will be reread in six months; diagnosis is part of the design |
| Watch it fail, and read the message (p. 42) | An unexpected red signals a misunderstanding |
| Keep the list of failures and refactorings to do (p. 41) | The feature is done only when the list is empty |

The acceptance test **must not** know the database, the protocol, or the UI framework. If it depends on them, it no longer tests the feature but the infrastructure.

## 4. The double loop, concretely

1. Write the acceptance test. Watch it go red **for the right reason**.
2. Go down: which is the first boundary object that receives the event?
3. Unit loop (`tdd-by-example`): one test, one red, the smallest green, duplication removed.
4. Go back up: rerun the acceptance test. If it progresses, continue; if it does not progress, a unit test is missing.
5. Repeat until the acceptance test is green.
6. Review the tests: is the difficulty encountered a design signal? (p. 44)
7. Move the acceptance test into the regression suite (p. 40).

**Stopping point**: a feature is done when its acceptance test passes **and** the list of cases noted along the way is empty or explicitly abandoned (p. 41). Not when the code "seems to do" what was wanted.

**Splitting a feature that is too big.** GOOS gives no splitting method — it says so explicitly (p. 34). It gives a **validity criterion** for judging a proposed split:

- each slice has its own acceptance test in business language (p. 39);
- each slice is an "end-to-end slice" across the relevant parts of the system, not a layer (p. 4);
- a slice is done when its acceptance test is green and its list is empty (p. 41).

A split that produces slices not demonstrable end to end is not a split: it is a construction plan. For the **method** of splitting (story splitting), load `story-slicing`: it owns the moves and their timing; this skill keeps only GOOS's validity criterion.

## 5. The design that emerges

| Observed signal | Moves | Page |
|---|---|---|
| An object needs a global value (time, configuration, singleton) | Inject an abstraction in the constructor; the test reveals the dependency | 229-231 |
| The test needs to mock a concrete class | Extract an interface from the client's real need, not from the class | 235-237 |
| The constructor takes too many arguments | Look for those that are used together or share a lifetime and extract a concept | 238-240 |
| Too many expectations in one test | Distinguish *allow* (read) and *expect* (command) | 242-243, 278 |
| An object tests and notifies in the same method | Notification rather than logging: separate domain from infrastructure | 234 |
| The test is coupled to a generic production type | Write GUINEA PIG OBJECTS, independent of the domain | 284 |

**Peer stereotypes** (p. 50-53): DEPENDENCY (indispensable, no safe default), NOTIFICATION (one-way, empty default possible), ADJUSTOR (policy or presentation adapter). This classification is used to decide *where* to pass a peer and *how* to double it — not to label classes.

## 6. Warning signs

- The acceptance test mentions a table, an endpoint, or a CSS selector → it tests the infrastructure.
- A unit test starts by testing the domain model while the acceptance test does not exist → reversed order (p. 43).
- A mock appears for a third-party type → an adapter is needed (p. 69).
- A test fails for an unexpected reason and is repaired by loosening the assertion → the symptom is repaired, not the design.
- An acceptance test stays red "in the meantime" → it must be taken out of the regression suite (p. 40).
- The test name contains `test` + a method name → it describes the API, not the behavior (p. 43).
- Two successive `build()` calls on a TEST DATA BUILDER share mutable state → poorly isolated safe default (p. 260).

## 7. Review checklist

1. Is the acceptance test written in business vocabulary, without technical detail?
2. Is the system tested end to end through the real process (build, deployment included), or against a double?
3. Is the suite separated: fast unit tests, green acceptance tests, acceptance tests in progress?
4. Do mocks cover peers we own, and not internals or third-party types?
5. Do the expectations distinguish reads (allow) and commands (expect)?
6. Did a difficult test produce a refactor, or a workaround?
7. Does the test name describe a feature behavior? (name quality as code: `clean-code` § 9)
8. Is the list of remaining cases empty or explicitly abandoned?

**Not** reviewed here: red first and step size (`tdd-by-example`), test cleanliness as a unit of code (`clean-code` § 9).

## 8. Explicit refusals

| Request | Response |
|---|---|
| "Write the code, we'll do the acceptance test afterwards" | Refuse: the test defines what "done" means (p. 39-40). |
| "Start with the domain model, it's simpler" | Refuse: we descend from inputs to outputs (p. 43). |
| "Mock the vendor class" | Refuse: only mock what you own; write an adapter (p. 69). |
| "This test is too hard, use a bytecode manipulation tool" | Point out that the tool hides feedback; fix the dependency (p. 233). |
| "One test per method, for coverage" | Refuse: test behavior, not methods (p. 43). |
| "Coverage is enough to prove the suite" | Refuse: high coverage is not a maintainability criterion (p. 44-45); test sensitivity is in `mutation-testing`. |
| "We'll see about integration at the end" | Point out the observed cost of late integration (p. 33). |
| "The feature is done, the acceptance test will pass later" | Refuse: green acceptance **and** empty list (p. 41). |

## 9. Response format

For each feature, show:

1. **The acceptance test** proposed, in business vocabulary, with its red.
2. **The order of descent**: which boundary object, which peer discovered, which interface extracted.
3. **The unit cycles**: test, red, implementation, duplication removed.
4. **Acceptance progress**: what is green, what remains.
5. **The design signals** encountered and the refactor that answers them.
6. **The completion verdict**: acceptance test green, list empty, or explicitly abandoned cases.

If the acceptance test cannot exist — no deployable environment, no end-to-end possible —, write it explicitly as debt and state what risk remains covered by nothing (p. 32-33).

## Team convention — use case classes and mirror scenario tests (01/01/2027)

- Drive one application use case at a time: a class `execute(input)` in
  `application/usecases/` with ports injected at construction.
- Its mirror test file `tests/usecases/<usecase>.test.ts` (or `<usecase>_test.py`) holds the
  behaviours **and** the ticket's acceptance scenarios as `it("S<n> — Given ... When ...
  Then ...")`; never a separate file per scenario. Reference:
  `agent-kit-startup/63-convention-usecase-execute-tests-miroirs.md`.

