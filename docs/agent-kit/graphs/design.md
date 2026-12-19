# Design note — composing graphs

This note keeps the decisions that led to the registry. It does not replace the cited sources: it says what the kit retained, what it discarded, and why.

## The problem

A flat graph forces a method to be copied into every path. The copy drifts: a gate fixed in one place remains wrong in the other. Composition solves duplication, but it opens four questions:

1. **Identity** — same execution or separate instance?
2. **State** — shared scope or own state?
3. **Interface** — implicit variables or explicit inputs/outputs?
4. **Proof** — does the parent's gate cover the child, or does each level keep its own?

## What the state of the art says

The most useful distinction is BPMN's: **embedded subprocess** (same identity, same scope, no result of its own) versus **call activity** (separate instance, version, input/output mappings, boundary events). A subgraph that has its own lifecycle, its own suspension and its own gates is a **call**.

Mature systems converge on four contracts:

| Contract | Examples |
|---|---|
| Typed interface | BPMN variable mappings ; LangGraph state schema ; Mastra `inputSchema`/`outputSchema` ; GitHub `with`/`outputs` |
| State and identity | Temporal child workflow (own event history) ; LangGraph `per-invocation`/`per-thread` ; DBOS workflow ID |
| Failure and cancellation | BPMN boundary events ; Temporal `ParentClosePolicy` ; Inngest `NonRetriableError` ; saga/compensation |
| Version | BPMN `bindingType` ; GitHub `@ref` ; LangGraph migrations ; Temporal versioning |

Agent frameworks add two questions: **who decides the next turn** (the code or the model) and **how a suspension bubbles up**. LangGraph bubbles interruptions up; AutoGen GraphFlow and Google ADK expose explicit graphs; OpenAI Agents SDK distinguishes handoff (LLM) and code orchestration. CrewAI Flows and LlamaIndex Workflows compose through events, which decouples but hides the edges.

The reference catalogue remains the **Workflow Patterns** (WCP1-43): recursion (WCP22), multi-instance (WCP12-15), cancellation (WCP19-20, WCP25), structured loop (WCP21). It provides the vocabulary of bounds and cancellation regions.

## The seven hard problems

| Problem | Canonical solution | Pitfall |
|---|---|---|
| Interface | mappings, schemas, `with`/`out` | implicit interface = hidden coupling |
| State / identity | separate instance, namespace, workflow ID | shared state = ambiguous resumes |
| Control | conditional edges, routers, `Send`, `Map` | mixing static edges and dynamic routing |
| Failure | child retry, `ParentClosePolicy`, compensation | composed retry (A→B→C→D) |
| Suspension | interruptions, boundary events, signals | a suspension that does not say who resumes |
| Proof | event history, traces, artifacts, gates | the model judges its own work |
| Version | `@version`, `bindingType`, migrations | an unpinned call changes under your feet |

## What the kit retained

**A versioned call, statically validated.**

- `uses: name@version` — the `docs/agent-kit/graphs/` registry resolves the version.
- `with` — all declared inputs, nothing else.
- `out` — binds the outputs.
- `max-depth` — bounds the depth; call cycles are rejected.
- The call node has **neither `check`, nor `gate`, nor `sees`**: the gate is the subgraph's.
- A called subgraph has **exactly one `stop`**, **at least one executable gate**, and a `version`.

The kit ships no executor: it ships the contract and the checker. The host executing a call prefixes the child's suspensions (`s3.test-design`), maps its failure to `fail`, and keeps its history as evidence.

## What the kit discarded, and why

| Option | Decision | Reason |
|---|---|---|
| Inline copy | discarded | drift between copies ; no identity |
| Unversioned call | discarded | the parent changes under its feet |
| Gate on the call node | discarded | two gates may contradict each other |
| Recursion | discarded in v1 | it would need a bound and a termination proof ; cycles are rejected |
| `map` over a collection | deferred | the parent can loop through a triage node ; a combinator will come if the need is proven |
| Child execution with own state | deferred | it belongs to the host ; the kit ships the contract |
| Event-driven composition | discarded | it hides the edges and complicates bounds |

## What composition does not solve

The call does not make the subgraph more honest. If the `red` gate is weak, the call inherits the weakness. The external proof remains **replaying the test on the code from before the fix** — a CI command, not a property of the format.

## Sources

- [BPMN call activities — Camunda](https://docs.camunda.io/docs/components/modeler/bpmn/call-activities/)
- [BPMN embedded subprocess — Camunda](https://docs.camunda.io/docs/components/modeler/bpmn/embedded-subprocesses/)
- [Workflow Control-Flow Patterns](http://www.workflowpatterns.com/patterns/control/)
- [Temporal — Child Workflows](https://docs.temporal.io/child-workflows)
- [LangGraph — Subgraphs](https://docs.langchain.com/oss/python/langgraph/use-subgraphs)
- [LangGraph — Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)
- [Google ADK — Graph workflows](https://google.github.io/adk-docs/graphs/)
- [AutoGen — GraphFlow](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/graph-flow.html)
- [OpenAI Agents SDK — Orchestration](https://openai.github.io/openai-agents-python/multi_agent/)
- [Mastra — Workflows](https://mastra.ai/docs/workflows/overview)
- [Inngest — step.invoke](https://www.inngest.com/docs/reference/functions/step-invoke)
- [DBOS — Workflows](https://docs.dbos.dev/typescript/tutorials/workflow-tutorial)
