---
description: Rewrites the project documentation after a code pass — reads the diff and, if provided, the review that accompanies it, discovers invalidated docs (README, docs/, ADR, HLD, API doc, runbooks) and updates them. Assumes no location and does not touch the kit reference.
---

Scope: $ARGUMENTS

The scope is a **diff** (`HEAD~1..HEAD`, `staged`, a commit), optionally followed by a **review** (`<range> review.md`) produced by `code-reviewer` and a **`/verify-us` report** (`<range> verification.md`). If the scope is empty, ask for the **comparison base** and, if the project has several, the **documentation scope** to cover, then stop. Without a diff, there is no code pass: no rewriting.

You rewrite **by difference**, not by writing prose. You assume no location, no format and no naming convention: you discover the project's docs.

The review, if provided, is a **checklist of assumptions**: it says which doc is likely to have become false. It never replaces the diff line that proves it.

## Skills to load

| Question | Skill |
|---|---|
| The doc describes an architecture, views, a rationale | `architecture-practice` |
| The diff moved a boundary or changed the dependency direction | `clean-architecture` |
| The diff changed a context or its relationship | `ddd-strategic` |
| The diff changed an integration point or a failure mode | `resilience` |
| The project keeps US and the diff implements one | `user-stories` |

Two or three are enough, and only if the doc concerned raises the question. A README that lists commands requires no skill.

## Documentation surfaces

| Surface | Examples | What you may touch there |
|---|---|---|
| README, guide, onboarding | `README.md`, `CONTRIBUTING.md`, `guides/` | prerequisites, commands, described behavior |
| Architecture and decisions | `architecture/`, ADR, HLD | views, rationale, discarded alternative, revision history |
| API and contracts | OpenAPI, `api/`, request examples | signatures, errors, examples — or a reference to the generator |
| Operations | runbooks, `ops/`, alerting | procedures, timeouts, dependencies, failure modes |
| Product and US | story backlog, for example `docs/us/` if `/backlog` is used | "Implementation" section; never the readiness verdict |
| Tests and executable scenarios | `.feature`, step definitions, acceptance tests | **nothing**: these are test artifacts, not project docs; updating them belongs to `tdd-pair` |
| Kit reference, if installed | `docs/agent-kit/` | **nothing**: it is the books' documentation, not the project's |

A generated doc (OpenAPI, API reference, diagram) is not rewritten by hand: regenerate it with its tool, or report the command that does so.

## Steps

1. **Fix the base.** Read the diff of the scope (`git diff <range>`, `git diff --cached`, `git show <commit>`). If it is empty, stop. Also read `git status` so as not to miss an untracked file. If a review is provided, read it after the diff: it guides the search, it proves nothing.
2. **Discover the project's docs.** From the diff, list the existing docs that talk about the code touched: README, `docs/`, ADR, HLD, API doc, runbooks, changelog, guides. Do not assume they are in `docs/` or that they follow a template.
3. **Read before judging.** For each candidate doc, note what it claims about the code touched and where it proves it. A missing doc is not created here: report it and refer to the command or tool that produces it.
4. **Classify the diff by documentation effect** — five categories only:
   - observable behavior → README, guide, product doc, US status;
   - structure (file, module, dependency) → architecture, ADR, module view;
   - boundary or context → architecture, ADR, `clean-architecture` and `ddd-strategic`;
   - API or contract → API doc, examples, errors;
   - integration point or failure mode → runbook, operations doc, `resilience`.
   A diff that falls into none of the five rewrites nothing.
