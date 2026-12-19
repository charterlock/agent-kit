# DDD — reading map

Working reference for agents that model and code a business domain.

**Source**: Eric Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software*, final manuscript of April 15, 2003 (359 pages). The page numbers cited (`p. 142`) refer to **that** PDF. In the bound Addison-Wesley edition, pagination differs: rely on chapter titles, not numbers.

## What this kit contains

| File | Content | Book pages |
|---|---|---|
| `01-language-and-model.md` | Domain, model, knowledge crunching, UBIQUITOUS LANGUAGE, MODEL-DRIVEN DESIGN | 12-48 |
| `02-building-blocks.md` | Layers, associations, ENTITY, VALUE OBJECT, SERVICE, MODULES, AGGREGATE, FACTORY, REPOSITORY | 49-114 |
| `03-deep-modeling.md` | Refactoring toward insight, breakthroughs, implicit concepts, constraints, processes, SPECIFICATION | 133-169 |
| `04-supple-design.md` | Supple design, declarative design, analysis and design patterns | 170-232 |
| `05-strategic-design.md` | BOUNDED CONTEXT, CONTEXT MAP, relationships between contexts, distillation, large-scale structure | 233-348 |
| `06-glossary.md` | Dictionary of the book's terms | 353-355 |
| `07-pattern-catalog.md` | Single table of all patterns: page, question, when to use, when to refrain | — |

## The four parts of the book, and what they are for

| Part | Title | Question it answers | Pages |
|---|---|---|---|
| I | Putting the Domain Model to Work | Why the model must live in the code, and how the team talks about it | 12-48 |
| II | Building Blocks of a Model-Driven Design | How to express a model at the level of elements: objects, aggregates, life cycles | 49-114 |
| III | Refactoring Toward Deeper Insight | How to find a *better* model: implicit → explicit, supple design | 133-232 |
| IV | Strategic Design | How to partition and coordinate when one model is no longer enough | 233-348 |
| V | Conclusions | What survives a project, and what DDD does not promise | 349-359 |

## Where to look for what

| Concrete question | Chapter | File |
|---|---|---|
| "Is this concept an ENTITY or a VALUE OBJECT?" | 5 | `02-building-blocks.md` |
| "Where do I split my aggregate? Who is allowed to reference what?" | 6 | `02-building-blocks.md` |
| "Can I save this object without revalidating the total?" | 6 | `02-building-blocks.md` |
| "A business rule that fits in no object" | 9 | `03-deep-modeling.md` |
| "Should this service exist?" | 5 | `02-building-blocks.md` |
| "Does this method name say what it does?" | 10 | `04-supple-design.md` |
| "Why is this code painful to change?" | 10 | `04-supple-design.md` |
| "Do we need a second model/service for this part?" | 14 | `05-strategic-design.md` |
| "How do I integrate this legacy without letting it contaminate the model?" | 14 | `05-strategic-design.md` |
| "What is really the core of my product?" | 15 | `05-strategic-design.md` |
| "Is my overall architecture too rigid?" | 16 | `05-strategic-design.md` |
| "Where do I start?" | 17 | `05-strategic-design.md` |

## Three reading paths

**Agent writing domain code** — `01` (language and model), `02` (building blocks), `04` (supple design). The rest on demand.

**Agent designing a system split or integrating a legacy** — `01`, `05`, then `03` for implicit concepts.

**Agent reviewing code** — `07` (catalog) as an index, then the file matching the suspected pattern; `02` for aggregate invariants, `04` for design smells.

## The five ideas the book repeats

1. **The model must be in the code**, not in a document beside it (MODEL-DRIVEN DESIGN, p. 38).
2. **The team's language is the model**: a term missing from the code is an alarm signal (UBIQUITOUS LANGUAGE, p. 25; p. 145).
3. **Knowledge is crunched**: many attempts, abandoned concepts, overturned models (p. 19-23).
4. **Boundaries are a design choice**, not a given of reality: neither for the aggregate (p. 90) nor for the context (p. 238).
5. **DDD is expensive and must be earned**: overengineering, useless layers, and declarative frameworks are failures as frequent as the absence of a model (p. 170, 192).

## What the book does not provide

- **No step-by-step method.** Evans explicitly rejects the "cookbook" (p. 133): modeling is "as inherently unstructured as any exploration".
- **No exhaustive catalog of model refactorings**: he judges that a complete catalog is nowhere near existing (p. 133).
- **No guarantee of results**: breakthroughs "are not a technique; they are an event" (p. 136).
- **No tool prescription.** UML, DSLs, declarative frameworks: the book gives their uses and dangers, never a default choice.

An agent applying this book must therefore produce **argued and traceable judgments**, not procedures.
