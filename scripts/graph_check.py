#!/usr/bin/env python3
"""Vérifie la conformité d'un graphe d'orchestration, sans l'exécuter.

Un graphe se reconnaît à sa forme, pas à son exécution : chaque nœud a une
vérification exécutable (ou un humain qui regarde), chaque arrêt est un
événement observable, chaque question ouverte suspend, et chaque boucle est
bornée. Ce script refuse les graphes qui n'ont pas ces propriétés ; il ne lance
aucun nœud, n'appelle aucun modèle et ne produit aucun état.

Depuis la version « composition », un graphe peut appeler un sous-graphe
versionné avec `uses: nom@version`. L'appel déclare ses entrées (`with`), lie
ses sorties (`out`) et borne sa profondeur (`max-depth`). Le sous-graphe est un
contrat : un seul arrêt, au moins une porte exécutable, pas de porte propre sur
le nœud d'appel, pas de cycle d'appels.

Le format est un bloc Markdown :

    ```graph
    graph: nom
    version: 1
    cap: à quoi sert la chaîne
    inputs: a, b
    outputs: resultat
    start: premier-noeud
    max_cost: 5                          # optionnel : budget du run, en USD
    max_tokens: 200000                   # optionnel : budget du run, en tokens
    max_time: 1800                       # optionnel : budget du run, en secondes

    node premier-noeud
      does: ce que fait le nœud
      check: `commande` | none
      gate: auto | human:role
      agent: true                          # optionnel : un agent exécute le nœud avant la porte
      max_cost: 1.50                       # optionnel : budget du nœud, en USD
      max_tokens: 50000                    # optionnel : budget du nœud, en tokens
      max_time: 300                        # optionnel : budget du nœud, en secondes
      sees: ce que l'humain regarde        # requis si gate est human:
      max: 10                              # requis dans une boucle
      pass: noeud-suivant
      fail: stop:rejete

    node appel
      uses: tdd-microcycle@1
      with: scenario=S1, test-command=`pytest -q`
      out: preuve
      max: 3
      pass: noeud-suivant
      fail: suspend:bloque

    stop fini
      event: `commande` et `autre-commande`
      after: dernier-noeud

    suspend validation
      asks: la question ouverte ?
      owner: PO
      resume: noeud-a-reprendre
    ```

Un fichier `.graph` contient le même contenu sans les clôtures Markdown. Le
registre par défaut est `docs/agent-kit/graphs/*.graph`.

Usage :
    python3 scripts/graph_check.py README.md skills/agent-harness/SKILL.md
    python3 scripts/graph_check.py --registry docs/agent-kit/graphs docs/agent-kit/graphs.md
    python3 scripts/graph_check.py --quiet README.md

Code de sortie : 0 si tous les blocs sont conformes, 1 sinon.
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
    """Les cibles d'une arête : une seule, éventuellement préfixée `stop:`/`suspend:`."""
    return [part.strip() for part in value.split(",") if part.strip()]


def _resolve(graph: dict, target: str) -> tuple[str, str] | None:
    """(kind, id) d'une cible, ou None si elle ne désigne rien."""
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
    """Découpe sur `sep` hors des backticks : une commande peut contenir une virgule."""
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
    """Une liste `a, b, c` ; les espaces sont ignorés."""
    return [part.strip() for part in value.split(",") if part.strip()]


def _parse_with(value: str) -> tuple[dict[str, str], list[str]]:
    """`clé=valeur, clé=`commande`` → dictionnaire, problèmes de forme."""
    params: dict[str, str] = {}
    problems: list[str] = []
    for part in _split_top_level(value):
        if "=" not in part:
            problems.append(f"paramètre sans « = » : {part!r}")
            continue
        key, raw = part.split("=", 1)
        key, raw = key.strip(), raw.strip()
        if not PARAM_KEY.match(key):
            problems.append(f"clé de paramètre invalide : {key!r}")
            continue
        if not raw:
            problems.append(f"paramètre « {key} » vide")
            continue
        if key in params:
            problems.append(f"paramètre « {key} » déclaré deux fois")
            continue
        params[key] = raw
    return params, problems


