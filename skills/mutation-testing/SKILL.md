---
name: mutation-testing
description: Mutation testing — would my tests detect a fault? Mutants, score, equivalent mutants. When interpreting a coverage number or a surviving mutant.
---

# Mutation testing — Ammann & Offutt

Full reference: `docs/agent-kit/software-testing/` (`01-ripr-model.md` for the RIPR model, `02-coverage-criteria.md` for criteria and subsumption, `03-mutation-testing.md` for the core, `04-mutation-applications.md` for integration/specification/grammars). PDF pages (converted EPUB edition, no printed folios).

**Scope**: this skill owns **test sensitivity** — the question "would my tests detect a fault, or do they merely execute the code?". It does not own the TDD cycle (`tdd-by-example`), nor acceptance testing (`outside-in-tdd`), nor test readability (`clean-code`), nor the architectural boundary (`clean-architecture`).

**Reading postulate**: coverage measures execution, not detection. The RIPR model (reachability, infection, propagation, revealability) is the distinction: 100% coverage may have satisfied only the first of the four conditions (p. 50). Mutation is the only family of criteria that requires propagation to the output (p. 318).

## 1. The hard rules

1. **A mutant is killed only if the output differs.** `t` kills `m` if and only if the output of `t` on the program differs from the output on the mutant (p. 329). Covering the line is not enough: the assertion must *see* the divergence (revealability, p. 50).
2. **One mutant = one single application of one single operator.** Do not stack changes; higher order mutants are an advanced exception, not the rule (p. 324).
3. **Discard equivalent mutants before computing the score.** An equivalent mutant is an infeasible test requirement (p. 328, 334). Detecting one is undecidable (p. 332): prove it case by case, do not invent it.
4. **The score is computed on non-equivalent mutants.** `mutation score = mutants killed / (mutants − equivalents)` (p. 334). Including equivalents in the denominator artificially lowers the score.
5. **A score of 1.00 is "usually impractical"** (p. 334). Aim for a threshold decided by the team, not perfection.
6. **Operators are per language.** The list of 25 OO operators is Java-specific (p. 351-359); design or use the operators of the language's tool, do not transplant them.
7. **Mutation is an audit, not a TDD step.** It is a "high-end" criterion, more costly than the others (p. 325). Do not run it on every red/green; reserve it for a review or a critical module.
8. **Mutation does not prove correctness.** Testing shows the presence of faults, not their absence (p. 49). Killing every mutant says the suite *reacts*, not that the behavior is right.

## 2. Decision tree — what to mutate?

```
I am asked to check test sensitivity. What to mutate?
├─ code (method, class) ......................... program mutation (ch. 9.2.2)
│   ├─ must propagation be required? ............ strong kill (9.48), otherwise weak kill (9.49)
│   └─ is cost prohibitive? ..................... selective mutation (9.50) or sampling (p. 335)
├─ the connection between components ............ integration mutation (IPVR, IUOI, IPEX, IMCD, IREM — p. 349-351)
├─ a state machine / specification .............. specification mutation + model checker (p. 359-363)
└─ inputs (formats, messages, XML) .............. grammar mutation → invalid inputs, security (p. 364-373)
```

**Strong vs weak kill**: weak checks infection, not propagation — cheaper, very close in practice (p. 330). Strong is the canonical definition of the score (p. 334). Choose and say which; never mix the two in one score.

## 3. The process (p. 333-334)

1. **Generate** the mutants (tool, automatic).
2. **Discard** detectable equivalents (heuristic), and flag the remaining ones as unproven.
3. **Run**: original first, then mutants; a killed mutant is not run further.
4. **Eliminate** tests that kill no mutant ("ineffective").
5. **Compute** the score on non-equivalents.
6. **Below threshold**: generate tests targeting the survivors, repeat.
7. **Inspect** the outputs of the effective tests and fix the faults found.

> In practice, if the software contains a fault, there will usually be a set of mutants that can only be killed by a test case that also detects that fault. (p. 334)

## 4. Warning signs

| Signal observed | Diagnosis | Action |
|---|---|---|
| A test covers a mutated line but does not kill the mutant | the assertion does not read the value that diverged (revealability) | strengthen the assertion, not coverage |
| A mutant survives when "it should fail" | probable equivalent mutant | prove it (algebra, slicing) or mark it unproven (p. 332) |
| The score drops after adding a test | the denominator includes equivalents, or a test became ineffective | recompute on non-equivalents |
| "100% coverage" brandished as proof | confusion between execution and detection (p. 50, 318) | raise the mutation score question |
| Running mutation on the whole repo at every commit | high-end, costly criterion (p. 325) | target a module, a class, a boundary |

## 5. Review checklist

- [ ] The mutated artifact is named (program, integration, specification, input grammar) and the right chapter is followed.
- [ ] Strong or weak kill is announced, and the score does not mix their definitions.
- [ ] Equivalent mutants are discarded, and the remaining ones are marked "unproven".
- [ ] The score is computed on non-equivalents, with the decided threshold.
- [ ] "Ineffective" tests are flagged with what they cover anyway.
- [ ] Each surviving mutant is named with the assertion that should have killed it.
- [ ] The tool is named (PIT, Stryker, mutmut, cargo-mutants…) — never "a mutation tool" without a name.

## 6. What the skill refuses

| Request | Answer |
|---|---|
| "100% coverage proves the suite is good" | Refuse: coverage measures execution; it can be 100% without detecting a single fault (p. 50, 318). |
| "The mutation score replaces acceptance testing" | Refuse: killing mutants does not say whether the expected behavior is right; acceptance testing remains the definition of "done" (`outside-in-tdd`). |
| "I mutate every element at once" | Refuse: one element at a time (p. 324); otherwise you do not know which change survived. |
| "The mutant survived, I ignore it and keep the score" | Refuse: a survivor is a missing assertion or an equivalence to prove (p. 332). |
| "I run mutation inside the red/green loop" | Refuse: it is a batch audit, not a cycle step (`tdd-by-example`). |
| "Mutation guarantees the program is correct" | Refuse: it shows the presence of faults, not their absence (p. 49). |

## 7. Response format

When you apply this skill, show:

1. **The mutated artifact** and the chapter followed (program / integration / specification / grammar).
2. **The tool** and the kill strength (strong/weak).
3. **The mutants**: number generated, equivalents discarded (and how), survivors named.
4. **The score** computed on non-equivalents, with the threshold and the gap.
5. **The ineffective tests** and what they cover anyway.
6. **The action per survivor**: the assertion to write, or the proof of equivalence.
7. **The limits**: unproven equivalents, cost, and what the score does not say.

## 8. Limits to state, never to hide

| Limit | Practical consequence |
|---|---|
| **Equivalent mutants are undecidable** | They cannot all be detected automatically (p. 332); the score carries some uncertainty. |
| **No universal threshold** | 1.00 is usually impractical (p. 334); the threshold is a team decision. |
| **Cost** | More mutants than any other criterion (p. 325); target it, do not systematize it. |
| **Dated operators** | Fortran 77 (Mothra) and Java (muJava) illustrate design, not current tooling (p. 329, 348). |
| **Not correctness** | Killing all mutants does not prove the behavior is right (p. 49). |
| **Partial subsumption** | Mutation subsumes neither COC nor CACC/RACC (p. 342-343); it is not a universal criterion. |
