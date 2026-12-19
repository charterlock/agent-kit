# Legacy Code — quick reference

Synthesis written by the kit from Feathers's book. **This is not a chapter of the book**: the pages cited (`p. 59`) follow the pagination of the other files in this folder (see `00-index.md`).

The `legacy-code` skill loads this file on demand: it carries the detail (four questions before touching, Sprout/Wrap choice, editing without a net, catalog of the 24 techniques, full refusals, checklist, limits). The section numbering is that of the old `SKILL.md` (the current skill is renumbered); the hard rules, the algorithm, the decision tree, characterization and the response format remain in the skill in condensed form.

## 2. Before touching: four questions

| Question | If the answer is no |
|---|---|
| Can I name what is **preserved** by my change? | Read `01-changing-software.md` § 2; without that, the risk is maximal. |
| Do I have an **interception point** where the effect is detectable? | Make an effect sketch (`05` § 1) or look for a pinch point (`05` § 5). |
| Can I **instantiate** the class and **execute** the method in a harness? | Go through `04` (cases) then `06` (technique). |
| Am I **adding** behavior or **changing** it? | If both: separate them. An addition is done as tested new code (`03`). |

**When not to touch**: when you cannot name the effect, when no test can be written in the available time, and no technique from the catalog applies without risk. In that case, the deliverable is a **blocking report**, not a silent bet.

## 5. Choosing between Sprout, Wrap and dependency breaking

| Situation | Technique | Page |
|---|---|---|
| The change fits in a **new sequence**, called from the existing method | **`Sprout Method`** | 59 |
| The responsibility is **new**, or the source class is impossible to instantiate | **`Sprout Class`** | 63 |
| The new behavior is **just as important** as the old one, and must go before/after | **`Wrap Method`** | 67 |
| The added behavior is **independent** and you do not want to pollute the class | **`Wrap Class`** | 71 |
| The class has become **too big**: you want to plant a stake | **`Wrap Class`** (case 2) | 75 |
| You must **instantiate** or **execute** the code in a test | catalog `06` | 325-414 |

**Sprout/Wrap choice rule**: if the existing method **communicates a clear algorithm**, Sprout; if the new feature is **just as important** as the old one, Wrap (p. 75).

**Constant warning**: these techniques add **tested** code, but not **its use**. "Unless you cover the code that calls it, you aren't testing its use" (p. 59).

## 7. Adding tested code when you do not have time

The honest calculation (p. 57-58): time spent testing pays for itself through avoided debugging, re-reading and the **clustering of changes** — "changes cluster in systems".

| Technique | Mechanics | When |
|---|---|---|
| **`Sprout Method`** | new method developed in TDD, called from the old one | the change is a new sequence (p. 59) |
| **`Sprout Class`** | new class developed in TDD, instantiated from the old one | new responsibility or non-instantiable class (p. 63) |
| **`Wrap Method`** | rename the old one, create a new one that does the new work then calls the old one | the new work is just as important as the old one (p. 67) |
| **`Wrap Class`** | decorator or wrapper that wraps the instance | independent behavior, or class too big (p. 71) |

**Static as a staging area**: when the class is not instantiable, a sprouted method can be `public static` (p. 62). It is ugly and temporary; you put it back as an instance method when the class is under test.

## 8. Editing without a net

Four disciplines (ch. 23), to apply **before** any technique from the catalog.

| Discipline | Rule | Page |
|---|---|---|
| **Hyperaware editing** | know what each keystroke changes; aim for flow, not exhaustion | 310 |
| **Single-goal editing** | one thing at a time; note the others on a sheet | 311-312 |
| **Preserve Signatures** | copy-paste the argument list; do not change signatures during a dependency break | 312-314 |
| **Lean on the Compiler** | provoke compilation errors to find uses — **except** if inheritance masks the omission | 315-316 |

> "Lean on the Compiler is a powerful technique, but you have to know what its limits are; if you don't, you can end up making some serious mistakes." (p. 316)

And a requirement that is not a preference: "I insist that you pair when you use the dependency-breaking techniques I've described in this book" (p. 317). If pairing is not available, the agent must **flag it** and reduce the step.

## 9. The catalog at a glance

