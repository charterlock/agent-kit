---
name: agent-harness
description: Agent harness — orchestration graph, executable gates, observable stops, bounded loops. When an agent stops on its own or you cannot tell whether a step succeeded.
---

# The harness — a graph, not a loop

Full reference: `docs/agent-kit/resilience/` (`03-stability-patterns.md`: bounds), `docs/agent-kit/goos/` (`02-walking-skeleton.md`: completion criterion), `docs/agent-kit/specification-by-example/` (`05-refining-automating.md`: executable spec), `docs/agent-kit/software-testing/` (`01-ripr-model.md`: gate sensitivity), `docs/agent-kit/clean-architecture/` (`06-clean-architecture.md`: Humble Object). Kit digest pages.

**Scope**: this skill owns **who decides the next turn, and what proves a turn is finished**. It does not own the test (`outside-in-tdd`, `tdd-by-example`), nor the executable spec (`specification-by-example`), nor system failures (`resilience`), nor the testable boundary (`clean-architecture`).

**Premise**: a model is not the oracle of its own work. “Things will break” (Release It!, p. 45): the harness does not make the agent deterministic, it makes **the output verifiable**.

## 1. Hard rules

1. **A model is not the oracle of its own work.** Every output is verified by code — test, lint, build, schema — or by a named human, never by the model that produced it.
2. **Every node has a gate.** An executable `check`, or a `sees` field that says what the human looks at. A node without a gate is a disguised prompt.
3. **Every stop is an observable event.** Green `pytest`, merged PR, file written, `human:PO` signed. “The model thinks it is done” is not a stop.
4. **An open question suspends, it is not decided.** Suspension names the question and its decider; the agent does not answer its own question.
5. **Every loop is bounded.** A declared `max` and a gate that can fail; without a bound, it is a leak, not a loop.
6. **Two identical failures stop the loop.** Repeating the same attempt teaches nothing: suspend or exit, no immediate retry (Release It!, p. 113).
7. **The cap is given, not inferred.** The *why* belongs to the human; the agent infers the *what*. If the cap is missing, suspend — do not invent it.
8. **A node does one verifiable thing.** If the gate cannot name what it verifies, the node is too big.
9. **The gate is itself tested.** A gate that always passes verifies nothing (Ammann & Offutt, p. 50: a failure must be reached, infected, propagated and **revealed**).
10. **The graph is a proposal, not a decision.** It is validated before being run, like an impact map or a backlog.
11. **A code node goes through `tdd-microcycle@1`, one behavior per call**: `red` (a red test for the right reason, prod unchanged), `green` (smallest code), `refactor` (green suite, tests unchanged). A `red` node that writes all tests then an `implement` is batch test-first: refuse it.
12. **A gate already green at entry cannot prove the node.** A behavior fix enters through a red test on the previous code; a structure fix enters through refactoring under a safety net. Otherwise the `check` does not distinguish “fixed” from “did nothing”.

## 2. Intention and meta-intention

| | Meta-intention | Intention |
|---|---|---|
| Question | why, for whom, at what cost | what to do, in what order, by which rule |
| Owner | the human, alone | inferable by the agent |
| Form | cap, constraint, accepted trade-off | nodes, edges, gates, bounds |
| Error if the agent meddles | it invents a goal and pursues it | it forgets a case and discovers it too late |

The agent does not receive a task list: it receives a cap and returns a graph — executing is not orchestrating.

## 3. Loop or graph

| | Prompt | `/loop` | Harness |
|---|---|---|---|
| who chooses the next turn | the human | the model | the code |
| who verifies | the human | the model | a gate |
| what stops it | the human | the model thinks it is done | an event |
| what bounds it | nothing | nothing | `max` + circuit breaker |
| what survives the session | nothing | the intention | the graph |

A graph is not a loop that spins: its edges depend on a **result**. It may never go through the same path twice.

## 4. The format

A graph is written in a ```` ```graph ```` block. The kit checks it with `scripts/graph_check.py` (kit repository, not shipped in the overlay); at the user's site, the §8 checklist applies by hand. The checker executes nothing: it rejects a shape incapable of stopping for a good reason.

```graph
graph: fix-billing-bug
cap: fix a billing bug without breaking the rest
start: reproduce

node reproduce
  does: write the failing test that reproduces the bug
  check: `pytest tests/billing -k regression`
  gate: auto
  max: 3
  pass: fix
  fail: suspend:no-repro

node fix
  does: write the smallest fix that makes the test pass
  agent: true
  max_cost: 0.50
  max_tokens: 40000
  max_time: 180
  check: `pytest tests/billing`
  gate: auto
  max: 5
  pass: review
  fail: fix

