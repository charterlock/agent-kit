# Code boundaries — the kit contract

A boundary is not proven by a layer diagram or by a folder name. It is
proven when the core **compiles and tests without the infrastructure**, and when a tool rejects a
dependency that goes from the inside to the outside. The kit ships no language analyzer: it
defines the **declaration** that the project writes, the **proofs** that count, and the
**gate** that runs them before code review.

This contract applies the Dependency Rule of `clean-architecture` to the hexagonal vocabulary. It
adds no second rule: it makes the rule observable in a diff.

## 1. Three layers, one vocabulary

| Term | What it designates | Where it lives |
|---|---|---|
| **Domain** (inside) | entities, VALUE OBJECTS, invariants, domain services; owns the domain ports | at the center |
| **Application** (inside) | use cases, orchestration, transaction boundary; owns the outbound ports (repository, gateway) | at the center |
| **Adapter** (outside) | translation between the model and a technology: HTTP, CLI, UI, database, messaging, third-party API | at the periphery |
| **Port** | interface **owned by the inside**, expressed in the language of the domain or application | in the layer that uses it |
| **Primary adapter** (*driving*) | calls the application: HTTP controller, CLI, acceptance test | at the periphery |
| **Secondary adapter** (*driven*) | is called by the application: repository, gateway, publisher | at the periphery |
| **Composition root** | the only place that knows both sides and wires adapters to ports | `main`, `bootstrap`, `container` |

**The rule, stated once**: the outside depends on the inside, never the reverse. An
adapter imports the port; the port never imports the adapter. The domain knows neither
the framework, nor the ORM, nor `HttpRequest`, nor the vendor client.

**Vocabulary, not a new pattern.** "Hexagonal", "ports and adapters", "inside/outside"
and "clean architecture" name the same separation. The kit keeps the terms in this
table so that three people talk about the same thing; the decision whether to draw a
boundary remains that of `clean-architecture` — name the axis of change and its cost.

## 2. What the project declares

The project writes its declaration in `docs/architecture/boundaries.md` (or in the ADR that
carries the decision). Without this declaration, the gate cannot run: it returns
`UNPROVEN`, never `COMPLIANT`.

```text
## Layers

| Layer | Paths | Owns | Cannot import |
|---|---|---|---|
| domain | src/domain/ | entities, invariants, domain ports | src/application/, src/adapters/, framework, ORM |
| application | src/application/ | use cases, outbound ports | src/adapters/, framework, ORM |
| adapters | src/adapters/ | port implementations | — (the outside may import anything from the inside) |

## Ports

| Port | Owner | Adapters | Evidence |
|---|---|---|---|
| InvoiceExporter | domain | CsvInvoiceExporter | the port is in src/domain/, the adapter imports it |
| InvoiceRepository | application | SqlInvoiceRepository | same |

## Commands

| Field | Value |
|---|---|
| Boundary command | `lint-imports` |
| Core command | `pytest -q tests/unit` |
| Baseline | 2026-11-07, 0 violation, no debt |
```

The layer names are the project's own. What does not depend on the project is that each
layer declares **its paths**, **what it owns** and **what it cannot import**.

If the baseline is red, the gate's "boundary command" is a **delta**: the tool's native
mode if it exists, otherwise a project script that compares the current output to the
baseline. The raw command is used only to capture the baseline; using it as a gate would
fail on already recorded debt.

## 3. Four proofs, four observable failures

| Proof | What it observes in the diff | Command | Observable failure | What it does not prove |
|---|---|---|---|---|
| **P1 — import direction** | an inside → outside edge added or modified | the project's `<boundary-command>`: `lint-imports`, `depcruise --validate`, ArchUnit, `deptrac analyse`, `go-arch-lint`, `NetArchTest`… | non-zero output, edge named `file:line` | the direction of runtime calls (reflection, dependency injection container, dynamic import) |
| **P2 — port provenance** | the port is declared in the inner layer, the adapter imports it | port path + `grep -rn "import .*<port>" <adapter-path>` (the adapter imports the port) | interface in the adapter, or adapter imported by the domain | that the port is the right port, or that it is at the right level |
| **P3 — core without infrastructure** | the core compiles and tests without the adapters | `<core-test-command>` with adapters absent or not started | import error, or red test on a domain that reaches into infra | that all calls are pure: a test may not go through the faulty path |
| **P4 — diff scope** | which internal files the diff touches, and what they import | `git diff --name-only --diff-filter=ACM` + denylist declared by the project | a modified internal file contains an infra symbol | completeness: a denylist is a smoke test, not an analysis |

**P1 is the authoritative proof.** P2 verifies interface ownership, P3 the
testability of the core, P4 quickly catches what a misconfigured tool would let
through. None of the four replaces the boundary decision: they prove that an **existing**
boundary is not crossed backwards, not that it is well placed.

### Command examples by ecosystem