def _parse_uses(value: str) -> tuple[str, int] | None:
    """`nom@version` → (nom, version), ou None."""
    match = USES.match(value.strip())
    if not match:
        return None
    return match.group(1), int(match.group(2))


def _budget_problem(owner: str, field: str, value: str) -> str | None:
    """`max_cost`/`max_time` : nombre > 0 ; `max_tokens` : entier > 0."""
    if field == "max_tokens":
        if value.isdigit() and int(value) > 0:
            return None
        return f"{owner} : « {field}: {value} » doit être un entier strictement positif"
    try:
        number = float(value)
    except ValueError:
        number = float("nan")
    if not math.isfinite(number) or number <= 0:
        return f"{owner} : « {field}: {value} » doit être un nombre strictement positif"
    return None


def parse(text: str) -> tuple[dict, list[str]]:
    """Lit un bloc et rend (graphe, problèmes de syntaxe)."""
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
                    problems.append(f"ligne {lineno} : nœud « {ident} » déclaré deux fois")
                nodes.setdefault(ident, {})
                current = ("node", ident)
            elif kind == "stop":
                if ident in stops:
                    problems.append(f"ligne {lineno} : arrêt « {ident} » déclaré deux fois")
                stops.setdefault(ident, {})
                current = ("stop", ident)
            else:
                if ident in suspends:
                    problems.append(f"ligne {lineno} : suspension « {ident} » déclarée deux fois")
                suspends.setdefault(ident, {})
                current = ("suspend", ident)
            continue

        field_match = FIELD.match(line)
        if field_match:
            if current is None:
                problems.append(f"ligne {lineno} : champ hors d'un nœud, d'un arrêt ou d'une suspension")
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

        problems.append(f"ligne {lineno} : ligne incomprise « {line.strip()} »")

    return (
        {"header": header, "nodes": nodes, "stops": stops, "suspends": suspends},
        problems,
    )


def _node_targets(graph: dict, name: str) -> list[str]:
    """Cibles brutes des arêtes `pass`/`fail` d'un nœud."""
    data = graph["nodes"][name]
    return _targets(data.get("pass", "")) + _targets(data.get("fail", ""))


def _cycle_nodes(graph: dict) -> list[set[str]]:
    """Composantes fortement connexes qui contiennent une boucle."""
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
    """Nœuds atteignables depuis `start` et arrêts qu'ils peuvent cibler (ou via `after`)."""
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
    """Une porte exécutable, directement ou dans un sous-graphe appelé."""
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
    """Refuse les placeholders `${finding.X}` dont X n'est pas un champ connu."""
    problems: list[str] = []
    for placeholder in PLACEHOLDER.findall(with_value):
        if not placeholder.startswith("finding."):
            continue
        field = placeholder.removeprefix("finding.")
        if field in FINDING_PLACEHOLDERS:
            continue
        problems.append(
            f"nœud « {name} » : placeholder « ${{{placeholder}}} » désigne un champ "
            f"finding inconnu (champs : {', '.join(FINDING_FIELDS)})"
        )
    return problems


def _foreach_problems(name: str, node: dict, nodes: dict) -> list[str]:
    """Contraintes du champ « foreach » : réservé aux appels, vers un nœud de revue."""
    foreach_value = node.get("foreach")
    if foreach_value is None:
        return []
    if not node.get("uses"):
        return [f"nœud « {name} » : champ « foreach » réservé aux nœuds d'appel"]

    problems: list[str] = []
    target = nodes.get(foreach_value)
    if target is None:
        problems.append(
            f"nœud « {name} » : « foreach: {foreach_value} » ne désigne aucun nœud"
        )
    elif not target.get("review"):
        problems.append(
            f"nœud « {name} » : « foreach: {foreach_value} » doit désigner "
            "un nœud de revue (champ « review »)"
        )
    max_value = node.get("max", "")
    if not (max_value.isdigit() and int(max_value) > 0):
        problems.append(
            f"nœud « {name} » : « foreach » exige un « max » entier strictement positif"
        )
    problems.extend(_foreach_placeholder_problems(name, node.get("with", "")))
    return problems


