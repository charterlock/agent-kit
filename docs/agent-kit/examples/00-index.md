# Worked examples

Six filled-in artifacts, on the same product thread: reducing the monthly closing of an accounting firm from 6.2 to 3 working days.

| Example | Produced by | What it shows |
|---|---|---|
| [Impact map](01-impact-map.md) | `/impact-map` | a measured objective, named actors, a blocking branch, a non-software option |
| [Ready US](02-user-story.md) | `/backlog`, then `/refine-us` | concrete scenarios, business/technical separation, a `READY` verdict |
| [Orchestration graph](03-graph.md) | `/graph` | executable gates, an observable stop, a suspension, a bounded loop |
| [Subgraph](04-subgraph.md) | `tdd-pair`, `loop-engineer` | a scenario called by a parent graph, one gate per phase, a suspension |
| [Executable scenario](05-executable-scenario.md) | `tdd-pair` | the canonical US, a named test, a Gherkin projection, the `/verify-us` report |
| [Boundary gate](06-boundary-gate.md) | `tdd-pair`, `design-gate` | a domain that imports the ORM, the declaration, four failing proofs, the return to the cycle |

**These are instances, not templates.** The template lives in the command that produces the artifact. These files show what an acceptable output looks like — not what to copy, and not one more rule.

**Names, amounts, dates and validations are invented.** The line "The PO has validated" set to `Yes` shows the shape of a ready US; in a real project, it is written only after a real validation.

**If an example contradicts a skill, the skill prevails.** An example proves nothing: it illustrates.

## What they do not show

- **No test actually run.** The code snippets and runner outputs show the shape of the link, not an execution produced by the kit.
- **No real numbers.** The impact map measurements serve to show the scale, the meter and the constraint, not to be reused.
- **No decision made.** Each artifact ends with what remains to be ratified by the PO.
