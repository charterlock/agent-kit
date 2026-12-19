---
description: Prepares a project for tdd-pair — detects the test command, the tests folder and the layers, writes the ## Execution block of docs/us/00-index.md and a candidate boundary declaration. Detects, invents nothing, runs nothing.
---

Scope: $ARGUMENTS

The scope is the root of the code to prepare (the repository, or one package in a monorepo). If it is empty, take the project root; if it contains several test suites without an obvious connection, ask **one** question to choose the package, then stop.

You do one thing only: make sure `tdd-pair`, `design-gate` and `/verify-us` find what they are looking for, instead of asking for it at the first step. You **detect**, you do not **choose**: no framework, no boundary tool, no layer. You run neither the tests nor the system, and you install nothing.

Load `clean-architecture` only for the boundary declaration. The templates come from `docs/agent-kit/scenarios-executables.md` (§3, `## Execution` block) and `docs/agent-kit/boundaries.md` (§2, declaration): you fill them in, you add no rule to them.

## Steps

1. **Read what exists.** `docs/us/00-index.md` and `docs/architecture/boundaries.md`, if they exist. A field already filled is never rewritten; an existing file is never overwritten: you only complete empty or placeholder fields, and you say so.
2. **Detect the execution convention.** Project manifests and configuration (`package.json`, `pyproject.toml`, `pytest.ini`, `tox.ini`, `Makefile`, `go.mod`, `pom.xml`, `build.gradle`, `Cargo.toml`, `composer.json`, `*.csproj`…): test command, tests folder, presence of a features runner (`behave`, `cucumber`, `pytest-bdd`, `SpecFlow`). Each value found carries its source `file:line`. Nothing found: `to be provided`.
3. **Detect boundary candidates.** Code folders whose name evokes a layer (`domain`, `application`, `ports`, `adapters`, `infrastructure`…), a boundary tool already configured (`.importlinter`, `.dependency-cruiser.js`, `deptrac.yaml`, `.go-arch-lint.yml`, ArchUnit rules, NetArchTest), a tests folder for the core distinct from the others. A folder name is an **assumption**, not proof of a layer.
4. **Ask the blocking questions in a single call** to the `question` tool, only for what is missing and prevents writing: the suite to retain if there are several, the test command if none was found. Never a question whose answer is in a file.
5. **Write** the two files (templates below), under the rules of step 1.
6. **Produce the report.**

## Template — execution block

In `docs/us/00-index.md`. If the index does not exist, create it with a `# US Index` title, a line saying that `/backlog` will add the US table around this block, then the block. If the index exists without the block, add it at the end.

```text
## Execution

| Field | Value |
|---|---|
| Test command | `<command>` or `to be provided` |
| Tests folder | `<path>` or `to be provided` |
| Default link | `named-test` |
| Features folder | `<path>` (only if a features runner is already configured) |
| Features runner | `<command>` (same) |
| Per-scenario filter | `<template>` if the runner is identified and its filter appears in `scenarios-executables.md`, otherwise `to be provided` |
```

`named-test` is the kit's default link; `gherkin` is written only if a features runner is already configured, with the source quoted.

**Cells contain the raw value only** (the command or the path, nothing else): `/verify-us` reads them as is. Sources go in a `**Sources**:` list placed under the table, one line per field: `- Test command: pyproject.toml:6`.

## Template — boundary declaration

In `docs/architecture/boundaries.md`. **Write it only if at least one candidate layer or boundary tool was detected.** Otherwise, create no file: an empty skeleton gives the illusion of a declaration.

```text
# Boundaries — declaration

**Status**: candidate — detected by /setup on <date>, to be validated by the dev or architect.

## Layers

| Layer | Paths | Owns | Cannot import |
|---|---|---|---|

## Ports

| Port | Owner | Adapters | Evidence |
|---|---|---|---|

## Commands

| Field | Value |
|---|---|
| Boundary command | `<command>` or `to be provided` |
| Core command | `<command>` or `to be provided` |
| Baseline | to be captured by `tdd-pair` (step 0) |
```

Same rule as for the index: the cells of "Commands" stay raw, and a `**Sources**:` list under the tables carries the `file:line` references (layers, ports, commands). In "Owns" and "Evidence", a `file:line` is allowed: those are cells for humans.

- **Layers**: one line per candidate folder, its paths, what it seems to own. "Cannot import" applies the Dependency Rule of `clean-architecture` to these layers only: the inside does not import the outside. The names of the project's framework and ORM remain `to be provided` if they are not legible in a manifest.
- **Ports**: only those that the code declares as interfaces in an inner layer; otherwise a line `no port detected`.
- **Boundary command**: that of the detected tool, otherwise `to be provided`. Without a command, the `design-gate` gate returns `UNPROVEN`, never `COMPLIANT`.
- **Baseline**: never captured here. It requires running the commands; it belongs to `tdd-pair`, before the first red.

## Response format

Return exactly this:

### Files

| File | Action | Why |
|---|---|---|

`Action` is `created`, `completed`, `unchanged` or `not written`.

### Detected

| Field | Value | Source (file:line) |
|---|---|---|

### To be provided

One field per line, with the reason. `None` if everything is filled.

### Next step

- Fields `to be provided` → the dev fills them in, then rerun `/setup`.
- Boundary declaration `candidate` → the dev or architect reviews it and settles the layers before `tdd-pair` crosses a boundary; if in doubt about a layer, `domain-modeler`.
- No layer or tool detected → nothing is written; if the code structure is in question, `/survey`.
- Project ready → `/backlog <feature>`, `/refine-us <US>` if the US exists, or `tdd-pair` for a bug (path 4).

End with the counters: detected fields, fields to be provided, files written.

## Rules

- **Detect, do not choose.** Never a framework, boundary tool or layer that is not legible in the project.
- **One source per value.** A value without a `file:line` is written `to be provided`. The source is quoted in the `**Sources**:` list and in the report, never in a cell read by another command.
- **Overwrite nothing, rewrite nothing.** A filled field, even by mistake, stays intact: flag it in the report.
- **A folder name is not a layer.** The detected layers are assumptions, marked `candidate`; their validation belongs to the dev or architect, never to this command.
- **Run neither the tests nor the boundary command** and install no tool. The baseline is not written here.
- **Touch neither the US, nor the code, nor the tests.** Write only in `docs/us/00-index.md` and `docs/architecture/boundaries.md`.
- **Rerunning changes nothing** if all fields are already filled: say so (`unchanged`) rather than rewriting.
- One single grouped question, never one per field.

---

**Provenance**: the command adds no rule. The `## Execution` block comes from `docs/agent-kit/scenarios-executables.md` (§3), the three-table declaration from `docs/agent-kit/boundaries.md` (§2); the Dependency Rule comes from `clean-architecture`. The very existence of `/setup`, the `candidate` status and the rule "write it only if a layer or tool is detected" are **kit conventions**, with no book source.
