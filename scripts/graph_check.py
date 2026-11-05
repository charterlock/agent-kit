#!/usr/bin/env python3
"""Vérifie la conformité d'un graphe d'orchestration, sans l'exécuter.

Un graphe se reconnaît à sa forme, pas à son exécution : chaque nœud a une
vérification exécutable (ou un humain qui regarde), chaque arrêt est un
événement observable, chaque question ouverte suspend, et chaque boucle est
bornée. Ce script refuse les graphes qui n'ont pas ces propriétés ; il ne lance
aucun nœud, n'appelle aucun modèle et ne produit aucun état.

Le format est un bloc Markdown :

    ```graph
    graph: nom
    cap: à quoi sert la chaîne
    start: premier-noeud

    node premier-noeud
      does: ce que fait le nœud
      check: `commande` | none
      gate: auto | human:role
      sees: ce que l'humain regarde        # requis si gate est human:
      max: 10                              # requis dans une boucle
      pass: noeud-suivant
      fail: stop:rejete

    stop fini
      event: `commande` et `autre-commande`
      after: dernier-noeud

    suspend validation
      asks: la question ouverte ?
      owner: PO
      resume: noeud-a-reprendre
    ```

Usage :
    python3 scripts/graph_check.py README.md skills/agent-harness/SKILL.md
    python3 scripts/graph_check.py --quiet README.md

Code de sortie : 0 si tous les blocs sont conformes, 1 sinon.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BLOCK = re.compile(r"```graph\n(.*?)```", re.S)
HEADER = re.compile(r"^(node|stop|suspend)\s+([A-Za-z0-9_.-]+)\s*$")
TOP = re.compile(r"^([a-z]+):\s*(.*)$")
FIELD = re.compile(r"^ {2}([a-z]+):\s*(.*)$")
TARGET = re.compile(r"^(?:(stop|suspend):)?([A-Za-z0-9_.-]+)$")
COMMAND = re.compile(r"`([^`]+)`")

REQUIRED_HEADER = ("graph", "cap")
REQUIRED_NODE_FIELDS = ("does", "check", "gate", "pass", "fail")
STOP_FIELDS = ("event",)
SUSPEND_FIELDS = ("asks", "owner", "resume")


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
        if top_match and (current is None or top_match.group(1) in ("graph", "cap", "start")):
            key, value = top_match.groups()
            header[key] = value.strip()
            continue

        problems.append(f"ligne {lineno} : ligne incomprise « {line.strip()} »")

    return (
        {"header": header, "nodes": nodes, "stops": stops, "suspends": suspends},
        problems,
    )


def _cycle_nodes(graph: dict) -> list[set[str]]:
    """Composantes fortement connexes qui contiennent une boucle."""
    adjacency = {
        name: [t for t in _targets(node.get("pass", "")) + _targets(node.get("fail", ""))]
        for name, node in graph["nodes"].items()
    }
    adjacency = {
        name: [target for target in targets if _resolve(graph, target) == ("node", target)]
        for name, targets in adjacency.items()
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


def _reachable(graph: dict, start: str) -> set[str]:
    seen: set[str] = set()
    pending = [start]
    while pending:
        node = pending.pop()
        if node in seen or node not in graph["nodes"]:
            continue
        seen.add(node)
        data = graph["nodes"][node]
        for target in _targets(data.get("pass", "")) + _targets(data.get("fail", "")):
            if _resolve(graph, target) == ("node", target):
                pending.append(target)
    return seen


def check(graph: dict) -> list[str]:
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
        for field in REQUIRED_NODE_FIELDS:
            if not node.get(field):
                problems.append(f"nœud « {name} » : champ « {field} » absent")

        gate = node.get("gate", "")
        check_value = node.get("check", "")
        commands = COMMAND.findall(check_value)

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

        for field in ("pass", "fail"):
            for target in _targets(node.get(field, "")):
                if _resolve(graph, target) is None:
                    problems.append(f"nœud « {name} » : « {field}: {target} » ne désigne rien")

        max_value = node.get("max")
        if max_value is not None and not max_value.isdigit():
            problems.append(f"nœud « {name} » : « max: {max_value} » n'est pas un entier")

    for name, stop in stops.items():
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
            if graph["nodes"][name].get("gate") == "auto"
            and COMMAND.search(graph["nodes"][name].get("check", ""))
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
        reachable = _reachable(graph, start)
        for name in sorted(set(nodes) - reachable):
            problems.append(f"nœud « {name} » : inatteignable depuis « {start} »")

    return problems


def blocks(text: str) -> list[str]:
    """Les contenus des blocs ```graph d'un texte Markdown."""
    return BLOCK.findall(text)


def check_text(text: str) -> list[str]:
    """Vérifie tous les blocs ```graph d'un texte ; rend les problèmes numérotés."""
    problems: list[str] = []
    for position, block in enumerate(blocks(text), 1):
        graph, syntax = parse(block)
        name = graph["header"].get("graph", f"bloc {position}")
        for problem in syntax + check(graph):
            problems.append(f"[{name}] {problem}")
    return problems


def check_file(path: Path) -> tuple[int, list[str]]:
    """(nombre de blocs, problèmes) pour un fichier Markdown."""
    text = path.read_text(encoding="utf-8")
    found = blocks(text)
    return len(found), check_text(text)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Vérifie des graphes d'orchestration.")
    parser.add_argument("paths", nargs="+", help="fichiers Markdown contenant un bloc ```graph")
    parser.add_argument("--quiet", action="store_true", help="n'affiche que les problèmes")
    args = parser.parse_args(argv)

    total = 0
    problems: list[str] = []
    for raw in args.paths:
        path = Path(raw)
        if not path.is_file():
            problems.append(f"{path} : fichier absent")
            continue
        count, found = check_file(path)
        total += count
        if count == 0:
            problems.append(f"{path} : aucun bloc ```graph")
        problems.extend(f"{path} : {problem}" for problem in found)

    if problems:
        print("\n".join(problems))
        print(f"\n{len(problems)} problème(s) — {total} bloc(s) vérifié(s)")
        return 1

    if not args.quiet:
        print(f"Graphes conformes — {total} bloc(s) vérifié(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