| Ecosystem | Boundary command | Core command |
|---|---|---|
| Python | `lint-imports` (import-linter) | `pytest -q tests/unit` |
| JavaScript / TypeScript | `depcruise --validate .dependency-cruiser.js src` | `vitest run tests/unit` |
| Java / Kotlin | `./gradlew test` with an ArchUnit rule | `./gradlew test --tests '*UnitTest'` |
| C# | `dotnet test` with NetArchTest | `dotnet test --filter Category=Unit` |
| PHP | `deptrac analyse` | `phpunit --testsuite unit` |
| Go | `go-arch-lint check` | `go test ./internal/...` |

These commands illustrate; they do not come from the kit. The project declares its own,
and the gate runs exactly those from the declaration.

## 4. Baseline and delta — existing debt does not block the first step

The gate compares the diff to a **baseline** captured before the first red, never to an
ideal. A legacy project has the right to have a boundary already crossed; it has no right
to add one more crossing without saying so.

1. **Capture**: run `<boundary-command>` and `<core-test-command>` on the code from before,
   note the exit code and the list of violations (`file:line`, sorted).
2. **Record**: if the baseline is red, write the debt in the declaration — file,
   line, owner, date, reason. Debt without an owner is not debt, it is
   an omission.
3. **Compare**: the gate fails on a violation **absent from the baseline**. If the tool has
   a delta mode, use it; otherwise compare the sorted before/after lists.
4. **Never whitewash**: a red baseline does not become green because the gate passes.
   The verdict is "no new crossing", not "clean boundary".

A new project has no debt: its baseline must be green. A legacy project that wants to
clean up the boundary does so through a named workstream, not by widening the baseline as
diffs come along.

## 5. The gate

The gate is the `design-gate` node of the `feature-to-docs` graph, between `tdd-pair` and
`code-reviewer`. It has two moments, a single contract:

| Moment | Who | What is written | What is executed |
|---|---|---|---|
| **Entry** | `tdd-pair`, step 0 | the three design intent lines, the layers and ports touched, the declaration | the baseline: `<boundary-command>` and `<core-test-command>` on the code from before |
| **Exit** | `design-gate` | the list of new violations, or "none" | `<boundary-command>` and `<core-test-command>` on the diff; P4 on modified internal files |

**Observable failure**: a command returns a non-zero code, or a new violation
appears. A missing command, a wrong path or a misconfigured tool is a failure —
`UNPROVEN` —, never a green by absence of output. The gate then sends back to `tdd-pair` —
we fix in the cycle, not in the review.
After two failures, it suspends on `boundary-decision`: the question is no longer "how do
we get the gate to pass" but "is the boundary in the right place, or must we accept
debt". The owner is the dev or the architect, not the model.

**Why after the cycle and not before.** Before the first test, there is no diff: one
can declare an intention, not prove a boundary. The design emerges from the test
(`outside-in-tdd`); the gate checks what the test and the code actually did. Placing
it between `refine-us` and `tdd-pair` would make it an opinion, and would mix the PO's readiness
with a technical decision.

**Why a graph node and not just an agent step.** An agent step is not
inspectable: nothing proves that it was executed. The node carries a backticked
command, a `max` bound and a failure edge; `graph_check.py` rejects a loop without an
executable gate.

## 6. What the contract does not prove

- **That the boundary is well chosen.** That is the decision of `clean-architecture`:
  name the axis of change, its probability, its cost. A green gate on a useless boundary
  remains a useless boundary.
- **That the denylist is exhaustive.** P4 is a smoke test; it catches the named leaks,
  not the invented ones.
- **The direction of runtime calls.** Reflection, dependency injection container, dynamic import,
  callback: static analysis may not see them. An integration test of the core can
  help; it does not prove the absence of coupling.
- **Leaks through data.** A DTO that carries a framework type, an entity
  serialized with an ORM annotation: if the tool does not see the type, the gate does not see
  it either.
- **The honesty of the baseline.** Debt recorded as "accepted" can hide a
  real crossing. The gate says what we declared, not what we really accepted.
- **Review quality.** The gate avoids reviewing an already crossed boundary; it does not
  replace `code-reviewer` or `clean-architecture`.

## 7. Example

[The gate example](examples/06-boundary-gate.md) shows a domain that imports the ORM, the
declaration, the gate output and the return to the cycle.

---

**Provenance**: the ports and adapters vocabulary, interface ownership and mockable
adapters come from GOOS (p. 47-50); the Dependency Rule, inside/outside, interface
ownership by the stable side (DIP) and interface adapters come from
*Clean Architecture* (p. 99-104, 195, 279-280); the separation between model, application
services and output adapters comes from IDDD (p. 131). The following are **kit conventions**, with no
book source: the four-table declaration, the four proofs, the baseline/delta rule, the placement of `design-gate` and its
observable failure. The kit prefers `UNPROVEN` to a boundary declared clean.
