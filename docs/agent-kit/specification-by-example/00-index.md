# Specification by Example — reading map

Working reference for agents that **specify expected behavior with executable examples, collaboratively**: deriving scope from goals, three amigos, Given-When-Then, executable specification, living documentation.

**Source**: Gojko Adzic, *Specification by Example: How Successful Teams Deliver the Right Software*, Manning, 2011 (ISBN 978-1-617-29008-4). PDF of **295 pages**: **printed page = PDF page − 23** (p. 1 = PDF 24); front matter uses Roman numerals (Roman = PDF + 1).

**Scope covered**: chapters **1 to 11** — the core process (benefits, the seven patterns, living documentation, starting the change, then the seven patterns one by one). The **case studies** (ch. 12-17) and the *concluding thoughts* (ch. 18) are excluded: they are testimonials, not rules. The excluded chapters are listed below.

## File map

| File | Content | Printed pages |
|---|---|---|
| `01-getting-started.md` | Benefits, overview of the seven patterns, living documentation, starting the change | 3-62 |
| `02-deriving-scope.md` | Deriving scope from goals: why/who, value, expected outputs, challenging the request | 65-76 |
| `03-specifying-collaboratively.md` | Specifying collaboratively: workshops, three amigos, models, preparation | 77-94 |
| `04-illustrating-examples.md` | Illustrating with examples: precise, complete, realistic, easy to understand | 95-113 |
| `05-refining-automating.md` | Refining the specification (Given-When-Then, business language) and automating without changing the spec | 114-161 |
| `06-validating-evolving.md` | Validating frequently and evolving living documentation | 162-197 |

## What the book provides

- The foundational distinction: **"building the product right" ≠ "building the right product"** (p. 3). Specification by Example fills the second gap, complementing the technical practices (TDD, CI) that ensure the first.
- The **seven patterns** of the process: derive scope from goals, specify collaboratively, illustrate with examples, refine, automate without changing the specification, validate frequently, evolve documentation (p. 19-24).
- The identity **"tests = specifications; specifications = tests"** (p. 23): a specification written as concrete examples becomes an executable acceptance test, and vice versa.
- **Living documentation** as a first-class artifact, as vital as code (p. 30-35) — the answer to "system archeology" (reverse-engineering functionality from the code, p. 30).
- The **taxonomy of specification experiences** and of "whens": large workshops, three amigos, pair-writing, precise/complete/realistic examples, Given-When-Then, automation "under the skin", evolving language.

## What the book does not provide

- **No fixed tooling.** Concordion, FitNesse and Cucumber are cited as examples (p. 21-22); the book refers to `specificationbyexample.com` and to the appendix for tools. An agent that automates must name the tool for its language (Cucumber, SpecFlow, behave, Gherkin…).
- **No formalized pattern catalogue**: the author acknowledges not documenting "forces and changes" in Alexander's sense, and refers future work to the Agile Alliance group (p. 17).
- **Emerging scope-derivation techniques** — feature injection, effect mapping, user story mapping — are only mentioned as leads (p. 76), not described.
- **Case studies are not rules**: they show that real teams benefit from it, without a reproducible mechanism.

## What the book contradicts or nuances

- **"The customer is always right"**: false. Business users present **solutions**, not problems; accepting their scope as is amounts to asking them to be software architects (p. 19, 66).
- **Documentation has not disappeared in agile**: it has changed in nature. It is not "no documentation", it is "documentation tied to the real, executable code" (Brissette, p. 33).
- **Regression testing is not the main benefit**: the defect-detection effectiveness of regression testing is only 23% (Capers Jones, cited p. 29); the lasting benefit is documentation.

## Chapters excluded from this scope

| Chapter | Why excluded |
|---|---|
| 12-17 | Case studies (uSwitch, RainStor, Iowa Student Loan, Sabre, ePlan, Songkick): testimonials, no reproducible rules. |
| 18 | *Concluding thoughts*: recap of lessons, already covered by chapters 1-11. |
