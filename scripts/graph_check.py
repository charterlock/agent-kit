#!/usr/bin/env python3
"""Checks the conformance of an orchestration graph without executing it.

A graph is recognised by its shape, not by its execution: each node has an
executable check (or a human who looks), each stop is an observable event,
each open question suspends, and each loop is bounded. This script rejects
graphs that do not have these properties; it starts no node, calls no model
and produces no state.

Since the "composition" version, a graph can call a versioned subgraph with
`uses: name@version`. The call declares its inputs (`with`), binds its outputs
(`out`) and bounds its depth (`max-depth`). The subgraph is a contract: a
single stop, at least one executable gate, no gate of its own on the call
node, no call cycle.

The format is a Markdown block:

    ```graph
    graph: name
    version: 1
    cap: what the chain is for
    inputs: a, b
    outputs: result
    start: first-node
    max_cost: 5                          # optional: run budget, in USD
    max_tokens: 200000                   # optional: run budget, in tokens
    max_time: 1800                       # optional: run budget, in seconds

    node first-node
      does: what the node does
      check: `command` | none
      gate: auto | human:role
      agent: true                          # optional: an agent runs the node before the gate
      max_cost: 1.50                       # optional: node budget, in USD
      max_tokens: 50000                    # optional: node budget, in tokens
      max_time: 300                        # optional: node budget, in seconds
      sees: what the human looks at        # required if gate is human:
      max: 10                              # required in a loop
      pass: next-node
      fail: stop:rejected

    node call
      uses: tdd-microcycle@1
      with: scenario=S1, test-command=`pytest -q`
      out: proof
      max: 3
      pass: next-node
      fail: suspend:blocked

    stop finished
      event: `command` and `other-command`
      after: last-node

    suspend validation
      asks: the open question ?
      owner: PO
      resume: node-to-resume
    ```

A `.graph` file contains the same content without the Markdown fences. The
default registry is `docs/agent-kit/graphs/*.graph`.

Usage:
    python3 scripts/graph_check.py README.md skills/agent-harness/SKILL.md
    python3 scripts/graph_check.py --registry docs/agent-kit/graphs docs/agent-kit/graphs.md
    python3 scripts/graph_check.py --quiet README.md

Exit code: 0 if all blocks are conformant, 1 otherwise.
"""

from __future__ import annotations

import argparse
import math
import re
import sys
from pathlib import Path

BLOCK = re.compile(r"```graph\n(.*?)```", re.S)
HEADER = re.compile(r"^(node|stop|suspend)\s+([A-Za-z0-9_.-]+)\s*$")
TOP = re.compile(r"^([a-z][a-z_-]*):\s*(.*)$")
FIELD = re.compile(r"^ {2}([a-z][a-z_-]*):\s*(.*)$")
TARGET = re.compile(r"^(?:(stop|suspend):)?([A-Za-z0-9_.-]+)$")
COMMAND = re.compile(r"`([^`]+)`")
USES = re.compile(r"^([a-z0-9][a-z0-9-]*)@(\d+)$")
PARAM_KEY = re.compile(r"^[a-z][a-z0-9-]*$")

REQUIRED_HEADER = ("graph", "cap")
REQUIRED_NODE_FIELDS = ("does", "check", "gate", "pass", "fail")
CALL_NODE_FIELDS = ("uses", "pass", "fail")
STOP_FIELDS = ("event",)
SUSPEND_FIELDS = ("asks", "owner", "resume")
BUDGET_FIELDS = ("max_cost", "max_tokens", "max_time")
KNOWN_HEADER = {
    "graph",
    "cap",
    "start",
    "version",
    "inputs",
    "outputs",
    "max_cost",
    "max_tokens",
    "max_time",
}
KNOWN_NODE = {
    "does",
    "check",
    "gate",
    "agent",
    "sees",
    "max",
    "pass",
    "fail",
    "uses",
    "with",
    "out",
    "foreach",
    "max-depth",
    "max_cost",
    "max_tokens",
    "max_time",
    "review",
    "grid",
}
REVIEW_KINDS = ("code",)
GRID_SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FINDING_FIELDS = (
    "id",
    "severity",
    "kind",
    "category",
    "title",
    "file",
    "line",
    "symptom",
    "fix",
    "rule",
    "impact",
    "test",
    "skill",
)
FINDING_PLACEHOLDERS = FINDING_FIELDS + ("location",)
PLACEHOLDER = re.compile(r"\$\{([^}]+)\}")
KNOWN_STOP = {"event", "after"}
KNOWN_SUSPEND = {"asks", "owner", "resume"}
MAX_DEPTH = 8

