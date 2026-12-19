# Limits, collisions, and what this book owns

This book fills a gap named twice in `docs/agent-kit/skills-map.md`: "slicing an oversized US" and "the PM → PO → backlog hinge". It does not fill the others, and it deliberately overlaps objects already assigned. This file sets the boundary.

## 1. What Patton owns

**One question**: this work is too big — where and how should it be sliced?

**Four moves**, all sourced:

| Move | What it produces | Page |
|---|---|---|
| Slice by outcome | a slice that reaches a named outcome | p. 27-29 |
| Slice vertically | a cupcake: a bit of each layer, evaluable | p. 134-136 |
| Slice by acceptance criterion | one story per verifiable criterion | p. 228 |
| Thin in Good-Better-Best | a deliverable "good enough" version | p. 229-232 |

And **one prohibition**: do not slice in advance everything that does not enter the cycle (p. 240).

## 2. What Patton does not own

| Question | Owner | Why not Patton |
|---|---|---|
| Is this story ready? | `user-stories` | INVEST, readiness and Cohn's smells are quality criteria; Patton does not give them |
| Should we pursue this opportunity? | `mapping-opportunities` / `prioritizing-opportunities` | Patton says "go-forward or trash" (p. 144) without a comparison method |
| Which outcome to measure, and how? | `framing-outcomes` | Patton says "use metrics" (p. 154) without naming a metric |
| Which behavior must change in which actor? | `impact-mapping` | Patton asserts that behind an outcome there is a behavior (p. 30), without an impact mapping method |
| Which complete scenario, with which branches? | `use-cases` | Patton cites the *three amigos* (p. 159); Cockburn owns the scenario and its extensions |
| Where to enter the code, and when is it done? | `outside-in-tdd` | Patton's *walking skeleton* (p. 55) is functional, not an acceptance test |
| How to write the next test? | `tdd-by-example` | No red/green cycle content |
| How to persist, model, architect? | `ddd-*`, `enterprise-persistence`, `clean-architecture` | Out of scope |

## 3. The three collisions to arbitrate

### Collision A — "slicing a story": Cohn vs. Patton

Cohn gives the principle (`slice the cake`, p. 75-76 of Cohn) and four moves: by operation, by data boundary, investigation then implementation, or no slicing (p. 24-27, 76 of Cohn). Patton gives different moves, and above all a **moment**: slicing is decided in a workshop, with the builders, on the acceptance criteria.

Arbitration: **`user-stories` judges readiness** (is a story ready?); **`story-slicing` produces the slice** (how to make it ready). A story can be poorly sliced and ready; it can be well sliced and not ready. The two verdicts are independent.

### Collision B — "opportunity": Torres vs. Patton

Patton uses "opportunity" for the idea that enters the cycle (p. 143); Torres makes it a node in a tree of needs. They are not the same objects: Patton's opportunity is a **candidate work item**, Torres's is an **unresolved need**.

Arbitration: `mapping-opportunities` owns the structure of the need space; `story-slicing` receives an already chosen opportunity and slices it. The skill must refuse to decide "which opportunity" — that is `prioritizing-opportunities`.

### Collision C — "walking skeleton": Patton vs. GOOS

Patton's *functional walking skeleton* (p. 55) crosses the feature end to end to expose **technical** risks. Freeman & Pryce's WALKING SKELETON is an acceptance test that crosses the architecture to prove the feature is wired.

Arbitration: same word, two proofs. `outside-in-tdd` owns the **tested** skeleton; `story-slicing` owns the **planned** slice. A Patton walking skeleton is not a test; it does not replace GOOS's acceptance test.

## 4. The gap Patton does not fill

**No named catalogue.** The book does not number its slicing patterns. A skill that wrote "pattern 4: split by business rule" would invent a taxonomy absent from the text. The skill must therefore present the moves **as options to choose in conversation**, with their success criterion, and refuse to present them as an exhaustive list.

**No prioritization rule between slices.** Patton slices toward an outcome; if two competing outcomes exist, the book does not say which one to take.

**No measurement method.** "Use metrics" (p. 154) is an injunction, not a technique.

## 5. Pagination differences

The local PDF is the O'Reilly 2014 edition (324 PDF pages, 278 printed pages). All citations in this folder point to the **printed page**, with `printed page = PDF page − 46`. A reader opening another edition will find the same text within a few pages, never the same pagination: citing without checking the file would produce a false reference.

## 6. What this folder does not claim to be

This folder is a **slice** (ch. 2-4, 10-12, 16-17), not a complete digest. The chapters set aside are named in `00-index.md` with their reason. A question that falls in a set-aside chapter — for example building the *backbone* (ch. 5) — has no sourced answer here, and the skill must say so rather than improvising.
