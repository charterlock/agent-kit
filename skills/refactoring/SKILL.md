---
name: refactoring
description: Changing structure without changing behavior — Fowler smells, mechanics, tests before and after. When restructuring working code or reviewing a "refactoring" diff.
---

# Refactoring — Martin Fowler's method

Full reference: `docs/agent-kit/refactoring/` (`01-principles.md` for the rules, `03-smells.md` for diagnosis, `04` to `06` for the catalog, `07` for large-scale work and tools).

**Scope**: this skill owns the **behavior-preserving transformation** and Fowler's catalog (22 smells, named mechanics). Martin's 66 heuristics and unit-level quality are in `clean-code`; the test-first cycle is in `tdd-by-example`; component boundaries are in `clean-architecture`. The Boy Scout Rule from `clean-code` does not exempt you from the safety net of tests: see `docs/agent-kit/skills-map.md`.

**Reading premise**: refactoring is not aesthetic cleanup. It is a technique that requires a **test safety net**, **unchanged observable behavior**, and a **rhythm** of small steps. An agent that restructures without being able to prove behavior preservation is not refactoring: it is rewriting, or improvising.

**Two catalogs, two uses.** This skill uses **Fowler's 22 smells** and their mechanics. **Martin's 66 heuristics** (ch. 17 of *Clean Code*) are for naming a review symptom, not for choosing a transformation: they are in `clean-code`. The Boy Scout Rule from `clean-code` does not exempt you from the test safety net described below.

## 1. Hard rules

1. **No refactoring without tests.** "If you want to refactor, the essential precondition is having solid tests" (p. 73). If tests are missing, write them first — or refuse.
2. **Observable behavior does not change.** Not the result, not the public API, not a visible side effect. "Any user, whether an end user or another programmer, cannot tell that things have changed" (p. 47).
3. **One hat at a time.** Add a feature **or** refactor, never both in the same step. "You should always be aware of which hat you're wearing" (p. 47).
4. **Small steps, compiled and tested.** "Refactoring changes the programs in small steps" (p. 21). If a step breaks, the rollback is immediate.
5. **Stop when you can no longer prove it.** "Stopping is the strongest move in the refactorer's repertoire" (p. 333). An unfinished but green refactoring can be delivered; a refactoring you are no longer sure of is thrown away.
6. **Name the refactoring.** "The name is important to building a vocabulary of refactorings" (p. 85). A diff with no name is suspect.
7. **Refactor first, add afterwards.** "First refactor the program to make it easy to add the feature, then add the feature" (p. 17).

## 2. Before starting: four questions

| Question | If the answer is no |
|---|---|
| Do I have a test that fails if I break this behavior? | Write the test, or refuse. |
| Can I name the refactoring I am about to apply? | Read `03-smells.md` and the matching entry, or do not touch anything. |
| Does the code already work correctly? | Do not refactor: "code has to work mostly correctly before you refactor" (p. 56). |
| Am I adding behavior? | Take off the refactoring hat, or move the behavior change out of the diff. |

**When not to refactor** (p. 56-57): when you need to rewrite, near a deadline, or when the code does not work. But: "Not having enough time usually is a sign that you need to do some refactoring" (p. 57).

**GOOS trigger — the difficult test.** A test that is **difficult to write** is a signal about the production code's design, not a reason to complicate the test: "When we find a feature that's difficult to test, we don't just ask ourselves how to test it, but also why is it difficult to test" (GOOS, p. 44). The refactor happens **before** continuing the feature, while the problem is fresh. This does not exempt you from the four questions above: you need a green test protecting the behavior before touching the structure.

## 3. Diagnose before operating

A smell is a **hypothesis**, not a verdict: "no set of metrics rivals informed human intuition" (p. 63). Never refactor on the basis of a counter alone.

### Decision tree