ROOT = Path(__file__).resolve().parent.parent
GRAPHS_DIR = ROOT / "docs" / "agent-kit" / "graphs"


def _targets(value: str) -> list[str]:
    """Targets of an edge: a single one, optionally prefixed with `stop:`/`suspend:`."""
    return [part.strip() for part in value.split(",") if part.strip()]


def _resolve(graph: dict, target: str) -> tuple[str, str] | None:
    """(kind, id) of a target, or None if it designates nothing."""
    match = TARGET.match(target)
    if not match:
        return None
    prefix, name = match.groups()
    if prefix == "stop":
        return ("stop", name) if name in graph["stops"] else None
    if prefix == "suspend":
        return ("suspend", name) if name in graph["suspends"] else None
    if name in graph["nodes"]:
        return ("node", name)
    if name in graph["stops"]:
        return ("stop", name)
    if name in graph["suspends"]:
        return ("suspend", name)
    return None


def _split_top_level(value: str, sep: str = ",") -> list[str]:
    """Split on `sep` outside backticks: a command can contain a comma."""
    parts: list[str] = []
    buffer: list[str] = []
    in_command = False
    for char in value:
        if char == "`":
            in_command = not in_command
        if char == sep and not in_command:
            parts.append("".join(buffer).strip())
            buffer = []
            continue
        buffer.append(char)
    parts.append("".join(buffer).strip())
    return [part for part in parts if part]


def _parse_list(value: str) -> list[str]:
    """A list `a, b, c`; whitespace is ignored."""
    return [part.strip() for part in value.split(",") if part.strip()]


def _parse_with(value: str) -> tuple[dict[str, str], list[str]]:
    """`key=value, key=`command`` → dictionary, shape problems."""
    params: dict[str, str] = {}
    problems: list[str] = []
    for part in _split_top_level(value):
        if "=" not in part:
            problems.append(f"parameter without \"=\": {part!r}")
            continue
        key, raw = part.split("=", 1)
        key, raw = key.strip(), raw.strip()
        if not PARAM_KEY.match(key):
            problems.append(f"invalid parameter key: {key!r}")
            continue
        if not raw:
            problems.append(f"parameter \"{key}\" is empty")
            continue
        if key in params:
            problems.append(f"parameter \"{key}\" declared twice")
            continue
        params[key] = raw
    return params, problems


def _parse_uses(value: str) -> tuple[str, int] | None:
    """`name@version` → (name, version), or None."""
    match = USES.match(value.strip())
    if not match:
        return None
    return match.group(1), int(match.group(2))


def _budget_problem(owner: str, field: str, value: str) -> str | None:
    """`max_cost`/`max_time`: number > 0; `max_tokens`: integer > 0."""
    if field == "max_tokens":
        if value.isdigit() and int(value) > 0:
            return None
        return f"{owner}: \"{field}: {value}\" must be a strictly positive integer"
    try:
        number = float(value)
    except ValueError:
        number = float("nan")
    if not math.isfinite(number) or number <= 0:
        return f"{owner}: \"{field}: {value}\" must be a strictly positive number"
    return None


def parse(text: str) -> tuple[dict, list[str]]:
    """Reads a block and returns (graph, syntax problems)."""
    header: dict[str, str] = {}
    nodes: dict[str, dict[str, str]] = {}
    stops: dict[str, dict[str, str]] = {}
    suspends: dict[str, dict[str, str]] = {}
    problems: list[str] = []
    current: tuple[str, str] | None = None

    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue

        header_match = HEADER.match(line)
        if header_match:
            kind, ident = header_match.groups()
            if kind == "node":
                if ident in nodes:
                    problems.append(f"line {lineno}: node \"{ident}\" declared twice")
                nodes.setdefault(ident, {})
                current = ("node", ident)
            elif kind == "stop":
                if ident in stops:
                    problems.append(f"line {lineno}: stop \"{ident}\" declared twice")
                stops.setdefault(ident, {})
                current = ("stop", ident)
            else:
                if ident in suspends:
                    problems.append(f"line {lineno}: suspend \"{ident}\" declared twice")
                suspends.setdefault(ident, {})
                current = ("suspend", ident)
            continue

        field_match = FIELD.match(line)
        if field_match:
            if current is None:
                problems.append(f"line {lineno}: field outside a node, stop or suspend")
                continue
            key, value = field_match.groups()
            bucket = {"node": nodes, "stop": stops, "suspend": suspends}[current[0]]
            bucket[current[1]][key] = value.strip()
            continue

        top_match = TOP.match(line)
        if top_match and current is None:
            key, value = top_match.groups()
            header[key] = value.strip()
            continue

        problems.append(f"line {lineno}: unrecognized line \"{line.strip()}\"")

    return (
        {"header": header, "nodes": nodes, "stops": stops, "suspends": suspends},
        problems,
    )


