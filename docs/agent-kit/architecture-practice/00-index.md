# Software Architecture in Practice — designing, documenting, evaluating

**Source**: Len Bass, Paul Clements, Rick Kazman, *Software Architecture in Practice*, 4<sup>th</sup> edition, Addison-Wesley, 2021. PDF of **460 pages**; **printed page = PDF page − 19**. The cited pages are those of the printed edition.

**This digest is a slice.** It covers what is needed to produce and defend a **HLD** (high-level design):

| File | Chapters | Pages |
|---|---|---|
| `01-what-is-architecture.md` | 1 | 1-22 |
| `02-quality-attributes-and-requirements.md` | 3 and 19 | 39-50, 277-287 |
| `03-designing-and-evaluating.md` | 20 and 21 | 289-327 |
| `04-documenting.md` | 22 | 329-354 |

Chapters 4-14 (one quality attribute per chapter), 15-18 (interfaces, virtualization, cloud, mobile) and 23-25 (architecture debt, the architect's role) are outside the slice: they detail tactics per attribute or deal with organization, not with producing an architecture document.

## The thesis

> The software architecture of a system is the set of structures needed to reason about the system. These structures comprise software elements, relations among them, and properties of both. (p. 2)

Three consequences that shape everything else:

1. **An architecture is not a diagram**: it is a set of **structures**, each answering a different question (p. 2).
2. **What is architectural depends on context**: a structure is architectural if it makes it possible to reason about a property that matters to a stakeholder (p. 3).
3. **Architecture is designed, evaluated and documented**: these are three distinct activities, with named methods (ADD, ATAM, view-based documentation).

## What the book does not provide

- **No imposed notation.** UML, SysML and ADLs are presented; the choice remains with the project (p. 331-332).
- **No project management method.** The book is about architecture, not scheduling.
- **No complete catalog of styles.** Patterns are cited per attribute; the catalog of styles (layers, microservices, event-driven…) belongs to other books.
- **No code.** The examples are architectures, not implementations.

## Articulation with the existing skills

| Topic | Owner | What this slice adds |
|---|---|---|
| Dependency direction, component boundaries, Dependency Rule | `clean-architecture` | nothing: it deals with the **structure of the code**; this slice deals with **architecture structures** and their documentation |
| Domain model, contexts, aggregates | `ddd-tactical`, `ddd-strategic` | the views and quality scenarios that make these decisions debatable |
| Persistence style choice | `enterprise-persistence` | nothing |
| Behavior under failure | `resilience` | the tactic maps to a quality scenario; the mechanism remains with `resilience` |
| **Designing an architecture from requirements** | this slice | ADD, architectural drivers, utility tree |
| **Documenting a HLD** | this slice | views, beyond views, rationale |
| **Evaluating an architecture** | this slice | ATAM, lightweight evaluation, risks and trade-offs |

The corresponding operational skill is `architecture-practice`.
