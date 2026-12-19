# Mutation testing — the core

Chapter 9 (p. 318-339 of the PDF), sections 9.1 and 9.2. This is the central chapter of the slice: mutation applied to code. The applications (integration, specification, grammars) and subsumption are in `04-mutation-applications.md`.

## What mutation is

Mutation starts from a simple idea: a mutant is a **syntactic variation** of an artifact — most often a program. If the tests do not make the mutant fail, it is because they do not "see" the change it introduces (p. 323).

> Mutation is always based on a set of "mutation operators," which are expressed with respect to a "ground" string. (p. 323)

Three definitions found the mechanics (p. 323):

| Definition | Content |
|---|---|
| *Ground string* (9.44) | A string that is **in** the grammar (for a program: the program under test). |
| *Mutation operator* (9.45) | A rule that specifies syntactic variations of a string. |
| *Mutant* (9.46) | The result of **one** application of a mutation operator. |

A mutant = a single application of a single operator. Theoretical and experimental evidence recommends **mutating only one element at a time**; "higher order mutants" (several changes) are an advanced exception, not the rule (p. 324).

## Killing a mutant, and the score

A test **kills** a mutant if the mutant's output differs from the original program's output (p. 325):

> Definition 9.47 Killing Mutants: Given a mutant m … and a test t, t is said to kill m if and only if the output of t on P is different from the output of t on m. (p. 329)

Mutation coverage is therefore defined by killing (p. 325):

| Criterion | Requirement |
|---|---|
| *Mutation Coverage* (9.34) | For each mutant m: kill it. |

Coverage boils down to the **mutation score**: the ratio of killed mutants to total mutants (p. 325). A set of tests that kills all mutants is said to be **adequate** with respect to those mutants (p. 334).

The book ranks mutation among the "high-end" criteria: more effective than most, but more costly, and used as a "gold standard" in studies comparing criteria (p. 325). The number of mutants is generally **larger than for any other criterion** (p. 325).

## The three mutants to set aside

Before counting the score, three categories must be set aside (p. 328):

| Category | Definition | Outcome |
|---|---|---|
| **Stillborn** | Syntactically illegal, caught by the compiler. | Do not generate, or discard immediately. |
| **Trivial** | Killed by almost any test. | Adds nothing. |
| **Equivalent** | Functionally identical to the program: always the same output, no test can kill it. | Infeasible test requirement; must be detected and set aside. |

> Detecting equivalent mutants, just like detecting infeasible paths, is an undecidable problem. (p. 332)

The equivalent mutant is the exact mirror of the infeasibility of chapter 5: undecidable in general, but **provable** case by case through algebraic manipulation or *program slicing* (p. 332). This is the part of mutation that remains human.

## Strong kill and weak kill

Two strengths of kill are distinguished (p. 330-331):

| Notion | Definition | Criterion |
|---|---|---|
| *Strong kill* (9.48) | The **output** of the mutant differs. | Strong Mutation Coverage (9.37) |
| *Weak kill* (9.49) | The **state** immediately after the mutated line differs, without requiring propagation. | Weak Mutation Coverage (9.38) |

Weak mutation checks infection but not propagation: an incorrect state that does not propagate counts as killed under weak, not under strong. The chapter's example shows it cleanly: `X = -6` infects (the state differs) but does not propagate (6 and 0 are both even), so it kills under weak, not under strong (p. 332). The book notes that the difference between the two is **very small in practice** (p. 330).

## The mutation process

The standard process (p. 333-334, Figure 9.2):

1. **Generate** the mutants of the program under test (automatic).
2. **Set aside** equivalent mutants, if possible by heuristic (automatic, partial).
3. **Run** the tests first on the original, then on the mutants; a mutant whose output differs is **dead** (strongly killed) and is no longer executed.
4. **Eliminate** tests that kill no mutant ("ineffective").
5. **Compute** the mutation score = dead mutants / non-equivalent mutants.
6. **If the score < threshold**, generate tests targeting surviving mutants, and start again.
7. **Examine** the outputs of the effective tests and fix the faults found.

> In practice, if the software contains a fault, there will usually be a set of mutants that can only be killed by a test case that also detects that fault. (p. 334)

This is the **fundamental premise** of mutation: killing the mutant requires a test that would also have detected the real fault. It justifies the whole procedure, but it is an empirical observation, not a theorem.

## Designing operators

Mutation operators are **per language**, and designed with two goals (p. 330): mimic typical programmer errors, or force known test heuristics. The `failOnZero()` operator is an example of the second goal: it forces the tester to give the value zero to every expression (p. 330).

The "effective" set of program operators retained by the book (p. 335-339):

| Operator | Effect |
|---|---|
| **ABS** | Wraps an expression with `abs()`, `negAbs()`, `failOnZero()`. |
| **AOR** | Replaces an arithmetic operator with another, or with `leftOp`/`rightOp`/`mod`. |
| **ROR** | Replaces a relational operator with another, or with `trueOp`/`falseOp`. |
| **COR** | Replaces a logical operator with another, or with `trueOp`/`falseOp`/`leftOp`/`rightOp`. |
| **SOR** | Replaces a shift operator with another or with `leftOp`. |
| **LOR** | Replaces a bitwise operator with another or with `leftOp`/`rightOp`. |
| **ASR** | Replaces an assignment operator with another. |
| **UOI** | Inserts a unary operator before an expression. |
| **UOD** | Deletes a unary operator. |
| **SVR** | Replaces a variable reference with another of the same type. |
| **BSR** | Replaces a statement with `Bomb()` (fails as soon as it is reached). |

`BSR` is the mutant that forces statement coverage: killing it requires reaching the statement. It is through this kind of operator that mutation subsumes local criteria (see `04`).

### Selective mutation

The cost comes from the number of mutants. Two reduction strategies (p. 335): **sample** randomly, or keep only the **effective** operators. An operator is effective if the tests that kill its mutants also kill, with very high probability, the mutants of the other operators (definition 9.50, p. 335). The book concludes that a reduced set (insertion of unary operators, modification of unary/binary ones) suffices for the essentials.

## What the chapter does not provide

- **No threshold.** The score 1.00 is "usually impractical"; the threshold is left to the tester (p. 334).
- **No current tool.** Mothra, muJava, and Jester are historical or pedagogical examples (p. 329, 348).
- **The number of mutants** is given as proportional to `O(Refs × Vars)` — a complexity bound, not a sizing plan (p. 329).