def _node_targets(graph: dict, name: str) -> list[str]:
    """Raw targets of the `pass`/`fail` edges of a node."""
    data = graph["nodes"][name]
    return _targets(data.get("pass", "")) + _targets(data.get("fail", ""))


def _cycle_nodes(graph: dict) -> list[set[str]]:
    """Strongly connected components that contain a loop."""
    adjacency = {
        name: [
            target
            for target in _node_targets(graph, name)
            if _resolve(graph, target) == ("node", target)
        ]
        for name in graph["nodes"]
    }

    index: dict[str, int] = {}
    low: dict[str, int] = {}
    stack: list[str] = []
    on_stack: set[str] = set()
    cycles: list[set[str]] = []
    counter = [0]

    def strongconnect(node: str) -> None:
        index[node] = low[node] = counter[0]
        counter[0] += 1
        stack.append(node)
        on_stack.add(node)
        for target in adjacency[node]:
            if target not in index:
                strongconnect(target)
                low[node] = min(low[node], low[target])
            elif target in on_stack:
                low[node] = min(low[node], index[target])
        if low[node] == index[node]:
            component: set[str] = set()
            while True:
                member = stack.pop()
                on_stack.discard(member)
                component.add(member)
                if member == node:
                    break
            if len(component) > 1 or node in adjacency[node]:
                cycles.append(component)

    for node in adjacency:
        if node not in index:
            strongconnect(node)
    return cycles


def _reachability(graph: dict, start: str) -> tuple[set[str], set[str]]:
    """Nodes reachable from `start` and stops they can target (or via `after`)."""
    nodes: set[str] = set()
    stops: set[str] = set()
    pending = [start]
    while pending:
        name = pending.pop()
        if name in nodes or name not in graph["nodes"]:
            continue
        nodes.add(name)
        for target in _node_targets(graph, name):
            resolved = _resolve(graph, target)
            if resolved is None:
                continue
            kind, ident = resolved
            if kind == "node":
                pending.append(ident)
            elif kind == "stop":
                stops.add(ident)
    for name, stop in graph["stops"].items():
        after = stop.get("after")
        if after and _resolve(graph, after) == ("node", after) and after in nodes:
            stops.add(name)
    return nodes, stops


def _has_executable(graph: dict, registry: dict | None, seen: set | None = None) -> bool:
    """An executable gate, directly or in a called subgraph."""
    seen = seen or set()
    for node in graph["nodes"].values():
        if node.get("gate") == "auto" and COMMAND.search(node.get("check", "")):
            return True
        uses = _parse_uses(node.get("uses", ""))
        if uses and registry and uses in registry and uses not in seen:
            if _has_executable(registry[uses], registry, seen | {uses}):
                return True
    return False


def _node_is_executable(node: dict, registry: dict | None) -> bool:
    if node.get("gate") == "auto" and COMMAND.search(node.get("check", "")):
        return True
    uses = _parse_uses(node.get("uses", ""))
    if uses and registry and uses in registry:
        return _has_executable(registry[uses], registry, {uses})
    return False


def _foreach_placeholder_problems(name: str, with_value: str) -> list[str]:
    """Rejects `${finding.X}` placeholders whose X is not a known field."""
    problems: list[str] = []
    for placeholder in PLACEHOLDER.findall(with_value):
        if not placeholder.startswith("finding."):
            continue
        field = placeholder.removeprefix("finding.")
        if field in FINDING_PLACEHOLDERS:
            continue
        problems.append(
            f"node \"{name}\": placeholder \"${{{placeholder}}}\" designates an unknown "
            f"finding field (fields: {', '.join(FINDING_FIELDS)})"
        )
    return problems