def _depth(key: tuple[str, int], registry: dict, seen: set | None = None) -> int:
    """Profondeur d'appel sous ce sous-graphe (0 s'il n'appelle personne)."""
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
    """Refuse les cycles d'appels : un sous-graphe ne peut pas se rappeler lui-même."""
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
                problems.append(f"cycle d'appels : {rendered}")
            elif state.get(uses, 0) == 0:
                visit(uses, stack + [uses])
        state[key] = 2

    for key in registry:
        if state.get(key, 0) == 0:
            visit(key, [key])
    return problems


def check(graph: dict, registry: dict | None = None, callable_graph: bool = False) -> list[str]:
    """Vérifie les propriétés du graphe ; rend les problèmes, jamais un verdict."""
    problems: list[str] = []
    header, nodes, stops, suspends = (
        graph["header"],
        graph["nodes"],
        graph["stops"],
        graph["suspends"],
    )

    for key in REQUIRED_HEADER:
        if not header.get(key):
            problems.append(f"en-tête : « {key} » absent")

    for key in sorted(set(header) - KNOWN_HEADER):
        problems.append(f"en-tête : champ inconnu « {key} »")

    version = header.get("version")
    if version is not None and not version.isdigit():
        problems.append(f"en-tête : « version: {version} » n'est pas un entier")

    for field in BUDGET_FIELDS:
        if field in header:
            problem = _budget_problem("en-tête", field, header.get(field, ""))
            if problem:
                problems.append(problem)

    inputs = _parse_list(header.get("inputs", ""))
    outputs = _parse_list(header.get("outputs", ""))
    for label, names in (("inputs", inputs), ("outputs", outputs)):
        duplicates = {name for name in names if names.count(name) > 1}
        for name in sorted(duplicates):
            problems.append(f"en-tête : « {label} » déclare deux fois « {name} »")

    if callable_graph:
        if not version or not version.isdigit():
            problems.append("un sous-graphe appelé doit déclarer une « version » entière")
        if len(stops) != 1:
            problems.append("un sous-graphe appelé doit avoir exactement un arrêt")
        if not _has_executable(graph, registry or {}):
            problems.append("un sous-graphe appelé doit avoir au moins une porte exécutable")

    names = list(nodes) + list(stops) + list(suspends)
    for name in sorted({name for name in names if names.count(name) > 1}):
        problems.append(f"identifiant « {name} » utilisé par plusieurs nœuds, arrêts ou suspensions")

    if not nodes:
        problems.append("graphe vide : aucun nœud")
    if not stops:
        problems.append("aucun arrêt : un graphe sans événement de sortie est une boucle ouverte")

    start = header.get("start") or next(iter(nodes), None)
    if start and start not in nodes:
        problems.append(f"« start: {start} » ne désigne aucun nœud")

    for name, node in nodes.items():
        for field in sorted(set(node) - KNOWN_NODE):
            problems.append(f"nœud « {name} » : champ inconnu « {field} »")
        uses = node.get("uses")
        if uses:
            for field in CALL_NODE_FIELDS:
                if not node.get(field):
                    problems.append(f"nœud « {name} » : champ « {field} » absent")
            for forbidden in ("check", "gate", "sees", "agent", "review", "grid"):
                if node.get(forbidden):
                    problems.append(
                        f"nœud « {name} » : un nœud d'appel n'a pas de porte propre "
                        f"(champ « {forbidden} » interdit ; la porte est celle du sous-graphe)"
                    )
            for field in BUDGET_FIELDS:
                if node.get(field):
                    problems.append(
                        f"nœud « {name} » : un nœud d'appel n'a pas de budget propre "
                        f"(champ « {field} » interdit ; le budget se déclare à l'en-tête "
                        "ou sur un nœud exécuté)"
                    )
            key = _parse_uses(uses)
            if key is None:
                problems.append(
                    f"nœud « {name} » : « uses: {uses} » doit être de la forme « nom@version »"
                )
            elif registry is None or key not in registry:
                problems.append(f"nœud « {name} » : sous-graphe « {uses} » introuvable")
            else:
                subgraph = registry[key]
                sub_inputs = set(_parse_list(subgraph["header"].get("inputs", "")))
                sub_outputs = set(_parse_list(subgraph["header"].get("outputs", "")))
                params, param_problems = _parse_with(node.get("with", ""))
                for problem in param_problems:
                    problems.append(f"nœud « {name} » : {problem}")
                missing = sorted(sub_inputs - set(params))
                extra = sorted(set(params) - sub_inputs)
                if missing:
                    problems.append(
                        f"nœud « {name} » : entrée(s) manquante(s) pour « {uses} » : "
                        + ", ".join(missing)
                    )
                if extra:
                    problems.append(
                        f"nœud « {name} » : entrée(s) inconnue(s) pour « {uses} » : "
                        + ", ".join(extra)
                    )
                out = node.get("out")
                if sub_outputs and not out:
                    problems.append(
                        f"nœud « {name} » : sortie non liée (champ « out » absent)"
                    )
                if out and not sub_outputs:
                    problems.append(
                        f"nœud « {name} » : « out: {out} » sans sortie déclarée par « {uses} »"
                    )
                if out and not PARAM_KEY.match(out):
                    problems.append(f"nœud « {name} » : « out: {out} » n'est pas un nom valide")
                max_depth = node.get("max-depth", str(MAX_DEPTH))
                if not max_depth.isdigit() or not 1 <= int(max_depth) <= MAX_DEPTH:
                    problems.append(
                        f"nœud « {name} » : « max-depth: {max_depth} » doit être un entier "
                        f"entre 1 et {MAX_DEPTH}"
                    )
                else:
                    required_depth = 1 + _depth(key, registry)
                    if required_depth > int(max_depth):
                        problems.append(
                            f"nœud « {name} » : « max-depth: {max_depth} » trop petit "
                            f"pour une profondeur de {required_depth}"
                        )
        else:
            for field in REQUIRED_NODE_FIELDS:
                if not node.get(field):
                    problems.append(f"nœud « {name} » : champ « {field} » absent")

            gate = node.get("gate", "")
            check_value = node.get("check", "")
            commands = COMMAND.findall(check_value)

            agent_value = node.get("agent")
            if agent_value is not None and agent_value != "true":
                problems.append(
                    f"nœud « {name} » : « agent: {agent_value} » doit valoir « true »"
                )

            review_value = node.get("review")
            grid_value = node.get("grid")
            if review_value is not None:
                if review_value not in REVIEW_KINDS:
                    problems.append(
                        f"nœud « {name} » : review « {review_value} » inconnu "
                        f"(MVP : {', '.join(REVIEW_KINDS)})"
                    )
                if not grid_value:
                    problems.append(
                        f"nœud « {name} » : « review: {review_value} » exige un champ « grid »"
                    )
                if not gate.startswith("human:"):
                    problems.append(
                        f"nœud « {name} » : un nœud de revue exige une gate humaine "
                        f"(gate: human:rôle), pas « {gate or '—'} »"
                    )
                if agent_value == "true":
                    problems.append(
                        f"nœud « {name} » : un nœud de revue (review) ne peut pas porter "
                        "« agent: true »"
                    )
            if grid_value is not None:
                if review_value is None:
                    problems.append(
                        f"nœud « {name} » : champ « grid » sans champ « review »"
                    )
                if not GRID_SLUG.match(grid_value):
                    problems.append(
                        f"nœud « {name} » : « grid: {grid_value} » doit être un slug "
                        "minuscule (a-z, 0-9, tirets)"
                    )

            if gate == "auto":
                if not commands:
                    problems.append(
                        f"nœud « {name} » : gate auto sans commande backtickée dans « check » "
                        f"(le modèle ne peut pas être sa propre porte)"
                    )
            elif gate.startswith("human:"):
                if not gate.removeprefix("human:").strip():
                    problems.append(f"nœud « {name} » : gate human: sans rôle")
                if not node.get("sees"):
                    problems.append(f"nœud « {name} » : gate humaine sans champ « sees »")
            elif gate:
                problems.append(f"nœud « {name} » : gate « {gate} » inconnue (auto | human:rôle)")

        problems.extend(_foreach_problems(name, node, nodes))

        for field in ("pass", "fail"):
            for target in _targets(node.get(field, "")):
                if _resolve(graph, target) is None:
                    problems.append(f"nœud « {name} » : « {field}: {target} » ne désigne rien")

        max_value = node.get("max")
        if max_value is not None and not max_value.isdigit():
            problems.append(f"nœud « {name} » : « max: {max_value} » n'est pas un entier")

        for field in BUDGET_FIELDS:
            if field in node:
                problem = _budget_problem(f"nœud « {name} »", field, node.get(field, ""))
                if problem:
                    problems.append(problem)

    for name, stop in stops.items():
        for field in sorted(set(stop) - KNOWN_STOP):
            problems.append(f"arrêt « {name} » : champ inconnu « {field} »")
        for field in STOP_FIELDS:
            if not stop.get(field):
                problems.append(f"arrêt « {name} » : champ « {field} » absent")
        event = stop.get("event", "")
        if event and not (COMMAND.search(event) or "human:" in event):
            problems.append(
                f"arrêt « {name} » : l'événement doit être une commande backtickée ou human:rôle, "
                f"pas « {event} »"
            )
        if stop.get("after") and _resolve(graph, stop["after"]) is None:
            problems.append(f"arrêt « {name} » : « after: {stop['after']} » ne désigne rien")

    for name, suspend in suspends.items():
        for field in sorted(set(suspend) - KNOWN_SUSPEND):
            problems.append(f"suspension « {name} » : champ inconnu « {field} »")
        for field in SUSPEND_FIELDS:
            if not suspend.get(field):
                problems.append(f"suspension « {name} » : champ « {field} » absent")
        asks = suspend.get("asks", "")
        if asks and not asks.rstrip().endswith("?"):
            problems.append(f"suspension « {name} » : « asks » doit être une question ouverte (terminée par ?)")
        resume = suspend.get("resume", "")
        if resume and _resolve(graph, resume) != ("node", resume):
            problems.append(f"suspension « {name} » : « resume: {resume} » ne désigne aucun nœud")

    cycles = _cycle_nodes(graph)
    for component in cycles:
        auto = [
            name
            for name in component
            if _node_is_executable(graph["nodes"][name], registry)
        ]
        if not auto:
            problems.append(
                "boucle "
                + ", ".join(sorted(component))
                + " : aucune porte exécutable, la sortie ne dépend que d'un jugement"
            )
        bounded = [name for name in component if graph["nodes"][name].get("max", "").isdigit()]
        if not bounded:
            problems.append(
                "boucle "
                + ", ".join(sorted(component))
                + " : aucune borne « max » déclarée"
            )

    if start and nodes:
        reachable, reachable_stops = _reachability(graph, start)
        for name in sorted(set(nodes) - reachable):
            problems.append(f"nœud « {name} » : inatteignable depuis « {start} »")
        for name in sorted(set(stops) - reachable_stops):
            problems.append(f"arrêt « {name} » : inatteignable depuis « {start} »")

    return problems


