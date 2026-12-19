# Mutation — applications and theory

Chapter 9, sections 9.2 (subsumption), 9.3 (integration/OO), 9.4 (specification), 9.5 (input grammars). PDF pages 340-373.

## Subsumption through mutation

Mutation is presented as the strongest criterion in terms of defects found — and the most costly (p. 340). Part of the chapter shows that it **subsumes** other criteria: for each requirement of a criterion, a mutant is constructed that can only be killed by the tests satisfying that requirement (p. 340).

| Criterion | Operator that produces it | Subsumed? |
|---|---|---|
| Node coverage | `BSR` (bomb statement) | yes |
| Edge coverage | `ROR` (`trueOp`/`falseOp`) | yes |
| Clause coverage | `ROR`+`COR`+`LOR` | yes |
| General Active Clause Coverage | replacing a clause with `true`/`false` | yes |
| Combinatorial coverage | — (no operator produces 2ᴺ mutants) | **no** |
| CACC / RACC | — (require **pairs** of tests, mutation kills mutant by mutant) | **no** |
| All-defs | statement deletion (`Δsᵢ → null`) | yes (strong mutation) |

The subtlety: local criteria require only reachability, while mutation requires **also** propagation. So a test may satisfy a criterion without killing the associated mutant. Subsumption is therefore established on **weak mutation**, which imposes only the local requirements (p. 340).

The chapter points out what is **not** subsumed: combinatorial coverage (2ᴺ growth, p. 342), CACC and RACC (relations between **pairs** of tests, p. 343), and all-uses (no published operator produces it, p. 344).

## Integration and object mutation

Integration mutation — or *interface mutation* — mutates the **connections** between components, around method calls (p. 349). The basic operators:

| Operator | Effect |
|---|---|
| **IPVR** | Replaces a parameter of a call with another variable of compatible type. |
| **IUOI** | Inserts a unary operator on a parameter of a call. |
| **IPEX** | Swaps two parameters of compatible type. |
| **IMCD** | Deletes a method call (replaces the return value with a default constant). |
| **IREM** | Modifies the expression of a `return` (via UOI/AOR). |

The opening example is the 1999 Mars lander: one component sent miles, the other expected kilometers (p. 349). Integration mutation targets exactly this kind of mismatch in assumptions between components.

For objects, the book adds **25 operators** organized by language feature (p. 351-359): encapsulation (`AMC`), inheritance (`IHI`, `IHD`, `IOD`, `IOP`, `IOR`, `ISI`, `ISD`, `IPC`), polymorphism (`PNC`, `PMD`, `PPD`, `PCI`, `PCD`, `PCC`, `PRV`), overloading (`OMR`, `OMD`, `OAC`), and Java features (`JTI`, `JTD`, `JSI`, `JSD`, `JID`, `JDC`). The justification is pedagogical: many programmers learned these features "on the job" and use them badly (p. 353).

## Specification mutation (FSM)

One can mutate a **specification** rather than a program, for example a finite state machine expressed in SMV (p. 359-363). The practical interest is twofold: FSMs describe behavior at a level close to the end user, and the verification community provides **model checkers** that automate counterexample generation (p. 361).

Two decisive points for specification mutation:

1. **Killing a mutant** = producing a sequence of states allowed by the original machine but rejected by the mutated machine (p. 362).
2. **The equivalent mutant becomes decidable**: the model checker works on a **finite** domain; if it produces no counterexample, one *knows* that the mutant is equivalent — unlike code, where it is undecidable (p. 363).

**Higher order mutants** (several simultaneous changes) are mentioned as useful when the changes interact without canceling each other, referring to Jia & Harman (p. 362).

## Input grammar mutation (invalid inputs)

A grammar can describe the syntax of a program's **inputs**. Mutating it produces **invalid** inputs, whose interest goes beyond formal correctness (p. 370):

> From a practical perspective, invalid inputs sometimes matter a great deal because they hold the key to unintended functionality. (p. 370)

Unhandled invalid inputs are the gateway to vulnerabilities: buffer overflow (input too long), HTML/JavaScript/SQL injection (p. 370). Mutating the grammar is therefore also a **stress and security** tool, not only a compliance one.

Four grammar operators (p. 370-372): non-terminal replacement, terminal replacement, deletion, duplication ("stutter"). Unlike a program, here **the mutants are the tests**: valid and invalid strings are generated, with no notion of kill (p. 370). The book specifies that experience with grammar operators is much less than with program operators, so the list is "much less definitive" (p. 372).

The analogue of the equivalent mutant is resolved here **by a recognizer**: one checks whether the generated string is still in the grammar (p. 373). The problem is solvable, unlike for code.

## What the chapter does not provide

- **Subsumption is an "advanced" topic**, presented as a proof of concept, not as a daily selection tool.
- **The 25 OO operators are Java-specific** and dated; they illustrate the principle, they are not transposable as is.
- **Model checking** is mentioned without being taught: the book refers to the verification literature.