```
Does the code get in the way of a specific change?
├─ No → do not refactor. No dedicated slot.
└─ Yes → what is the dominant symptom?
   ├─ A method that is too long / a comment explains a block
   │  → Extract Method, then Replace Temp with Query if the temporaries get in the way
   ├─ Behavior is elsewhere than in the data it uses
   │  → Move Method (or Move Field first)
   ├─ A class changes for several reasons / too many fields
   │  → Extract Class; if it is no longer used → Inline Class
   ├─ A change touches ten classes
   │  → Move Method / Move Field to group them, then Inline Class if useful
   ├─ A switch on a type
   │  → Replace Type Code with Subclasses (or State/Strategy if the code changes)
   │     then Replace Conditional with Polymorphism
   ├─ The same 3-4 data items travel together
   │  → Extract Class, Introduce Parameter Object, Preserve Whole Object
   ├─ An overlong signature
   │  → Preserve Whole Object / Replace Parameter with Method / Introduce Parameter Object
   ├─ Two hierarchies grow together
   │  → Tease Apart Inheritance (big refactoring) or Move Method/Move Field
   ├─ Refused inheritance (subclass uses only part of it)
   │  → Push Down Method/Field; if it is the interface that is refused →
   │     Replace Inheritance with Delegation
   ├─ Excessive delegation / getter chain
   │  → Remove Middle Man or Hide Delegate, depending on the desired dosage
   └─ A `null` tested everywhere
      → Introduce Null Object
```

**Triage rule**: deal first with the smell that **blocks the requested change**, not the most visible one. "You don't decide to refactor, you refactor because you want to do something else" (p. 49).

### Quick triage table

| Smell observed | First move |
|---|---|
| Duplicated code | Locate the exact duplication → `Extract Method`, `Pull Up Method` |
| Long method | Name the intention → `Extract Method` |
| Large class | Look for field groups → `Extract Class` |
| Too many parameters | Check whether the data already exists → `Preserve Whole Object` |
| Divergent change | Separate the causes → `Extract Class` |
| Shotgun surgery | Group them → `Move Method`, `Move Field` |
| Feature Envy | Move → `Move Method` |
| Data clumps | Create the missing object → `Introduce Parameter Object` |
| Primitive obsession | Enrich the type → `Replace Data Value with Object` |
| `switch` on a type | Build the hierarchy → `Replace Type Code with…` |
| Parallel hierarchies | Break the parallelism → `Tease Apart Inheritance` |
| Lazy class | `Collapse Hierarchy`, `Inline Class` |
| Speculative generality | Check actual usage → `Collapse Hierarchy`, `Remove Parameter` |
| Temporary field | Isolate the algorithm → `Extract Class` |
| Message chain | Hide the delegate, or move the behavior |
| Middle Man | `Remove Middle Man` |
| Inappropriate intimacy | `Move Method`, `Move Field`, `Change Bidirectional…` |
| Divergent interfaces | `Rename Method`, `Extract Superclass` |
| Incomplete library | `Introduce Foreign Method`, `Introduce Local Extension` |
| Data class | Give it responsibilities → `Move Method` |
| Refused inheritance | `Push Down…`, `Replace Inheritance with Delegation` |
| Explanatory comment | Replace it with code → `Extract Method`, `Rename Method` |

## 4. Running a refactoring

1. **Write or check the test** covering the area. If it does not exist, the first step is to write one — and that is a change of hat.
2. **Name** the refactoring and its entry.
3. **Apply the mechanics** one step at a time. The mechanics are a memory aid: "if I run into a bug, I back out the step and take the smaller steps" (p. 85).
4. **Compile and test after each step** that allows it.
5. **Delete leftovers**: temporary delegation, dummy parameter, old `deprecated` method.
6. **Reread the diff**: no line may add behavior.
7. **Stop** as soon as the functional objective is reached.

**Rhythm**: "test, small change, test, small change, test, small change" (p. 45). "It is the rhythm that makes for refactoring, not the individual notes" (p. 333).

**If a test breaks**: do not debug forward. "Go back to your last known good configuration. Replay your changes one by one. Run the tests after each one" (p. 334).

## 5. Refactoring or feature: the boundary

| Situation | Verdict |
|---|---|
| Rename, move, extract, inline | Refactoring |
| Add a method, a parameter, a case | Feature — different hat |
| Replace a `switch` with polymorphism **without changing results** | Refactoring |
| Change a business rule "while we're at it" | Feature — move out of the diff |
| Turn `Employee`/`Department` into a composite | "not strictly a refactoring" (p. 276) |
| Fix a bug discovered along the way | Feature — note it on a list, finish the refactoring |
| Adapt a test because an interface changed | Allowed, and explained |
| Adapt a test so that it passes | Forbidden |

