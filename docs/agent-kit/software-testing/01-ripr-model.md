# Foundations: fault, failure, RIPR

Chapter 2 (p. 48-66 of the PDF), section 2.1 "Software Testing Foundations". Only the fault/failure model is digested here; the testing activities (2.2-2.6) remain outside the slice.

## Testing is observing, not proving

The starting point is a theoretical limit:

> Testing can show only the presence of failures, not their absence. (p. 49)

Finding all the failures of a program is **undecidable** (p. 49). The rest of the book is an answer to that limit: if one cannot prove the absence of faults, one can at least **choose which tests** to write, according to a criterion.

Three definitions fix the vocabulary (p. 49):

| Term | Definition (summary) |
|---|---|
| *Testing* (2.6) | Evaluating software by observing its execution. |
| *Test failure* (2.7) | Execution of a test that results in a software failure. |
| *Debugging* (2.8) | Finding the fault from a failure. |

Testing and debugging are two distinct activities: testing observes, debugging localizes. The book separates them from the start, and the whole mutation machinery will rest on that separation (the mutant *replaces* debugging: it says "there is a fault here", without localizing it in the real program).

## The RIPR model

For a fault to become an **observed** failure, four conditions must be met (p. 50):

| Condition | Question | In mutation (ch. 9) |
|---|---|---|
| **R**eachability | Does the test reach the location of the fault? | Reach the mutated line. |
| **I**nfection | Does the program state become incorrect after execution of that location? | The state after the mutated line differs. |
| **P**ropagation | Does the infected state propagate to an output or an incorrect final state? | The output differs. |
| **R**evealability | Does the tester observe the incorrect part of the final state? | The assertion reads the value that diverged. |

> Collectively, these four conditions are known as the fault/failure model, or the RIPR model. (p. 50)

**Revealability** is the condition one forgets: if the tester observes only the correct part of the final state, the failure is not revealed (p. 50). A test can reach, infect, and propagate without ever *revealing* — that is exactly what distinguishes execution coverage from defect detection.

The model also holds for **faults of omission** (missing code): when execution passes through the place where the missing code should have been, the ordinal counter — which is part of the state — necessarily has the wrong value (p. 50).

## Why this chapter underpins mutation

Mutation (ch. 9) is the only family of criteria in the book that requires **all four** conditions: graph criteria require only reachability, logic criteria add infection, and only mutation requires propagation to the output (p. 318). Chapter 2 therefore provides the vocabulary without which "killing a mutant" (reachability + infection + propagation) means nothing.

## What the chapter does not provide

- **No quantitative criterion**: RIPR is qualitative. "How many tests" is left to the criteria of chapter 5 and following.
- **Revealability is referred to ch. 4** (automation): the book says it will be addressed later, without formalizing it here.
