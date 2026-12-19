# Writing Effective Use Cases — Alistair Cockburn

**Source**: pre-publication manuscript ("weuc-draft1.PDF", 1999), 204 pages, being prepared for Addison-Wesley (published 2000). The pagination cited is that of the file: "Page N of 204" appears at the foot of each page. The bound edition differs.

## What the book provides

A complete method for writing a readable use case: which goal level to sit at, which actors and interests to represent, how to write a main success scenario, how to list and write extensions, and how to judge the quality of a use case.

The book was born from an observation: "the problem is that writing use cases is fundamentally an exercise in writing natural language essays" (p. 115). It therefore gives no notation, but writing rules and passing tests.

## What the book does not provide

- **No story-slicing method.** Slicing belongs to Cohn (`user-stories`).
- **No useful graphical notation.** The author defends text against ellipses: the UML use case diagram is "not a notation for capturing use cases" (p. 71).
- **No agile project management.** The chapters on estimation and tracking (p. 110 and following) are outside the operational scope of this kit.
- **No testing rule.** The link to test cases is covered in a few pages (p. 103); the subject belongs to `outside-in-tdd` and `tdd-by-example`.
- **No answer on file format.** The book was written before modern tools; tool questions (p. 141) are dated.

## File map

| File | Pages | Content |
|---|---|---|
| `01-what-is-a-use-case.md` | 13-27 | definition, types of use case, system-in-use story, place in the requirements document, precision and tolerance |
| `02-actors-goals-scope.md` | 28-53 | actors, stakeholders, design scope, goal levels, actor-goal list |
| `03-scenario-anatomy.md` | 54-71 | precondition, success end condition, failure protection, main success scenario, writing style, templates |
| `04-extensions-and-failures.md` | 72-82 | extension conditions, repairing and propagating failures, technology variations, extension use cases |
| `05-use-case-set-and-requirements.md` | 83-99 | the set of use cases, business processes, white box, missing requirements, data descriptions, UML relationships |
| `06-writing-reminders-and-quality.md` | 115-142 | twelve-step recipe, quality tests, two outputs, pre/postconditions, essential values, planning |
| `07-mistakes-and-samples.md` | 143-184 | four corrected mistakes, writing samples, CRUD and framework use cases |
| `08-process-and-standards.md` | 185-196 | pair work, lessons learned, five project standards |

Pages 100-114 (mapping to UI, design and tests, CRUD, forces, tools, scale, estimation, metamodel), 197-199 (other voices, discussions) and 200-203 (glossary, question index) are not digested here: they add no writing rule, or are dated.

## How to read

1. **Before writing**: `02-actors-goals-scope.md` to choose the goal level and scope.
2. **While writing**: `03-scenario-anatomy.md` for the main success scenario, `04-extensions-and-failures.md` for branches.
3. **Before delivering**: `06-writing-reminders-and-quality.md`, section "Passing tests".
4. **To fix an unreadable use case**: `07-mistakes-and-samples.md`.

## Vocabulary kept in English

The book's terms are kept in their original form, because they carry the method: *use case*, *scenario*, *main success scenario*, *extension*, *actor*, *stakeholder*, *design scope*, *goal level*, *user-goal / blue / sea level*, *strategic / white*, *subfunction / indigo*, *fully dressed*, *casual*.

## Relationship with the rest of the kit

| Question | Skill |
|---|---|
| Slice a story, judge its readiness | `user-stories` |
| Write the use case and its scenarios | this book |
| Decide what proves the feature is done | `outside-in-tdd` |
| Code the behavior, test by test | `tdd-by-example` |

Cockburn and Cohn do not contradict each other: Cohn slices and prioritizes, Cockburn provides the tooling for writing the scenario. The word "scenario" keeps two meanings in the kit; the arbitration is in `docs/agent-kit/skills-map.md`.
