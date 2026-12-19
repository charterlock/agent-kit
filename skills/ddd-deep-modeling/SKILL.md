---
name: ddd-deep-modeling
description: Deep modeling and supple design (Evans) — implicit concepts, explicit constraints, revealing interfaces. When the model is correct but mute or a domain word is missing in the code.
---

# DDD — deep modeling and supple design

Full reference: `docs/agent-kit/ddd/03-deep-modeling.md` and `docs/agent-kit/ddd/04-supple-design.md`.

**Scope**: this skill owns **model discovery** and **supple design**. The definition of a specific pattern (ENTITY, AGGREGATE, FACTORY…) is in `ddd-tactical`; the choice of contexts and core is in `ddd-strategic`; implementation in real code is in `ddd-implementing`. SPECIFICATION is covered here; `ddd-tactical` refers to it.

**Thesis**: a good model is not deduced from requirements. It is **discovered** through iterations, by crunching knowledge and refactoring. “Modeling is inherently as unstructured as any exploration” (p. 133-134).

## 1. Recognizing that you need to dig deeper

| Signal | What it indicates | Where to look |
|---|---|---|
| The model is correct but the expert shrugs | The model describes technique, not the domain | Language (p. 145) |
| Each new requirement complicates the design | A concept is missing, or misplaced | Awkwardness (p. 148) |
| Two experts say incompatible things | Two concepts conflated, or two contexts | Contradictions (p. 152) |
| The domain has a literature the team ignores | An existing discipline is being reinvented | Book (p. 153) |
| A part of the code is avoided by the team | An implicit concept is buried there | Awkwardness, then experiments (p. 154) |
| Diagrams are judged “too technical” | The model is not right or not well expressed | Breakthrough (p. 141) |

**Do not confuse**: a deep model is not a more abstract model. It is “a lucid expression of the domain experts' primary concerns, shedding superficial aspects” (p. 134). Signature: a simple language that experts **enjoy using**.

## 2. The four sources of implicit concepts

### Listen to the language (p. 145-148)

Signals: a term that summarizes something complicated; a diplomatic correction of your vocabulary; the puzzled look that disappears when you use a certain phrase; a term used by experts **and** developers but absent from the design.

**Trap**: “names are objects” is false. Hearing a word only gives a **lead**, to be chiseled through conversation.

**Success criterion**: “there is a change in the quality of the discussion” (p. 145).

### Scrutinize awkwardness (p. 148-152)

> “The place to dig is the most awkward part of your design.”

Complicated procedures to explain, the place where each new requirement adds complexity. The word “awkward” in the expert's mouth is the most reliable signal.

**Typical case**: `Interest Calculator` / `Fee Calculator` + two payment histories. The hard point: payments outside the schedule. The expert corrects the framing — “these are not special cases, there is a lot of flexibility” — then uses **accrual**. Result: `Asset` → `Accrual Schedule` → `Income Accrual` → `Payment`, with accrual and payment decoupled.

### Contemplate contradictions (p. 152)

Two experts, or the same one at two moments, state incompatible things. Many are only vocabulary variations; “but there is a residue where two factual statements seem to contradict each other”.

Model: the **Galileo paradox**. Holding both statements simultaneously produces the inertial frame.

**Two cautions**: “it is not practical to reconcile every contradiction, and it may not even be desirable” (several contexts can coexist); contemplation remains useful even without resolution.

### Read the book (p. 153)

The domain has a literature (accounting, insurance, logistics). Two rules: always distill with the experts **of your** problem; acknowledge what reading has not resolved.

## 3. Provoking a breakthrough — what is under control

Returns are not linear (p. 136). “It is not a technique; it is an event.” You do not provoke a breakthrough, you push the predictable levers:

1. knowledge crunching;
2. ubiquitous language;
3. explicit concepts;
4. supple design;
5. distilling the core.

“Generally a precursor to breakthroughs” (p. 143).

**After a breakthrough**: a **cascade** is common. In syndicated loans, a missing ENTITY (`Transaction`) appeared next, once the field of vision became clearer (p. 143).

**Decision to refactor a deep model** — four questions (p. 141-142):

1. How much time to recover the functionality?
2. Can it be solved without refactoring?
3. Can we move forward without it?
4. Is this the right thing to do?

Then: document the decision and its cost, not only the elegance of the new model.

## 4. Making constraints and processes explicit

**Constraints** (p. 155-156): a constraint is a category of concept. Extracting a rule into a method with a revealing name (`constrainedToCapacity(volume)`) makes it debatable and gives it room to grow.

Three signals that a method is no longer enough:

1. the evaluation requires data foreign to the object's definition;
2. related rules appear in several objects, forcing duplication or artificial inheritance;
3. the constraint is prominent in the domain but hidden in procedural code.

