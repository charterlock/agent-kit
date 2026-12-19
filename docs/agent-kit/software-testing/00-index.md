# Introduction to Software Testing — reading map

Working reference for agents that **measure test sensitivity**: mutant, strong/weak kill, equivalent mutant, mutation score, operators per language.

**Source**: Paul Ammann & Jeff Offutt, *Introduction to Software Testing*, 2nd edition, Cambridge University Press, 2016 (ISBN 978-1-107-17201-2). **473-page** PDF, EPUB converted by calibre, **without printed page numbers**: all references (`p. 318`) refer to the **PDF page**, not to the bound edition (~345 pages).

**Slice**: chapters **2** (the fault/failure model and RIPR), **5** (coverage criteria and subsumption), and **9** (syntactic testing and mutation). The rest of the book — input space partitioning (ch. 6), graphs (ch. 7), logic (ch. 8), process management (ch. 10-14) — is not digested here; the excluded chapters are named below.

## File map

| File | Content | PDF pages |
|---|---|---|
| `01-ripr-model.md` | Fault/failure, testing vs debugging, the RIPR model | 49-50 |
| `02-coverage-criteria.md` | Test requirement, coverage criterion, subsumption, infeasibility | 107-118 |
| `03-mutation-testing.md` | Mutant, strong/weak kill, equivalent mutant, process, operators, selective mutation | 318-339 |
| `04-mutation-applications.md` | Subsumption, integration/OO mutation, specification mutation, input grammar mutation | 340-373 |

## What the book provides

- The **RIPR model** (Reachability, Infection, Propagation, Revealability): the four conditions for a fault to become an observed failure. It is the foundation that distinguishes "executing the code" from "detecting a defect".
- A **formal** definition of what a coverage criterion and subsumption are — the vocabulary for comparing criteria.
- The kit's most complete treatment of **mutation**: operators per language, strong/weak kill, equivalent mutant, mutation score, selective mutation, and the demonstration that mutation subsumes other criteria.

## What the book does not provide

- **No concrete tooling.** The cited tools (Mothra, muJava, Jester, SMV) are historical or pedagogical examples; the book gives neither configuration, nor operational threshold, nor run time. An agent that wants to run mutation must name the tool for its language (PIT, Stryker, mutmut, cargo-mutants…).
- **No score threshold.** Mutation 1.00 is declared "usually impractical" (p. 334), but no acceptable threshold is given: it is a team decision.
- **Coverage is not sensitivity.** The book formalizes this distinction (RIPR, ch. 2) without deriving a threshold rule for the other criteria.
- **No "when to run mutation" rule.** The book says it is a "high-end" criterion, costly (p. 325), and a "gold standard" for comparison; it does not prescribe a cadence.
- **The operators are dated.** The lists (Fortran 77 via Mothra, Java via muJava) illustrate the operator design principle; they cannot be copied as is onto a recent language.

## Chapters excluded from the slice

| Chapter | Why excluded |
|---|---|
| 1 | Historical context (Mars lander, etc.); the useful definitions are taken up again in ch. 2. |
| 3 | Test automation (JUnit): outside the mutation scope. |
| 4 | TDD/CI: already covered by `tdd-by-example` and `outside-in-tdd`. |
| 6 | Input space partitioning: input criterion, not mutation. |
| 7 | Graph coverage: already partly covered by subsumption (ch. 9). |
| 8 | Logic coverage: likewise. |
| 10-14 | Process management, test plans, oracles: outside the mutation scope. |
