---
description: Turns a goal into an orchestration graph to validate — nodes, executable gates, event stops, suspensions on open questions. Use when someone wants a one-shot, reviewable graph specification from a goal: a chain of agents and human gates, with the exit condition made explicit.
agent: loop-engineer
---

Goal or intent: $ARGUMENTS

If the input above is empty, ask for the goal to turn into a graph, then stop. Without a goal, you do not know what the chain must produce: you do not invent it.

Load the `agent-harness` skill. For the rest, apply the method and rules of the `loop-engineer` agent: this command is a thin wrapper and does not copy its method.

For a user story, start from the standard US graph in `docs/agent-kit/standard-us.md`: behavior variant (one `tdd-cycle@1` per scenario, `verify-us`, `review`, `fix-findings`, `stop done`) or test-only variant (agent nodes, no TDD cycle), with its pre-flight guards. Check the proposal with `scripts/graph_check.py`; a human validates it before execution.

## Output

You produce a **graph proposal to validate**. The command does not execute it: it returns the proposal.

## Next step

The human named in each `gate: human:…` validates the proposal, the goal, the gates and the suspensions; an open suspension first waits for its `owner`. The kit does not ship an executor: the validated graph is handed to the project's executor, and `loop-engineer` audits it or evolves it.

## Refusals

The refusals are those of the `loop-engineer` agent: see the "Explicit refusals" section of `agents/loop-engineer.md`.