The book's device: a list beside the screen — "I always have an index card beside my computer" — of bugs and ideas to deal with afterwards (p. 335).

## 6. What a refactoring is not

- **Not an optimization.** Optimization changes structure for performance, often at the cost of readability (p. 47). Measure first: "measure performance, don't speculate" (p. 59).
- **Not a rewrite.** A rewrite starts from scratch and leaves two questions unanswered: "Who will foot the bill? How can you be sure that the new system does everything the old system used to do?" (p. 313).
- **Not a substitute for design.** "Refactoring is a complement to design" (p. 57); it allows a simple initial design, not an absent design.
- **Not a guarantee.** "Refactoring is a means rather than an end" (p. 320).
- **Not a decreed large-scale project.** "A big refactoring is a recipe for disaster" (p. 335). A big refactoring is nibbled away, guided by a need.

## 7. Limits to state, never to hide

| Limit | Practical consequence |
|---|---|
| Databases | **Behavior** moves freely, **fields** do not: go through accessors and migrate in one go (p. 54). |
| Published interfaces | Keep the old one, mark it `deprecated`, never copy the body (p. 55). |
| Concurrency | Mechanics assume a single process (p. 87); parameter-list refactorings are risky (p. 220); `Separate Query from Modifier` requires a synchronized third method (p. 228). |
| Reflection / dynamic calls | A rename breaks calls by string without the compiler seeing it (p. 87, 331). |
| Hard real time | A refactoring that changes a few milliseconds can be incorrect (p. 331). |
| Total preservation | "Total preservation of behavior is impossible to achieve" (p. 331). |
| Polymorphism | `Move Method` fails if polymorphism is not expressible on the target (p. 116). |
| Wrapper | `Introduce Local Extension` does not make the wrapper transparent for methods taking the original as an argument, nor for `equals` (p. 136). |

## 8. Review checklist for a proposed refactoring

- [ ] Does the diff contain **no** observable behavior change?
- [ ] Is the refactoring **named** (in the commit, PR, or comment)?
- [ ] Did the tests cover the area **before** the first change?
- [ ] Are the steps small, compiled, and tested?
- [ ] Have temporary delegations and dummy parameters been removed?
- [ ] Has no `deprecated` method been added without a published-interface reason?
- [ ] Was no test weakened, commented out, or deleted?
- [ ] Did no feature or bug fix slip into the diff?
- [ ] Is the split reversible (one refactoring per commit)?
- [ ] Are the limits above respected (concurrency, published API, reflection, database)?
- [ ] Does the refactoring stop at the right place, or continue "while we're at it"?

## 9. What the agent must refuse

- **"I'll refactor first, I'll write the tests afterwards."** — No: tests are the precondition (p. 73).
- **"Behavior changes a little, but it's better."** — Then it is not a refactoring: it is a feature change, to be announced and tested as such.
- **"I renamed, moved, and added an option in the same commit."** — Two hats: split it.
- **"I adapted the test so that it passes."** — Forbidden. A test changes only if the interface legitimately changes, and that must be justified.
- **"The code is bad, I'm rewriting everything."** — "I admit that I don't really have good guidelines for it" (p. 56). Refactoring is the default compromise; a rewrite is justified, it is not decreed.
- **"I'm cleaning up the whole module while I'm at it."** — "Don't. [...] A big refactoring is a recipe for disaster" (p. 335).
- **"The tool guarantees behavior is preserved."** — No: "reasonably accurate", not proven (p. 331).
- **"This refactoring is safe, I don't need to rerun the tests."** — False, except for an automated tool on a refactoring it knows how to do (p. 328). An agent is not that tool.

## 10. Expected response format

When you apply this skill, show:

1. **The smell observed** and the concrete symptom (file, lines, what blocks the change).
2. **The refactoring chosen**, named, with its reference entry and why it rather than another.
3. **The test status** before starting: which cover the area, which are missing.
4. **The steps** applied, each small, with the compile and test result.
5. **The final diff**: what was moved, renamed, deleted, and the proof that no behavior changed.
6. **What was not done**: refactorings identified but out of scope, bugs discovered and noted, limits encountered.

If a step cannot be taken — no test, unobservable behavior, polymorphism not expressible, dependency on a published API —, write it explicitly rather than skipping it.
