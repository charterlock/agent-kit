# Patterns 6-7 — Validating frequently and evolving documentation (ch. 10-11)

## Validating frequently

An executable spec validated frequently becomes as reliable as code (p. 23). Without frequent validation, the spec diverges from the system and trust collapses.

**Reducing instability** (p. 164-165):

- Find the most annoying thing, fix it, repeat.
- Identify flaky tests through CI history.
- Create **simpler test doubles** for external systems; selectively isolate external systems.
- Try **multi-stage validation**; run tests in transactions; fast checks for reference data.
- Make asynchronous processing optional; **do not use executable specs as end-to-end validations**.
- On a legacy system or with poor test support, proceed by progressive retrofit (p. 164-165).

**The environment** (p. 166-167): a dedicated continuous validation environment, fully automated deployment, and management of external data sources.

**Timing** (p. 170): **wait for events, not elapsed time** — fixed `sleep` calls are the source of flakiness.

**Getting feedback faster** (p. 173-179):

- Introduce "**business time**" (simulate business time rather than waiting).
- Avoid in-memory databases for testing; **separate fast and slow tests**; keep nightly packs stable; parallelize.
- Split long packs into modules (p. 174); create a **current-iteration pack** (p. 177).

**Handling failing tests** (p. 179-181): a pack of known regression failures, and automatically check which tests are disabled. A failing test disabled **in place** (rather than moved to a separate pack) rots the suite without leaving a trace.

## Evolving documentation

The most advanced teams do not stop at validated specs: they ensure they are **organized, easy to find, consistent** — and update them when understanding of the domain evolves (p. 24).

- **Readable** (p. 183-185): avoid technical automation concepts in tests; **base language on personas**; collaborate on defining the language; organize by UI navigation or business processes; use tags rather than URLs; do not create long specs (p. 184); do not use many small specs for a single feature (p. 184); look for **higher-level concepts** (p. 185).
- **Consistent** (p. 186-190): **evolve a language** (p. 187), document the **building blocks** (p. 190).
- **Organized for access** (p. 191-195): organize current work by stories, then reorganize by functional areas; for the UI, end-to-end traceability, etc.
- **Listen to your living documentation** (p. 196): specs that become heavy, confusing or duplicated are a signal — a symptom of a poorly split domain model, not a formatting problem.

The loop closes: when a rule needs revisiting (extending free delivery), you read the living documentation to understand the existing behavior, re-specify collaboratively, illustrate with new examples, refine, automate, validate, reorganize — and the cycle starts again (p. 27).