def blocks(text: str) -> list[str]:
    """Les contenus des blocs ```graph d'un texte Markdown."""
    return BLOCK.findall(text)


def _file_blocks(path: Path) -> list[str]:
    """Un `.graph` est un bloc nu ; un `.md` porte ses blocs clôturés."""
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".graph":
        return [text]
    return BLOCK.findall(text)


def _report(name: str, syntax: list[str], problems: list[str]) -> list[str]:
    return [f"[{name}] {problem}" for problem in syntax + problems]


def check_text(text: str, registry: dict | None = None) -> list[str]:
    """Vérifie tous les blocs ```graph d'un texte ; rend les problèmes numérotés."""
    if registry is None:
        registry, _ = load_registry(default_graph_paths())
    problems: list[str] = []
    for position, block in enumerate(blocks(text), 1):
        graph, syntax = parse(block)
        name = graph["header"].get("graph", f"bloc {position}")
        problems.extend(_report(name, syntax, check(graph, registry)))
    return problems


def check_file(path: Path, registry: dict | None = None) -> tuple[int, list[str]]:
    """(nombre de blocs, problèmes) pour un fichier Markdown ou `.graph`."""
    if registry is None:
        registry, _ = load_registry(default_graph_paths())
    found = _file_blocks(path)
    problems: list[str] = []
    for position, block in enumerate(found, 1):
        graph, syntax = parse(block)
        name = graph["header"].get("graph", f"bloc {position}")
        problems.extend(_report(name, syntax, check(graph, registry)))
    return len(found), problems


