# Executable scenarios — the kit contract

A scenario is not executable because it is written in Given-When-Then (in Gherkin: `Given / When / Then`).
It is executable when a **runner** executes it and returns green output. The kit ships no
runner and imposes no framework: it defines the **link** between the US and the test, and
`/verify-us` verifies that this link exists and is green.

## 1. Two artifacts, one specification

| Artifact | Owner | Role | Location |
|---|---|---|---|
| US `docs/us/NN-<slug>.md` | PO | canonical specification: `S1…Sn`, assumptions, out of scope, readiness | `docs/us/` |
| Executable link | dev | acceptance test, or `.feature` + step definitions | project tests folder |

**The US is the only specification.** The test does not restate the scenario: it carries its
identifier and its concrete values. If the behavior changes, the US changes first; the test
follows. This is Adzic's rule — automate without changing the specification, so as not to
create a second version of the truth (p. 21, 136-160).

The `.feature`, when it exists, is a **projection** of the US, not a second spec. A
scenario added, renamed or renumbered in the `.feature` without going through the US is
drift, and `/verify-us` reports it.

## 2. Two links, one contract

### L1 — named test (default)

The acceptance test carries `S<n>` in its name. It lives in the project's tests folder,
in the language and framework the project already uses.

```python
# tests/acceptance/test_export_factures.py
def test_s1_export_nominal_1248_invoices():
    export_file = exporter(march_2026)
    assert len(export_file.lines) == 1248
    assert export_file.total == "2,341,780.00 € excl. tax"
```

The evidence is the **runner's green output**, not the presence of the file. If the runner
can filter by name (`-k S1`, `-t "S1"`, `--grep S1`), `/verify-us` reruns the filter and notes
the output.

### L2 — Gherkin (option)

The project already has a BDD runner. The `.feature` carries `@S<n>` and a step definition
links the scenario to the code.

```gherkin
# tests/features/export_factures.feature
@S1
Feature: Export invoices for a month
  Scenario: Nominal export
    Given 1,248 invoices issued in March 2026 for 2,341,780.00 € excl. tax
    When I export March 2026 as CSV
    Then the file contains 1,248 lines and the displayed total is 2,341,780.00 € excl. tax
```

```python
# tests/steps/export_steps.py
@when("I export {month} as CSV")
def export_month(context, month):
    context.export_file = exporter(month)
```

The `.feature` lives in the tests folder, **never in `docs/us/`**. `@S<n>` is the link
key; the step definition is the executable code. The evidence is the green output of the
features runner (`behave`, `cucumber`, `pytest-bdd`, `SpecFlow`…), filtered by tag
(`--tags @S1`).

**A `.feature` without a step definition or runner is not a test.** It is a specification
artifact. `/verify-us` classifies it as `spec only` and returns `UNPROVEN`.

## 3. Declaring the project convention

The `## Execution` block of `docs/us/00-index.md` tells `/verify-us` where to look. It is
written by the dev; the PO does not have to choose a framework.

| Field | Value | Example |
|---|---|---|
| Test command | the command that runs the suite | `pytest -q` |
| Tests folder | where acceptance tests live | `tests/` |
| Default link | `named-test` or `gherkin` | `named-test` |
| Features folder | only if Gherkin | `tests/features/` |
| Features runner | only if Gherkin | `behave` |
| Per-scenario filter | the filter template, if the runner has one | `-k S{n}` |

`/verify-us` reads this block. If it is missing, it detects the test command and tests
folder, then asks for what it cannot deduce. It never guesses a framework.

## 4. What `/verify-us` does with a scenario

1. Read the US and the `## Execution` block.
2. For each `S<n>`, search in this order:
   - a **named test** that carries `S<n>` in the tests folder;
   - otherwise, a **`.feature`** `@S<n>` **and** the step definition that links it;
   - an `S<n>` found only in `docs/` or in an unlinked `.feature` does not count.
3. Run the suite once, then the per-scenario filter if the runner allows it. Note
   both outputs; a missing filter is not a failure, it is a limitation.
4. Classify each scenario:

| What is found | Type | Possible verdict |
|---|---|---|
| named test + green filter | `named test` | `COMPLIANT` |
| `.feature` + step definition + green runner | `feature + step` | `COMPLIANT` |
| unit test alone | `unit (partial)` | `partial` |
| `.feature` without step definition or runner | `spec only` | `UNPROVEN` |
| `S<n>` only in `docs/` | `spec only` | `UNPROVEN` |
| no occurrence | — | `UNPROVEN` |

Two checks are added to the classification, scenario by scenario:

- **It asserts.** `/verify-us` reads the body of the test. A test that carries `S1` but
  asserts nothing, or does not assert the values of the US's `Then`, is `UNPROVEN`: it is
  green without having verified anything.
- **It was red on the base.** When the base is a commit, `/verify-us` replays the test
  alone on a throwaway tree of the base, with only the test versions from the diff. An
  assertion failure is a red (`yes`). A test that is green on the base is `no`: the behavior
  pre-existed or the test is insensitive, so `UNPROVEN`. An environment error or a
  `staged` base gives `not verified`, which does not change the verdict but is written in
  the limits.

A `.feature` that contains `@S1` is not runner output.

## 5. Drift between the US and its projection

The projection must keep the scenario's identifier and concrete values. Two cases:

- **different value or expected result** — the test does not prove the US scenario.
  `/verify-us` returns `NON-COMPLIANT` and names the divergence.
- **different wording, same behavior** — this is a signal, not a failure: the test
  remains an acceptable projection, but the US and the test have drifted superficially. Note
  it in the limits.

The kit does not compare the two texts semantically. It checks the identifier and the
values, not the intent.

## 6. What the contract does not prove

- **Semantic equivalence.** Two different sentences can describe the same
  behavior, and two identical sentences can hide different assertions.
- **Fine test sensitivity.** An assertion of the right values can still be too
  weak (a boundary, a neighboring case); that is the purpose of `mutation-testing`.
- **Work order.** Red on the base proves that the test fails without the diff, not
  that the developer wrote it before the code; that proof comes from `tdd-pair`.
- **Actual execution.** `/verify-us` reads the runner output; if the runner has not been
  run, the report must say so and return `UNPROVEN`.
- **Scenario ownership.** The contract says who validates what, not who has the final word
  on the product: the decision remains with the PO.

## 7. Link examples by ecosystem

| Ecosystem | Named test | Gherkin |
|---|---|---|
| Python / pytest | `def test_s1_export_nominal():` | `pytest-bdd`, `behave` |
| JavaScript / Vitest, Jest | `it("S1 — export nominal", …)` | `@cucumber/cucumber` |
| Java / JUnit | `@DisplayName("S1 — export nominal")` or `void s1_export_nominal()` | Cucumber-JVM |
| C# / xUnit, NUnit | `[Fact] public void S1_ExportNominal()` | SpecFlow, Reqnroll |
| Go / testing | `func TestS1ExportNominal(t *testing.T)` | godog |
| PHP / PHPUnit | `public function testS1ExportNominal()` | Behat |

The exact test name depends on the project. What does not depend on the project is that the
scenario keeps its identifier and that the evidence is runner output.

---

**Provenance**: the executable specification as test and living documentation (Adzic,
p. 20-23), refinement into concrete examples (p. 119-135), automation without changing
the specification (p. 136-160), and the acceptance test as the definition of "done" (GOOS
p. 39-41, `outside-in-tdd`). The following are **kit conventions**, with no book source: the
two links, the `## Execution` block, the `Type` column, the resolution order of
`/verify-us` and the drift rule. The kit prefers `UNPROVEN` to an invented conformity.