24 techniques, grouped by problem. The detail (mechanics, enabling point, risk) is in `06`.

| Problem | Techniques |
|---|---|
| **Parameters** | `Adapt Parameter` (326), `Primitivize Parameter` (385) |
| **Object creation** | `Parameterize Constructor` (379), `Parameterize Method` (383), `Extract and Override Factory Method` (350), `Extract and Override Getter` (352), `Supersede Instance Variable` (404) |
| **Methods and classes** | `Extract Interface` (362), `Extract Implementer` (356), `Subclass and Override Method` (401), `Extract and Override Call` (348), `Expose Static Method` (345), `Break Out Method Object` (330), `Pull Up Feature` (388), `Push Down Dependency` (392) |
| **Statics, globals, singletons** | `Encapsulate Global References` (339), `Replace Global Reference with Getter` (399), `Introduce Static Setter` (372), `Introduce Instance Delegator` (369) |
| **Languages and build** | `Definition Completion` (337), `Link Substitution` (377), `Replace Function with Function Pointer` (396), `Template Redefinition` (408), `Text Redefinition` (412) |

**Seam preference order** (p. 44): object seam first, then link, then preprocessing. "Object seams are pretty much the most useful seams available in object-oriented programming languages" (p. 40).

## 10. What the skill refuses

- **"I refactor first, I'll write the tests afterward."** — In legacy, that is the dilemma, not a solution. If you cannot test, use a conservative technique from the catalog, not free refactoring.
- **"I added the tested method, so the feature is tested."** — The call is not covered (p. 59).
- **"I delete the line to test, I put it back afterward."** — Test code and delivered code must be identical (p. 31).
- **"I found the seam"** (without an enabling point) — No: the place where you choose the behavior is missing (p. 36).
- **"I pass `null` in production, it works."** — `Pass Null` is a test technique (p. 111).
- **"The compiler found all uses."** — False with inheritance (p. 316).
- **"This breaking refactoring is safe, it preserves behavior."** — It is done **without tests**: "not completely safe" (p. 325).
- **"I adapt the test so it passes."** — Forbidden; a characterization test documents, it does not adjust (p. 188).
- **"I fix all the bugs I find along the way."** — "we'll never finish" (p. 186). You note, mark, escalate.
- **"I clean up the design while breaking the dependency."** — That is the mistake told on p. 313: errors found late, without tests.
- **"The test passes, so the branch is covered."** — It may pass by another path (p. 192).

## 11. Review checklist for a legacy change

- [ ] Does the diff name **what is preserved** and **what changes**?
- [ ] Does a test fail if the supposedly preserved behavior is broken?
- [ ] Does the test exercise **the path** of the change, or could it pass another way?
- [ ] Are the tests **fast** and **local** (no database, network, disk, configuration)?
- [ ] Is the change **a single thing** (no rename + move + addition)?
- [ ] Were signatures **preserved** during the dependency break?
- [ ] Does the seam used have a named **enabling point**?
- [ ] Is the catalog technique **the smallest** one that unblocks, not the prettiest?
- [ ] Are `protected`, test setters and static methods **justified** and **to be repaid**?
- [ ] Has no test `null` leaked into production?
- [ ] Are discovered bugs **noted and escalated**, not silently fixed?
- [ ] Did the pair or second pair of eyes review the edit without a net (p. 317)?

## 13. Limits to state

| Limit | Practical consequence |
|---|---|
| **No migration strategy** | The book addresses local change, not exiting a system: nothing on the strangler pattern or feature flags. |
| **No metric** | No target coverage or threshold; Feathers reasons in minutes of feedback (p. 11-13). |
| **Dated examples** | Java, C++ and C# from 2004, vanished APIs. They illustrate reasoning, they are not copied. |
| **No answer on E2E** | System tests are left to others; the trade-off is explicit (p. 14), not resolved. |
| **No method for understanding the domain** | Understanding the code is a prerequisite (ch. 16-17), not a guided skill. |
| **No guarantee** | The catalog techniques are refactorings **done without tests** (p. 325). |
| **No mutation testing** | Coverage verification serves to find unexercised code (p. 11-13), not to measure assertion sensitivity; that is the role of `mutation-testing`. |