**Processes** (p. 157): do not make procedures a prominent aspect of the model. The criterion:

> “Is this something the domain experts talk about, or is it just a part of the computer program's mechanism?”

## 5. SPECIFICATION

> “A SPECIFICATION states a constraint on the state of **another** object, which may or may not be present.” (p. 158)

Three conceptually identical uses (p. 159): validation, selection, building on demand. Without the pattern, the same rule appears under different, even contradictory, guises.

| | Invariant | SPECIFICATION |
|---|---|---|
| Who carries it | The object itself | A separate object |
| Who enforces it | The object, on every operation | Nobody: it **observes** |
| Scope | Its own state | The state of **another** object |

**Cost**: an overly elaborate implementation “produced millions of fine-grained objects that contributed to bogging down the system” (p. 196). Implement only the operators actually needed; `and` is often enough.

## 6. Supple design — choosing the pattern by the smell

| Smell observed | Pattern | Page |
|---|---|---|
| You must read the implementation to use a class | INTENTION-REVEALING INTERFACES | 172 |
| A method computes **and** mutates state | SIDE-EFFECT-FREE FUNCTIONS | 175 |
| Impossible to anticipate the effect of a call | ASSERTIONS | 179 |
| The same rules scattered across several classes | CONCEPTUAL CONTOURS | 183 |
| A calculation class drags ten dependencies | STANDALONE CLASSES | 188 |
| The client manipulates `Iterator`, loops, accumulators | CLOSURE OF OPERATIONS | 190 |
| A validation rule duplicated in selection | SPECIFICATION | 158, 193 |
| `if` statements on a selection criterion scattered in a service | STRATEGY | 219 |
| Manual recursion to aggregate a hierarchy | COMPOSITE | 223 |
| A `Manager` class with no domain concept | SERVICE (drift) | 75 |
| A declarative framework that impoverishes the model | Declarative design — warning | 192 |

**Cross-cutting rules**:

- Names state the **effect**, never the **means**.
- A command does not return domain data; a calculation does not mutate state.
- A complex calculation lives in a VALUE OBJECT.
- A pattern is retained only if it says something about the **domain**. Otherwise, it is virtuosity.
- A value operation is **closed**: the return type is the type of its arguments.

## 7. What supple design does not justify

> “Do not overhaul the day before a release. Do not introduce ‘supple designs’ that are mere demonstrations of technical virtuosity and do not touch the domain core. Do not introduce a ‘deeper model’ that you could not convince a domain expert to use, however elegant it looks.” (p. 232)

Demanding a benefit calculation before any refactoring “makes something already difficult impossibly difficult” (p. 232). But that does not authorize refactoring without a hypothesis: you must name the scenario the new model makes possible.

## 8. Checklist

- [ ] Does every business term used by experts exist in the code or in the glossary?
- [ ] Has the most painful area been examined for a missing concept, rather than mechanically refactored?
- [ ] Are business rules named, or hidden in `if` statements and queries?
- [ ] Are prominent constraints objects, or procedural code?
- [ ] Are the modeled processes the ones experts talk about?
- [ ] Are an identical selection rule and validation rule expressed **only once**?
- [ ] Do names state the effect, never the means?
- [ ] Are commands separated from calculations?
- [ ] Is each pattern used **necessary**, or anticipatory?
- [ ] Does the model fit in one sentence the expert can repeat?

## 9. Refusals

| Request | Response |
|---|---|
| “Refactor this code to be cleaner” | For a **model** refactoring, refuse without a domain hypothesis: name the missing concept or the observed awkwardness. For a code transformation with no model change, load `refactoring`. |
| “Apply COMPOSITE / STRATEGY here” | Check the conceptual kinship; otherwise, refuse the indirection (p. 223, 229) |
| “Make a more abstract model” | A deep model is not more abstract; it is more **loaded with business meaning** |
| “Prove that this model is better” | A model cannot be proved; state the scenario it makes possible and the one it makes impossible |
| “We'll see about tests after the refactoring” | Point out that coverage is what makes model refactoring practicable (p. 141-142) |
| “Everything must be reconciled” | Some contradictions belong to different contexts; do not force them together (p. 152) |

## 10. Response format

1. **Observation** — the awkwardness, the missing word, the contradiction, with the quote or the file.
2. **Candidate concept** — named in the business language, in one sentence the expert could repeat.
3. **What it replaces** — which code, which duplication, which special case disappears.
4. **Cost** — code to move, data migration, training, regression risk.
5. **Validation scenario** — the concrete case that must become simpler, and the one that must remain possible.
6. **What remains uncertain** — the question to ask the expert, or the experiment to try.