def _foreach_problems(name: str, node: dict, nodes: dict) -> list[str]:
    """Constraints of the "foreach" field: reserved for calls, to a review node."""
    foreach_value = node.get("foreach")
    if foreach_value is None:
        return []
    if not node.get("uses"):
        return [f"node \"{name}\": field \"foreach\" is reserved for call nodes"]

    problems: list[str] = []
    target = nodes.get(foreach_value)
    if target is None:
        problems.append(
            f"node \"{name}\": \"foreach: {foreach_value}\" designates no node"
        )
    elif not target.get("review"):
        problems.append(
            f"node \"{name}\": \"foreach: {foreach_value}\" must designate "
            "a review node (field \"review\")"
        )
    max_value = node.get("max", "")
    if not (max_value.isdigit() and int(max_value) > 0):
        problems.append(
            f"node \"{name}\": \"foreach\" requires a strictly positive integer \"max\""
        )
    problems.extend(_foreach_placeholder_problems(name, node.get("with", "")))
    return problems


def _depth(key: tuple[str, int], registry: dict, seen: set | None = None) -> int:
    """Call depth under this subgraph (0 if it calls nobody)."""
    seen = seen or set()
    if key in seen:
        return MAX_DEPTH + 1
    graph = registry.get(key)
    if not graph:
        return 0
    depth = 0
    for node in graph["nodes"].values():
        uses = _parse_uses(node.get("uses", ""))
        if uses and uses in registry:
            depth = max(depth, 1 + _depth(uses, registry, seen | {key}))
    return depth


def _registry_cycles(registry: dict) -> list[str]:
    """Rejects call cycles: a subgraph cannot call itself back."""
    problems: list[str] = []
    state: dict[tuple[str, int], int] = {}

    def visit(key: tuple[str, int], stack: list[tuple[str, int]]) -> None:
        state[key] = 1
        for node in registry[key]["nodes"].values():
            uses = _parse_uses(node.get("uses", ""))
            if not uses or uses not in registry:
                continue
            if state.get(uses) == 1:
                start = stack.index(uses)
                cycle = stack[start:] + [uses]
                rendered = " → ".join(f"{name}@{version}" for name, version in cycle)
                problems.append(f"call cycle: {rendered}")
            elif state.get(uses, 0) == 0:
                visit(uses, stack + [uses])
        state[key] = 2

    for key in registry:
        if state.get(key, 0) == 0:
            visit(key, [key])
    return problems