node review
  does: re-read the diff and the tests
  review: code
  grid: clean-code
  check: none
  gate: human:dev
  sees: the diff, the regression test and its rationale
  pass: stop:merged
  fail: fix

stop merged
  event: `pytest tests/billing` passes and human:dev approved

suspend no-repro
  asks: does the bug reproduce in a test environment?
  owner: dev
  resume: reproduce
```

| Field | Role | Rejected if |
|---|---|---|
| `cap` | the why, carried by the human | missing or empty |
| `node` | a step that produces a verifiable result | — |
| `check` | the command that proves the result | `gate: auto` without a backticked command |
| `sees` | what the human inspects | `gate: human:role` without `sees` |
| `gate` | who decides to continue: `auto` or `human:role` | unknown value |
| `agent` | `true`: an agent runs the `does` before the gate | any value other than `true`; forbidden on a call node |
| `review` | tooled review before the gate: only MVP value `code` (report, never approval) | unknown value; with `agent: true`; call node |
| `grid` | review grid, lowercase slug (`clean-code`…); required with `review` | missing with `review`; without `review`; not a lowercase slug; call node |
| `max_cost` / `max_tokens` / `max_time` | agent ceilings: USD cost, tokens (input, output, reasoning, cache), time in seconds; on a node or in the header (run budget) | non-strictly-positive value; budget on a call node |
| `foreach` | call node iterating over the validated findings of a `review: code` node | without `uses`; target without `review`; `max` not a strictly positive integer; unknown placeholder |
| `max` | the iteration bound | loop without `max` |
| `pass` / `fail` | the edge according to the result | nonexistent target |
| `stop.event` | the stop event | judgment instead of a command or a `human:` |
| `suspend.asks` | the open question | not a question, or no `owner` |

## 4 bis. Compose: embed or call

A graph can call a versioned subgraph: an **embedded subprocess** shares the parent's scope; a **call activity** creates a separate instance (state, version, gates).

| The subgraph… | Form |
|---|---|
| has its own lifecycle, suspension and version | **call** (`uses: nom@version`) |
| is a mere control abbreviation, with no state of its own | embed, or no node |
| is reused by several graphs | **versioned call** |
| has no executable gate of its own | reject |

The call contract:

```text
node s3
  does: have tdd-worker run S3
  uses: tdd-microcycle@1
  with: scenario=S3, test-command=`pytest -q -k S3`, test-path=tests/, src-path=src/
  out: s3-proof
  max: 2
  max-depth: 2
  pass: s4
  fail: suspend:dev-stuck
```

1. `uses` has the form `nom@version`; the `docs/agent-kit/graphs/` registry resolves the version.
2. `with` supplies every input declared by the subgraph, and nothing else.
3. `out` binds the outputs; required as soon as the subgraph declares any.
4. The call node has **no `check`, no `gate`, no `sees`**: the gate is the subgraph's; two gates can contradict each other.
5. The subgraph has **exactly one `stop`**, **at least one executable gate** and a `version`.
6. `max-depth` bounds the depth; a call cycle is rejected.
7. The host prefixes the child's suspensions (`s3.test-design`), maps its failure to `fail` and keeps its history as evidence.
8. `foreach: <revue>` reserves for the call node the loop over the findings of a `review: code` node: one call per finding, `max` a strictly positive integer, `${finding.<champ>}` and `${finding.location}` (`fichier:ligne`, or `fichier` if `line` is `null`) in `with`; unknown placeholder rejected. The `code-reviewer` returns the mandatory `findings` block; the runner tolerates its absence (unstructured, nothing to iterate over) and rejects an invalid block.

The call does not make the subgraph more honest; replaying the test before the fix remains the external evidence.

## 5. The six gates

1. **Executable verification** — `check`, yes or no by its exit code.
2. **The stop event** — `stop.event`, observable from outside the model.
3. **The suspension** — `suspend`: an open question stops the chain instead of letting it guess.
4. **The bound** — `max`: a loop declares how many times it may retry.
5. **The circuit breaker** — two identical failures cut the loop and escalate (Release It!, p. 115-118).
6. **The cap** — without it, the graph produces work, not value.

A seventh property holds them together: **no edge depends on the model's judgment**. The model fills in a node; it does not decide whether the node succeeded.

## 6. Decision tree

```
Is this work finished?
├─ a command can prove it ..................... check: `…`, gate: auto
├─ only a human can judge it .................. gate: human:role + sees
└─ nobody can judge it now .................... suspend: the open question