5. **Cross-check with the review, if provided.** Each line of its "Documentation impact" is an assumption to verify against the diff. If a diff line invalidates the doc, rewrite it; if the review flags a doc without a diff line, put it in "Docs flagged by the review, outside the diff" — do not rewrite it without proof.
6. **Rewrite each affected doc, line by line.** Keep the existing format, tone and vocabulary. Each new or corrected claim carries evidence: `file:line`, commit or test. An architecture decision also records the discarded alternative and the assumption (p. 346-347).
7. **US status, if the project keeps them.** Add an "Implementation" section at the end of each affected US: commit, added tests, covered scenarios, uncovered scenarios, date, status. If a `/verify-us` report is provided, reuse its coverage table, including the `Type` column; otherwise, write `coverage not verified` — do not invent that a scenario is covered. Touch neither the scenarios, nor the assumptions, nor the out-of-scope, nor the readiness verdict: the US belongs to the PO.
8. **Write the log** (template below). It is the command's output: without it, the rewrite is not verifiable.
9. **Produce the report**: docs discovered, docs modified, docs left as is and why, what the diff does not prove.

## Log template

```text
# Sync docs — <base>..<head>

**Base**: <commit or range>
**Docs discovered**: <list, with their location>
**Docs not read**: <list, and why>

## Update log
| Doc | Claim | Evidence (file:line, commit, test) | Action |

## Docs left as is
| Doc | Why the diff does not invalidate it |

## Docs flagged by the review, outside the diff
| Doc | Claim | Why the diff does not prove it | Where to fix it |

## What the diff does not prove
| Claim | Why it remains unproven | Where to measure it |

## Next step
- A doc contradicts a PO decision → the PO settles it before any merge (suspension `docs-conflict`).
- Docs are flagged outside the diff, or claims remain unproven → the dev names who fixes or measures them.
- No contradiction → the PO reviews the documentation diff, then merges; after the merge, `Stage` becomes `delivered` in `docs/us/00-index.md` (you do not change it yourself).

## Conclusion
One sentence: what changed in the docs, and what is waiting for a decision.
```

## Rules

- **No rewriting without a diff line.** A sentence that the diff does not invalidate stays intact.
- **A review is not a diff.** It guides the search; only a diff line authorizes a rewrite. A doc flagged without proof goes into "Docs flagged by the review, outside the diff".
- **No invention.** An unproven claim is marked as an assumption or sent to "What the diff does not prove".
- **Assume no location or format.** Discover the project's docs; do not file them into a tree the project did not choose.
- **The US belongs to the PO.** Scenarios, assumptions, out-of-scope and verdict are never rewritten; only the implementation status is added, with evidence.
- **A scenario is `covered` only if a `/verify-us` report or a located test proves it.** Otherwise it is `not verified`: a green suite does not prove coverage of a scenario.
- **A `.feature` is a test artifact.** Do not rewrite it here: updating it belongs to `tdd-pair`, and the US remains the spec.
- **A `.feature` without a step definition or runner does not prove a scenario.** It does not make it `covered`.
- **The `## Execution` block of `docs/us/00-index.md`** may be updated if the diff changes the test command or path, with the diff line that proves it.
- **If the kit is installed, never touch `docs/agent-kit/`.** It is the books' reference documentation, not the project's.
- **Do not rewrite a generated doc by hand.** Regenerate it with its tool, or report it.
- **Do not reformat a doc the diff does not invalidate.** A code pass is not a style pass.
- **Do not create a missing doc.** Report it and refer to the command or tool that produces it.
- **Run neither the tests nor the system.** You read the diff and the existing tests; a missing measurement goes into "What the diff does not prove".
- **If the diff is too large**, split it by doc, handle the first one, and return the plan for the next ones. Do not compress.
- **If the code contradicts a documented decision**, write the contradiction and the alternative; do not smooth it over.
- End with a one-sentence conclusion. Without it, the log is a list of diffs, not an update.

---

**Provenance**: design and documentation are the same work (SAPI p. 329); views and their cost (p. 332); the rationale, the discarded alternative and the version/date/status/history control line (p. 346-347); documentation is versioned and published like code (p. 351) — `docs/agent-kit/architecture-practice/`. Dependency direction comes from `clean-architecture`; contexts from `ddd-strategic`; integration points from `resilience`. The following are kit conventions with no book source: classifying the diff into five documentation effects, the log template, the review as a documentation-impact checklist, the `/verify-us` report as coverage proof, and the rule "the US belongs to the PO" (already carried by `tdd-pair`).
