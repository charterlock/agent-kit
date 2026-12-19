# Subgraph — a scenario called by a parent graph

*Fictitious example. The parent calls `tdd-microcycle@1` for one scenario, then has the evidence reviewed. The commands cited illustrate gates; they do not come from the kit.*

**Goal**: deliver scenario S1 of the CSV export by calling the TDD micro-cycle, without copying its phases — given by the accountant, on 2026-05-20.

**Graph**:

```graph
graph: export-csv-scenario
cap: deliver scenario S1 of the CSV export by calling the TDD micro-cycle
start: s1

node s1
  does: have tdd-worker execute S1
  uses: tdd-microcycle@1
  with: scenario=S1, test-command=`pytest tests/acceptance/test_export_csv.py -k S1`, test-path=tests/, src-path=app/
  out: s1-proof
  max: 2
  pass: review
  fail: suspend:scenario-design

node review
  does: review the diff and the red evidence
  check: none
  gate: human:dev
  sees: the diff, the test, the red output and the green output
  pass: stop:done
  fail: s1

stop done
  event: `pytest tests/acceptance/test_export_csv.py -k S1` passes and human:dev has approved

suspend scenario-design
  asks: is scenario S1 complete, and is the seam chosen?
  owner: dev
  resume: s1
```

**Gates**:

| Node | What checks it | Who decides to continue |
|---|---|---|
| `s1` | the gates of `tdd-microcycle@1`: `red` fails on an assertion, `green` passes, `refactor` stays green | the exit code, through the subgraph |
| `review` | the diff, the test and the red/green outputs | `human:dev` |

**Composition**:

- `uses: tdd-microcycle@1` — versioned subgraph, shipped in `docs/agent-kit/graphs/tdd-microcycle.graph`.
- `with` provides the four inputs: `scenario`, `test-command`, `test-path`, `src-path`.
- `out: s1-proof` binds the subgraph outputs.
- The `s1` node has **neither `check` nor `gate`**: the gate is that of the subgraph phases.
- `max: 2` bounds retries of the call; `max-depth` bounds the depth (default 8).

**Not covered**:

- Replaying the test on the code from before the fix remains a CI command: the subgraph proves red in the session, not the order of commits.
- Reading the CSV in Excel remains a human check, outside the graph.