A node fails:
├─ first time ................................. go back upstream, declared bound
├─ same failure, same reason .................. suspend or stop: failure
└─ infrastructure failure ..................... circuit breaker: stop

The request:
├─ “let the agent decide when it is done” ..... refuse: not a stop
├─ “loop until it works” ...................... refuse: open loop
└─ “no need for a gate, it's obvious” ......... refuse: the gate is the test
```

## 7. Warning signs

| Signal observed | Diagnosis | Action |
|---|---|---|
| A node without `check` or `sees` | a prompt inside a graph | add the gate or remove the node |
| `gate: auto` with `check: none` | the model is its own gate | replace with a command |
| A `stop` whose event is “it's done” | stop by judgment | name the command or the `human:` |
| A loop without `max` | open loop | declare the bound, or exit |
| An immediate retry after failure | amplification (p. 113) | bound + circuit breaker |
| A suspension that answers itself | decision made by the agent | name `owner` and wait |
| A “build the whole feature” node | gate unable to name what it verifies | split |
| A cap missing or reworded by the agent | meta-intention usurped | suspend |
| A gate that has never failed | it proves nothing | degrade it, check that it turns red |
| A gate green before and after the node | it does not prove the node | require a red at entry or a gate that fails before |

## 8. Review checklist

- [ ] The cap is written, and it comes from the human.
- [ ] Each node has an executable `check` or a human `sees`.
- [ ] Each `gate: auto` carries a backticked command.
- [ ] Each `gate: human:` names a role and what it looks at.
- [ ] Each stop is an observable event, not an assessment.
- [ ] Each open question has a suspension, an `owner` and a `resume`.
- [ ] Each loop has a `max` and a gate that can fail.
- [ ] A node that produces code calls `tdd-microcycle@1`, one behavior per call, with a red for the right reason — not a catch-all `red` node.
- [ ] A `fail` edge does not return to a node whose gate is already green at entry.
- [ ] A called subgraph is versioned, with a single stop and at least one executable gate.
- [ ] A call node carries neither `check`, nor `gate`, nor `sees`, nor `review`/`grid`; inputs and outputs are bound.
- [ ] A `foreach` node targets a `review: code` node, with a strictly positive integer `max` and known `finding` placeholders.
- [ ] A review node carries `review: code`, a lowercase-slug `grid` and a `human:role` gate; its report is not an approval.
- [ ] Two identical failures have a planned exit.
- [ ] No edge depends on a self-assessment.
- [ ] The graph passes `python3 scripts/graph_check.py` (kit repository), or each item is checked by hand.

## 9. Explicit refusals

| Request | Response |
|---|---|
| “The agent stops when it is done” | Refuse: “done” must be an event; name the command or the human who observes it. |
| “Loop until it works” | Refuse: without `max` or a circuit breaker, open loop. |
| “No test, we'll see in UAT” | Refuse: the gate is the test; no gate, no harness. |
| “We'll write the test afterwards, it just has to pass” | Refuse: a test written after the code does not prove what is needed; the gate comes first. |
| “Write all the tests first, we'll implement afterwards” | Refuse as TDD: batch test-first. Split into `tdd-microcycle@1` calls, one behavior at a time. |
| “Fix the findings, the suite is already green” | Refuse: a test that has never failed does not prove the fix; red first for a behavior, refactoring under a safety net for a structure. |
| “The model can verify its own work” | Refuse: it would produce the judgment of its own output; a gate is external. |
| “Make me a graph for the whole project” | Refuse: one graph per cap, not for the company. |
| “Add a node that decides whether the step is good” | Refuse: self-assessment with a node name. |
| “Copy the subgraph into the parent” | Refuse: a reusable subgraph is a versioned call, not a copy. |
| “Call a subgraph without a version” | Refuse: `uses` requires `nom@version`; otherwise the parent changes under its feet. |
| “Add a gate on the call node” | Refuse: the gate is the subgraph's; two gates can contradict each other. |
| “We'll suspend later” | Refuse: an open question left unsuspended will be decided by default. |
| “You can infer the cap from the code” | Refuse: the code says the what, not the why; suspend. |

## 10. Response format

1. **The cap** — restated in one sentence, with its provenance.
2. **The graph** — a complete ```` ```graph ```` block, compliant with the §8 checklist.
3. **The gates** — one line per node: what verifies it, and who decides; for a call node, the gate is the subgraph's.
4. **The composition** — called subgraphs (`nom@version`), inputs supplied, outputs bound; “none” if flat.
5. **What remains open** — suspensions, question and decider.
6. **What the graph does not prove** — the properties no gate covers.
