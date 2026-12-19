---
name: specification-by-example
description: Specification by Example and BDD — executable examples, three amigos, Given-When-Then, living documentation. When a requirement arrives as a solution or a spec reads several ways.
---

# Specification by Example — Gojko Adzic

Full reference: `docs/agent-kit/specification-by-example/` (`01-getting-started.md` for benefits and living documentation, `02-deriving-scope.md` for pattern 1, `03-specifying-collaboratively.md` for pattern 2, `04-illustrating-examples.md` for pattern 3, `05-refining-automating.md` for patterns 4-5, `06-validating-evolving.md` for patterns 6-7). Printed page = PDF page − 23.

**Scope**: this skill owns the question "**how to specify expected behavior with executable examples, collaboratively?**" — the specification process (seven patterns) and its artifact (living documentation). It owns neither acceptance testing as the definition of "done" in the TDD loop (`outside-in-tdd`), nor story splitting (`user-stories`, `story-slicing`), nor the goal→actors→deliverables map (`impact-mapping`).

**Reading premise**: a requirement written in prose is ambiguous; a spec written in concrete examples and automated without translation becomes an executable acceptance test and reliable documentation (p. 20-23). Collaboration (business + dev + test) is the non-negotiable condition: a spec written alone, even exemplary, is a guarantee of costly maintenance (p. 77-78).

## 1. Hard rules

1. **Building right ≠ building the right product.** Technical practices (TDD, CI) ensure the first; Specification by Example ensures the second (p. 3). Both are required.
2. **A requirement is often a solution, not a problem.** The business user is not a software designer (p. 19); giving scope to the customer is asking them to design the software. Go back to why and who before accepting (p. 68).
3. **Tests = specifications; specifications = tests.** A spec written in very concrete examples serves as a test; automated without translation, it becomes an executable acceptance test. A single source of truth (p. 21-23).
4. **No collaboration, no Specification by Example.** Specs written in isolation (by devs or testers) guarantee costly-to-maintain tests (p. 77-78). Business, dev, and test are present when the spec is defined.
5. **Examples are the target and the completion criterion.** If the system works for all key examples, it satisfies the agreed spec (p. 20). A yes/no example verifies nothing (p. 96).
6. **Do not replicate business logic in the test layer**, nor verify business logic through the UI (p. 147, 149). Automate under the skin of the application, along boundaries.
7. **Living documentation is a delivery artifact**, as vital as code (p. 35). It goes into version control, stays in business language, and its clarity is not technical debt.
8. **Wait for events, not elapsed time** (p. 170). Fixed `sleep` calls produce flaky tests.
9. **A kit US remains the canonical spec.** When the scenario arrives with an identifier `S<n>` (US from `docs/us/`), the test *projects* it: its name carries `S<n>`, it reuses the concrete values, and the scenario is neither reformulated, renumbered, nor completed. A behavior change goes through the PO. Contract: `docs/agent-kit/scenarios-executables.md`.

## 2. Decision tree — where to start?

```
I am given a requirement. What to do with it?
├─ Is it a disguised solution? ............... yes → go back to the problem (why / for whom, p. 68)
│   ├─ no scope control ...................... ask "how would this be useful" (p. 73)
│   └─ scope control ......................... derive scope from objectives (p. 67-75)
├─ Scope is fixed, need to specify ........... who must be in the room?
│   ├─ kickoff / large domain ................ big workshop with all teams (p. 79)
│   └─ frequent clarifications ............... "Three Amigos": business + dev + tester (p. 79-81)
├─ The spec is in prose ...................... illustrate it with concrete examples, no yes/no (p. 95-106)
├─ The spec is in raw examples ............... refine it: Given-When-Then, business language, self-explanatory (p. 119-135)
├─ The spec is refined ....................... automate it without changing it (p. 136-160)
├─ The spec is automated ..................... validate it frequently, manage failing tests (p. 162-181)
└─ Specs accumulate .......................... organize them into living documentation, evolve the language (p. 183-197)
```

**The exit question**: "is this example readable by a business user, executable by a dev, and maintainable by a tester?" If any of the three says no, the spec is not finished.

## 3. The process (the seven patterns, p. 19-24)

1. **Derive scope from objectives** — start from the business goal, not the suggested solution.
2. **Specify collaboratively** — business, dev, and test together.
3. **Illustrate with examples** — precise, complete, realistic, readable.
4. **Refine the spec** — what the software does, not how; Given-When-Then (Given context, When action, Then observable result).
5. **Automate without changing the spec** — no translation, a single source of truth.
6. **Validate frequently** — the spec stays in sync with the code.
7. **Evolve the documentation** — organize, name by personas, listen to the docs.