def default_graph_paths(root: Path = ROOT) -> list[Path]:
    """Le registre livré : un fichier `.graph` par sous-graphe."""
    return sorted((root / "docs" / "agent-kit" / "graphs").glob("*.graph"))


def _blocks_from_text(text: str) -> list[str]:
    return BLOCK.findall(text) if "```graph" in text else [text]


def load_registry_text(texts: list[str]) -> tuple[dict, list[str]]:
    """Construit un registre à partir de textes de graphes ; rend (registre, problèmes)."""
    registry: dict[tuple[str, int], dict] = {}
    problems: list[str] = []
    for text in texts:
        for block in _blocks_from_text(text):
            graph, syntax = parse(block)
            name = graph["header"].get("graph", "<sans nom>")
            problems.extend(_report(name, syntax, []))
            graph_id = graph["header"].get("graph")
            version = graph["header"].get("version")
            if not graph_id:
                problems.append("[registre] graphe sans « graph »")
                continue
            if not version or not version.isdigit():
                problems.append(f"[{graph_id}] « version » absente ou non entière")
                continue
            key = (graph_id, int(version))
            if key in registry:
                problems.append(f"[{graph_id}@{version}] déclaré deux fois")
                continue
            registry[key] = graph

    for key, graph in registry.items():
        graph_id, version = key
        for problem in check(graph, registry, callable_graph=True):
            problems.append(f"[{graph_id}@{version}] {problem}")
    problems.extend(f"[registre] {problem}" for problem in _registry_cycles(registry))
    return registry, problems


