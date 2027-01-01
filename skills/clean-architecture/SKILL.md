---
name: clean-architecture
description: Dependency Rule and component boundaries — dependency direction, hexagonal vocabulary, boundary evidence in a diff. When tracing a boundary or a module depends on a detail.
---

# Clean Architecture — deciding dependencies

Full reference: `docs/agent-kit/clean-architecture/` (ch. 1-34 + appendix A). **Detail on demand**: `docs/agent-kit/clean-architecture/09-quick-reference.md` (§ 3 boundary cost, § 4 components, § 5 SOLID, § 6-9 Screaming, Humble Object, details, signals, § 11 checklist, § 13 full refusals). Section numbering is preserved.

**Scope**: **boundaries between components** and **dependency direction**. Class-level SRP is in `clean-code`; business contexts in `ddd-strategic`; DDD model layers in `ddd-tactical`; persistence in `enterprise-persistence`. Do not confuse an oversized class (`clean-code`) with a missing boundary (here). This skill gives a **single criterion** — dependency direction — and the **economics** of each boundary: an architecture proposed without its cost is incomplete.

## 1. The four invariants

1. **Design and architecture are the same thing** (p. 27-28).
2. **The Dependency Rule**: “Source code dependencies must point only inward, toward higher-level policies” (p. 197). Nothing in an inner circle knows an outer circle.
3. **Architecture is passive**: it makes development, deployment, operation and maintenance possible; it leaves options open as long as possible (p. 142).
4. **Everything else is a detail**: the database (p. 255), the web (p. 261), frameworks (p. 265), and `Main` (p. 219).

**Immediate prohibition**: a framework `import` in an entity, an ORM annotation on a business rule, an `HttpRequest` in a use case, a database type crossing a boundary. A DDD model that imports infrastructure is badly implemented. `outside-in-tdd` obtains the “ports and adapters” (GOOS, p. 48); this skill judges whether they are in the right place and what they cost.

## 2. Decision tree — should a boundary be drawn?

```
1. Which change must remain possible? Name the change, not the technology.
2. Is it probable AND costly? (p. 161-164)
   ├─ no → do not draw it: the boundary costs more than it protects.
   └─ yes → continue.
3. The dependency points TOWARD the side that keeps the option (p. 180-184).
4. Which anatomy is enough? Start with the cheapest: source < component <
   thread < process < service (p. 174-179, ref. § 3). Never a boundary more
   expensive than the option it protects.
5. Who owns the interface? The stable side, never the implementation (p. 99-104).
6. Does the code compile if the external implementation is removed? If not, the
   boundary is crossed backwards.
```

A boundary without a named axis of change is accidental complexity. A partial boundary (interface without a separate implementation, facade) is an **explicit bet** (p. 206-209).

## 10. Hexagonal vocabulary and boundary evidence

**Three layers, one direction.** The **domain** (entities, VALUE OBJECTS, invariants, domain ports) and the **application** (use cases, output ports) form the **inside**; the **adapters** (HTTP, CLI, UI, database, messaging, third-party API) form the **outside**. A **port** is owned by the inside; an **adapter** implements it. A **primary** (*driving*) adapter calls the application; a **secondary** (*driven*) adapter is called by it. The **composition root** (`main`, `bootstrap`) is the only place that knows both sides.

**In a review**: an adapter `import` in the domain is a reversed Dependency Rule, even if the test passes. A port declared in the adapter has the wrong owner (p. 99-104). A domain that does not compile without the infrastructure has no boundary: it has a folder.

**Four observable pieces of evidence in a diff** — full contract: `docs/agent-kit/boundaries.md`:

| Evidence | Command | Observable failure |
|---|---|---|
| Import direction | project `<boundary-command>` (`lint-imports`, `depcruise`, ArchUnit, `deptrac`, `go-arch-lint`…) | edge inside → outside, `file:line` |
| Port provenance | “port owner” rule of the same tool, or path + import | port in the adapter, or adapter imported by the domain |
| Core without infrastructure | `<core-test-command>` with adapters absent or not started | import error, or red test on a domain that reaches the infra |
| Diff scope | `git diff --name-only --diff-filter=ACM` + declared denylist | a modified internal file contains an infra symbol |

**A gate, not an opinion.** The `design-gate` node runs between `tdd-pair` and `code-reviewer`; it compares the diff to the **baseline** captured before the first red. A new violation goes back to the cycle, not to review. The gate does not prove that the boundary is well chosen: that is this skill's decision (axis of change and cost).

## 12. Expected response format

1. **The dependency at issue** — the line or component arrow, with the file.
2. **The axis of change** — what we want to be able to change, and its probability.
3. **The proposed boundary** — its form and who owns the interface.
4. **The cost** — indirections, wiring, tests, build or deployment.
5. **What remains a detail** — what we refuse to let in.
6. **The evidence** — the `<boundary-command>` that fails on a reversed edge, the test that runs without the infrastructure, the delta against the baseline.

## Refusals

- “The test passes, so the boundary is respected”: a green test does not prove import direction; run `design-gate` on the diff.
- “Put the ORM annotations on the entities”: a detail inside the policy (p. 255-260).
- “Start with microservices”: a service is not an architecture; the cheapest boundary first (p. 174-179, 224-232).

Full list: `09-quick-reference.md` § 13.

## 13. Team convention — use case classes and mirrored tests (01/01/2027)

- An **application use case** is a **class** named after the use case with a **single public
  `execute(input)`** method, ports injected through the constructor
  (`src/<module>/application/usecases/<usecase>.(ts|py)`). It orchestrates domain + ports,
  holds no policy of its own and imports neither adapters nor bootstrap.
- **One mirror test file per use case**: `tests/usecases/<usecase>.test.ts` (JS/TS) or
  `tests/usecases/<usecase>_test.py` (Python), with several tests (one behaviour per test,
  Given-When-Then <= 40 lines, in-memory fakes). The ticket's SBE scenarios are `it("S<n> —
  ...")` entries **inside** that mirror file, never one file per scenario (`_s1`).
- The architecture guard of every repository enforces it (class + `execute` + mirror test,
  faulty and healthy fixtures). Reference: `agent-kit-startup/63-convention-usecase-execute-tests-miroirs.md`.

