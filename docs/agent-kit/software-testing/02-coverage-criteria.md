# Coverage criteria and subsumption

Chapter 5 (p. 107-118 of the PDF). This chapter provides the formal vocabulary that mutation will reuse: what a criterion, a test requirement, coverage, and subsumption (which allows comparing two criteria) are.

## Requirement, criterion, coverage

The book defines a coverage criterion as a **recipe** for producing test requirements (p. 107-108):

| Definition | Content (summary) |
|---|---|
| *Test requirement* (5.23) | A specific requirement that a test must satisfy (a property to cover). |
| *Coverage criterion* (5.24) | A rule, or set of rules, that imposes test requirements on a set of tests. |
| *Coverage* (5.25) | The fraction of requirements satisfied by a set of tests. |
| *Minimal test set* (5.26) | A set of tests that satisfies all requirements, and from which no test can be removed without losing a requirement. |
| *Minimum test set* (5.27) | The smallest possible set that satisfies all requirements. |
| *Coverage level* (5.28) | The ratio of satisfied requirements to total requirements. |

The *minimal* / *minimum* distinction (5.26 vs 5.27) is useful and often neglected: *minimal* forbids removing a test, *minimum* requires that no smaller set exists. Finding a *minimum* is generally out of reach; aiming for *minimal* suffices.

## Subsumption

When two criteria overlap, they are compared by subsumption (p. 111):

> Definition 5.29 Criteria Subsumption: A coverage criterion C₁ subsumes C₂ if and only if every test set that satisfies criterion C₁ also satisfies C₂. (p. 111)

Two mechanisms produce subsumption (p. 111): the requirements of C₁ form a **superset** of those of C₂, or there is a **many-to-one** mapping between them. The canonical example: branch coverage subsumes statement coverage — covering all branches guarantees having covered all statements (p. 112).

**Subsumption ≠ set relation**: it is not the same thing as set inclusion, and it must hold for *all* test sets, not just some (p. 111).

## Infeasibility and subsumption

An **infeasible** test requirement cannot be satisfied by any test (p. 113). Two examples: dead code, and a logically impossible branch. Recognizing infeasibility is **undecidable** for most criteria (p. 113).

Infeasibility poisons subsumption: if C₁ subsumes C₂ but some requirements of C₂ are infeasible, then "C₁ subsumes C₂" can become false (p. 113). Chapter 9 will encounter exactly this problem with **equivalent mutants**: an equivalent mutant is an infeasible test requirement (it cannot be killed), and it must be set aside before computing the score.

## What the chapter does not provide

- **No complete hierarchy of criteria.** Subsumption is posited as a comparison tool, not applied exhaustively; the full ranking of the book's criteria comes progressively (ch. 6-9).
- **The chapter warns** that subsumption is "at best a very rough way to compare criteria" (p. 118): a criterion that subsumes another is not necessarily "better" in practice, only stronger in terms of requirements.