def load_registry(paths: list[Path]) -> tuple[dict, list[str]]:
    """Lit les fichiers du registre ; rend (registre, problèmes)."""
    texts: list[str] = []
    problems: list[str] = []
    for path in paths:
        if not path.is_file():
            problems.append(f"{path} : fichier de registre absent")
            continue
        texts.append(path.read_text(encoding="utf-8"))
    registry, found = load_registry_text(texts)
    return registry, problems + found


def check_paths(
    paths: list[Path], registry_paths: list[Path] | None = None
) -> tuple[int, list[str]]:
    """Vérifie un ensemble de fichiers avec un registre unique ; rend (blocs, problèmes)."""
    registry_paths = list(registry_paths if registry_paths is not None else default_graph_paths())
    registry, problems = load_registry(registry_paths)
    known = {path.resolve() for path in registry_paths}
    total = len(registry)
    for path in paths:
        if path.resolve() in known:
            continue
        count, found = check_file(path, registry)
        total += count
        problems.extend(f"{path} : {problem}" for problem in found)
    return total, problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Vérifie des graphes d'orchestration.")
    parser.add_argument("paths", nargs="+", help="fichiers Markdown ou `.graph` à vérifier")
    parser.add_argument(
        "--registry",
        action="append",
        default=None,
        help="fichier ou dossier du registre (défaut : docs/agent-kit/graphs)",
    )
    parser.add_argument("--quiet", action="store_true", help="n'affiche que les problèmes")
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
        print(f"\n{len(problems)} problème(s) — {total} bloc(s) vérifié(s)")
        return 1

    if not args.quiet:
        print(f"Graphes conformes — {total} bloc(s) vérifié(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