def check(graph: dict, registry: dict | None = None, callable_graph: bool = False) -> list[str]:
    """Checks the graph's properties; returns problems, never a verdict."""
    problems: list[str] = []
    header, nodes, stops, suspends = (
        graph["header"],
        graph["nodes"],
        graph["stops"],
        graph["suspends"],
    )

    for key in REQUIRED_HEADER:
        if not header.get(key):
            problems.append(f"header: \"{key}\" missing")

    for key in sorted(set(header) - KNOWN_HEADER):
        problems.append(f"header: unknown field \"{key}\"")

    version = header.get("version")
    if version is not None and not version.isdigit():
        problems.append(f"header: \"version: {version}\" is not an integer")

    for field in BUDGET_FIELDS:
        if field in header:
            problem = _budget_problem("header", field, header.get(field, ""))
            if problem:
                problems.append(problem)

    inputs = _parse_list(header.get("inputs", ""))
    outputs = _parse_list(header.get("outputs", ""))
    for label, names in (("inputs", inputs), ("outputs", outputs)):
        duplicates = {name for name in names if names.count(name) > 1}
        for name in sorted(duplicates):
            problems.append(f"header: \"{label}\" declares \"{name}\" twice")

    if callable_graph:
        if not version or not version.isdigit():
            problems.append("a called subgraph must declare an integer \"version\"")
        if len(stops) != 1:
            problems.append("a called subgraph must have exactly one stop")
        if not _has_executable(graph, registry or {}):
            problems.append("a called subgraph must have at least one executable gate")

    names = list(nodes) + list(stops) + list(suspends)
    for name in sorted({name for name in names if names.count(name) > 1}):
        problems.append(f"identifier \"{name}\" used by several nodes, stops or suspends")

    if not nodes:
        problems.append("empty graph: no nodes")
    if not stops:
        problems.append("no stop: a graph without an exit event is an open loop")

    start = header.get("start") or next(iter(nodes), None)
    if start and start not in nodes:
        problems.append(f"\"start: {start}\" designates no node")

    for name, node in nodes.items():
        for field in sorted(set(node) - KNOWN_NODE):
            problems.append(f"node \"{name}\": unknown field \"{field}\"")
        uses = node.get("uses")
        if uses:
            for field in CALL_NODE_FIELDS:
                if not node.get(field):
                    problems.append(f"node \"{name}\": field \"{field}\" missing")
            for forbidden in ("check", "gate", "sees", "agent", "review", "grid"):
                if node.get(forbidden):
                    problems.append(
                        f"node \"{name}\": a call node has no gate of its own "
                        f"(field \"{forbidden}\" forbidden; the gate is the subgraph's)"
                    )
            for field in BUDGET_FIELDS:
                if node.get(field):
                    problems.append(
                        f"node \"{name}\": a call node has no budget of its own "
                        f"(field \"{field}\" forbidden; the budget is declared in "
                        "the header or on an executed node)"
                    )
            key = _parse_uses(uses)
            if key is None:
                problems.append(
                    f"node \"{name}\": \"uses: {uses}\" must have the form \"name@version\""
                )
            elif registry is None or key not in registry:
                problems.append(f"node \"{name}\": subgraph \"{uses}\" not found")
            else:
                subgraph = registry[key]
                sub_inputs = set(_parse_list(subgraph["header"].get("inputs", "")))
                sub_outputs = set(_parse_list(subgraph["header"].get("outputs", "")))
                params, param_problems = _parse_with(node.get("with", ""))
                for problem in param_problems:
                    problems.append(f"node \"{name}\": {problem}")
                missing = sorted(sub_inputs - set(params))
                extra = sorted(set(params) - sub_inputs)
                if missing:
                    problems.append(
                        f"node \"{name}\": missing input(s) for \"{uses}\": "
                        + ", ".join(missing)
                    )
                if extra:
                    problems.append(
                        f"node \"{name}\": unknown input(s) for \"{uses}\": "
                        + ", ".join(extra)
                    )
                out = node.get("out")
                if sub_outputs and not out:
                    problems.append(
                        f"node \"{name}\": output not bound (field \"out\" missing)"
                    )
                if out and not sub_outputs:
                    problems.append(
                        f"node \"{name}\": \"out: {out}\" with no output declared by \"{uses}\""
                    )
                if out and not PARAM_KEY.match(out):
                    problems.append(f"node \"{name}\": \"out: {out}\" is not a valid name")
                max_depth = node.get("max-depth", str(MAX_DEPTH))
                if not max_depth.isdigit() or not 1 <= int(max_depth) <= MAX_DEPTH:
                    problems.append(
                        f"node \"{name}\": \"max-depth: {max_depth}\" must be an integer "
                        f"between 1 and {MAX_DEPTH}"
                    )
                else:
                    required_depth = 1 + _depth(key, registry)
                    if required_depth > int(max_depth):
                        problems.append(
                            f"node \"{name}\": \"max-depth: {max_depth}\" too small "
                            f"for a depth of {required_depth}"
                        )
        else:
            for field in REQUIRED_NODE_FIELDS:
                if not node.get(field):
                    problems.append(f"node \"{name}\": field \"{field}\" missing")

            gate = node.get("gate", "")
            check_value = node.get("check", "")
            commands = COMMAND.findall(check_value)

            agent_value = node.get("agent")
            if agent_value is not None and agent_value != "true":
                problems.append(
                    f"node \"{name}\": \"agent: {agent_value}\" must be \"true\""
                )

            review_value = node.get("review")
            grid_value = node.get("grid")
            if review_value is not None:
                if review_value not in REVIEW_KINDS:
                    problems.append(
                        f"node \"{name}\": unknown review \"{review_value}\" "
                        f"(MVP: {', '.join(REVIEW_KINDS)})"
                    )
                if not grid_value:
                    problems.append(
                        f"node \"{name}\": \"review: {review_value}\" requires a \"grid\" field"
                    )
                if not gate.startswith("human:"):
                    problems.append(
                        f"node \"{name}\": a review node requires a human gate "
                        f"(gate: human:role), not \"{gate or '—'}\""
                    )
                if agent_value == "true":
                    problems.append(
                        f"node \"{name}\": a review node (review) cannot carry "
                        "\"agent: true\""
                    )
            if grid_value is not None:
                if review_value is None:
                    problems.append(
                        f"node \"{name}\": field \"grid\" without field \"review\""
                    )
                if not GRID_SLUG.match(grid_value):
                    problems.append(
                        f"node \"{name}\": \"grid: {grid_value}\" must be a lowercase "
                        "slug (a-z, 0-9, hyphens)"
                    )

            if gate == "auto":
                if not commands:
                    problems.append(
                        f"node \"{name}\": auto gate without a backticked command in \"check\" "
                        f"(the model cannot be its own gate)"
                    )
            elif gate.startswith("human:"):
                if not gate.removeprefix("human:").strip():
                    problems.append(f"node \"{name}\": human: gate without a role")
                if not node.get("sees"):
                    problems.append(f"node \"{name}\": human gate without a \"sees\" field")
            elif gate:
                problems.append(f"node \"{name}\": unknown gate \"{gate}\" (auto | human:role)")

        problems.extend(_foreach_problems(name, node, nodes))

        for field in ("pass", "fail"):
            for target in _targets(node.get(field, "")):
                if _resolve(graph, target) is None:
                    problems.append(f"node \"{name}\": \"{field}: {target}\" designates nothing")

        max_value = node.get("max")
        if max_value is not None and not max_value.isdigit():
            problems.append(f"node \"{name}\": \"max: {max_value}\" is not an integer")

        for field in BUDGET_FIELDS:
            if field in node:
                problem = _budget_problem(f"node \"{name}\"", field, node.get(field, ""))
                if problem:
                    problems.append(problem)

    for name, stop in stops.items():
        for field in sorted(set(stop) - KNOWN_STOP):
            problems.append(f"stop \"{name}\": unknown field \"{field}\"")
        for field in STOP_FIELDS:
            if not stop.get(field):
                problems.append(f"stop \"{name}\": field \"{field}\" missing")
        event = stop.get("event", "")
        if event and not (COMMAND.search(event) or "human:" in event):
            problems.append(
                f"stop \"{name}\": the event must be a backticked command or human:role, "
                f"not \"{event}\""
            )
        if stop.get("after") and _resolve(graph, stop["after"]) is None:
            problems.append(f"stop \"{name}\": \"after: {stop['after']}\" designates nothing")

    for name, suspend in suspends.items():
        for field in sorted(set(suspend) - KNOWN_SUSPEND):
            problems.append(f"suspend \"{name}\": unknown field \"{field}\"")
        for field in SUSPEND_FIELDS:
            if not suspend.get(field):
                problems.append(f"suspend \"{name}\": field \"{field}\" missing")
        asks = suspend.get("asks", "")
        if asks and not asks.rstrip().endswith("?"):
            problems.append(f"suspend \"{name}\": \"asks\" must be an open question (ending with ?)")
        resume = suspend.get("resume", "")
        if resume and _resolve(graph, resume) != ("node", resume):
            problems.append(f"suspend \"{name}\": \"resume: {resume}\" designates no node")

    cycles = _cycle_nodes(graph)
    for component in cycles:
        auto = [
            name
            for name in component
            if _node_is_executable(graph["nodes"][name], registry)
        ]
        if not auto:
            problems.append(
                "loop "
                + ", ".join(sorted(component))
                + ": no executable gate, the exit depends only on a judgement"
            )
        bounded = [name for name in component if graph["nodes"][name].get("max", "").isdigit()]
        if not bounded:
            problems.append(
                "loop "
                + ", ".join(sorted(component))
                + ": no \"max\" bound declared"
            )

    if start and nodes:
        reachable, reachable_stops = _reachability(graph, start)
        for name in sorted(set(nodes) - reachable):
            problems.append(f"node \"{name}\": unreachable from \"{start}\"")
        for name in sorted(set(stops) - reachable_stops):
            problems.append(f"stop \"{name}\": unreachable from \"{start}\"")

    return problems