These steps do not follow one another all at once: they are **just-in-time**, at the start of the relevant iteration or milestone (p. 18).

## 4. Warning signs

| Signal observed | Diagnosis | Action |
|---|---|---|
| The requirement describes clicks and fields | a UI solution, not a behavior (p. 20) | ask why, then restate as behavior |
| The spec contains yes/no answers | an example that verifies nothing (p. 96) | replace with a concrete example with input data and expected output |
| Devs cannot automate testers' tables | specs written in isolation (p. 78) | move to three amigos, pair dev + tester |
| The test layer reimplements business logic | duplication, specs coupled to code (p. 147) | automate under the skin, keep a single source of truth |
| `sleep` calls in specs | waiting for time instead of events (p. 170) | wait for the event, make async optional |
| Tests disabled in place | a suite rotting without trace (p. 181) | known-regression pack + control of disabled tests |
| Specs in technical jargon | docs no longer readable by the business (p. 132) | base the language on personas, evolve the language |

## 5. Review checklist

- [ ] Scope was derived from a business goal, not accepted as a solution.
- [ ] Why and who are established for each requirement.
- [ ] The spec was produced collaboratively (business + dev + test), not in isolation.
- [ ] Examples are concrete (real data, no yes/no, no abstract classes).
- [ ] The spec is refined: behavior, not design; Given-When-Then; business language.
- [ ] Automation did not change the spec (no translation, no logic replication).
- [ ] Validation is frequent, with management of failing tests.
- [ ] Living documentation is organized, versioned, and its language is evolving.

## 6. What the skill refuses

| Request | Response |
|---|---|
| "The client said this, we'll implement it" | Refuse: a requirement is a solution to trace back to the problem (p. 19, 66); ask why/for whom. |
| "I'll write the spec, then hand it to the devs" | Refuse: a spec written alone is a guarantee of costly maintenance (p. 77-78); collaboration is mandatory. |
| "The test just says 'it works'" | Refuse: a yes/no example verifies nothing (p. 96); demand concrete input → expected output. |
| "I copy the business logic into the test" | Refuse: replicating logic means two sources of truth (p. 147); automate under the skin. |
| "I validate the logic by clicking in the UI" | Refuse: business logic is not verified through the UI (p. 149); the UI only verifies UI functionality. |
| "We'll document later, once the code is done" | Refuse: living documentation is a delivery artifact, produced as you go (p. 35), not post-processing. |
| "I'll reformulate scenario `S1` while automating it" | Refuse: the US remains the spec; the test projects it under the same `S<n>`, without rewriting it (`docs/agent-kit/scenarios-executables.md`). |
| "I'll replace the acceptance test with these specs" | Refuse: the executable spec is the *what*; the acceptance test as the definition of "done" in TDD is elsewhere (`outside-in-tdd`). |

## 7. Response format

When you apply this skill, show:

*If the scenario already arrives with its `S<n>` (rule 9), skip points 1 and 4: show the test, the command that proves it, and what you did not change.*

1. **The requirement** restated as objective → problem → behavior, or the justified refusal.
2. **The collaboration model** chosen (workshop, three amigos, pair-writing) and why.
3. **The key examples** with their concrete input data and expected output.
4. **The refined spec** (Given-When-Then, business language), distinct from any software design.
5. **The automation strategy** (system boundary, under the skin, without replicating logic).
6. **The place in living documentation**: how the spec will be organized, versioned, and how its language evolves.

## 8. Limits to state, never to hide

| Limit | Practical consequence |
|---|---|
| **No fixed tool** | Concordion, FitNesse, and Cucumber are examples (p. 21-22); the tool is named per language (Cucumber, SpecFlow, behave…). |
| **No formalized pattern catalog** | The seven patterns are not documented in Alexander's sense (p. 17); no forces/changes to cite. |
| **Emergent scope derivation is outside the book** | Feature injection, effect mapping, story mapping are mentioned (p. 76), not described. |
| **Model less suited to UI** | The documentation-centric model holds for complex business processes; a UI-centric project will gain less from it (p. 35). |
| **No proof of anti-regression effectiveness** | Regression detects only 23% of defects (Capers Jones, p. 29); the benefit is documentation, not the net. |
