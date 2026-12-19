---
description: Analyzes existing code — repository, module or service — and writes a survey in docs/architecture/survey.md: candidate contexts, dependency direction, hot spots, execution quality, workstreams. Modifies nothing, executes nothing.
---

Scope: $ARGUMENTS

If the scope above is empty, ask **what** to analyze and **why** — which change, which cost, which takeover — then stop. A survey without a question is a documentation dump.

You produce a **situated finding**, not exhaustive documentation: what costs, not what exists.

## Skills to load

| Question | Skill |
|---|---|
| In which direction dependencies go, and where the boundary is violated | `clean-architecture` |
| Which candidate contexts, and what relationship between them | `ddd-strategic` |
| What the system does when a call does not respond | `resilience` |
| Which structures to document, which drivers to retain | `architecture-practice` |
| A hot spot is local: readability, duplication, size | `clean-code` |

Two or three are enough to start. Do not load `ddd-tactical` before having evidence of a domain model in the code.

## Steps

1. **Bound the scope.** List the roots read and, explicitly, what will not be read. If the scope exceeds a few modules, propose a split and stop at the first one.
2. **Read before judging.** In this order: folder structure and build manifests; direction of imports and calls; existing tests; integration point configuration. Each finding carries a file and a line.
3. **Map candidate contexts.** From reading alone, you propose — you do not confirm. Confirmation belongs to `domain-modeler`.
4. **Name the hot spots.** For each one: the precise change that costs a lot, and the structure that prevents it. A hot spot without a named blocked change is a preference, not a finding.
5. **Execution quality.** Integration points without timeouts, absence of a circuit breaker, unbounded queues or pools, synchronous work on the critical path (`resilience`).
6. **Choose at most three workstreams**, ordered by cost of inaction — not by elegance.
7. **Write `docs/architecture/survey.md`.**
8. **Produce the report**: files read, findings by severity, what was not read, what should be measured, the next step.

## File template

```text
# Survey — <scope>

**Question**: <the change or cost that motivates the analysis>
**Read**: <N files, roots>
**Not read**: <folders excluded, and why>

## Candidate contexts
| Candidate context | Observed boundaries | Evidence (file:line) | Confidence |

## Dependency direction
| Violation | Where | What the Dependency Rule would require |

## Hot spots
| Hot spot | Blocked change | Why | Cost |

## Execution quality
| Integration point | Failure mode | Evidence | Missing |

## Proposed workstreams
1. <workstream> — <cost of inaction>

## Next step
- A context boundary is at stake → `domain-modeler`: the survey proposes it, it does not settle it.
- The PO retains a workstream → `/backlog <workstream>` to turn it into US.
- The workstream touches code without tests → `tdd-pair`, legacy mode: characterization first.
- Nothing is retained → stop: the survey commits no work.

## Conclusion
One sentence: what costs, and what this survey cannot say.

## What should be measured
| Measure | How | Why it is missing here |
```

## Rules

- Each finding carries a file and a line. Without evidence, it is an assumption, and it is written as such.
- No context boundary asserted: the survey proposes candidates, `domain-modeler` settles them.
- No complete diagram, no inventory of all files: a survey that describes everything says nothing.
- Do not conclude on a single metric — file size, number of imports, coverage. Name the symptom and its consequence.
- Modify nothing, execute nothing, install nothing. You did not run the tests or the system: never claim to have measured.
- If a module is illegible to the point of blocking reading, say so and stop there rather than guess.
- Do not name an architecture pattern as a fact: "this is a service", "this is an aggregate" are assumptions until an invariant is shown.
- End with a one-sentence conclusion. Without it, the survey is a list of findings, not an arbitration.

---

**Provenance**: the Dependency Rule and component boundaries come from `clean-architecture`; contexts and their relationship from `ddd-strategic`; integration points and failure modes from `resilience`; architectural drivers and quality scenarios from `architecture-practice`. The pages are in those skills, not here: this file adds no rule that is not already paginated there.