def blocks(text: str) -> list[str]:
    """The contents of the ```graph blocks of a Markdown text."""
    return BLOCK.findall(text)


def _file_blocks(path: Path) -> list[str]:
    """A `.graph` is a bare block; a `.md` carries its fenced blocks."""
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".graph":
        return [text]
    return BLOCK.findall(text)


def _report(name: str, syntax: list[str], problems: list[str]) -> list[str]:
    return [f"[{name}] {problem}" for problem in syntax + problems]


def check_text(text: str, registry: dict | None = None) -> list[str]:
    """Checks all ```graph blocks of a text; returns the numbered problems."""
    if registry is None:
        registry, _ = load_registry(default_graph_paths())
    problems: list[str] = []
    for position, block in enumerate(blocks(text), 1):
        graph, syntax = parse(block)
        name = graph["header"].get("graph", f"block {position}")
        problems.extend(_report(name, syntax, check(graph, registry)))
    return problems


def check_file(path: Path, registry: dict | None = None) -> tuple[int, list[str]]:
    """(number of blocks, problems) for a Markdown or `.graph` file."""
    if registry is None:
        registry, _ = load_registry(default_graph_paths())
    found = _file_blocks(path)
    problems: list[str] = []
    for position, block in enumerate(found, 1):
        graph, syntax = parse(block)
        name = graph["header"].get("graph", f"block {position}")
        problems.extend(_report(name, syntax, check(graph, registry)))
    return len(found), problems


def default_graph_paths(root: Path = ROOT) -> list[Path]:
    """The delivered registry: one `.graph` file per subgraph."""
    return sorted((root / "docs" / "agent-kit" / "graphs").glob("*.graph"))


def _blocks_from_text(text: str) -> list[str]:
    return BLOCK.findall(text) if "```graph" in text else [text]


def load_registry_text(texts: list[str]) -> tuple[dict, list[str]]:
    """Builds a registry from graph texts; returns (registry, problems)."""
    registry: dict[tuple[str, int], dict] = {}
    problems: list[str] = []
    for text in texts:
        for block in _blocks_from_text(text):
            graph, syntax = parse(block)
            name = graph["header"].get("graph", "<unnamed>")
            problems.extend(_report(name, syntax, []))
            graph_id = graph["header"].get("graph")
            version = graph["header"].get("version")
            if not graph_id:
                problems.append("[registry] graph without \"graph\"")
                continue
            if not version or not version.isdigit():
                problems.append(f"[{graph_id}] \"version\" missing or not an integer")
                continue
            key = (graph_id, int(version))
            if key in registry:
                problems.append(f"[{graph_id}@{version}] declared twice")
                continue
            registry[key] = graph

    for key, graph in registry.items():
        graph_id, version = key
        for problem in check(graph, registry, callable_graph=True):
            problems.append(f"[{graph_id}@{version}] {problem}")
    problems.extend(f"[registry] {problem}" for problem in _registry_cycles(registry))
    return registry, problems


def load_registry(paths: list[Path]) -> tuple[dict, list[str]]:
    """Reads the registry files; returns (registry, problems)."""
    texts: list[str] = []
    problems: list[str] = []
    for path in paths:
        if not path.is_file():
            problems.append(f"{path}: registry file missing")
            continue
        texts.append(path.read_text(encoding="utf-8"))
    registry, found = load_registry_text(texts)
    return registry, problems + found


def check_paths(
    paths: list[Path], registry_paths: list[Path] | None = None
) -> tuple[int, list[str]]:
    """Checks a set of files with a single registry; returns (blocks, problems)."""
    registry_paths = list(registry_paths if registry_paths is not None else default_graph_paths())
    registry, problems = load_registry(registry_paths)
    known = {path.resolve() for path in registry_paths}
    total = len(registry)
    for path in paths:
        if path.resolve() in known:
            continue
        count, found = check_file(path, registry)
        total += count
        problems.extend(f"{path}: {problem}" for problem in found)
    return total, problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Checks orchestration graphs.")
    parser.add_argument("paths", nargs="+", help="Markdown or `.graph` files to check")
    parser.add_argument(
        "--registry",
        action="append",
        default=None,
        help="registry file or directory (default: docs/agent-kit/graphs)",
    )
    parser.add_argument("--quiet", action="store_true", help="only shows problems")
    args = parser.parse_args(argv)

    registry_paths: list[Path] = []
    for raw in args.registry or []:
        path = Path(raw)
        if path.is_dir():
            registry_paths.extend(sorted(path.glob("*.graph")))
        else:
            registry_paths.append(path)

    total, problems = check_paths(
        [Path(raw) for raw in args.paths],
        registry_paths or default_graph_paths(),
    )
    if problems:
        print("\n".join(problems))
        print(f"\n{len(problems)} problem(s) — {total} block(s) checked")
        return 1

    if not args.quiet:
        print(f"Graphs conformant — {total} block(s) checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
