#!/usr/bin/env python3
"""Vérifie l'intégrité du kit : structure, frontmatter, chemins, index, pagination.

Le kit n'a aucune dépendance : ce script utilise la bibliothèque standard seule.
Il applique les étapes 6 et 7 de « Ajouter un livre » du README : chaque
référence citée existe, chaque fichier est indexé, et aucune page citée ne sort
des bornes de pagination déclarées par le livre.

Usage :
    python3 scripts/verify-kit.py            # rapport lisible
    python3 scripts/verify-kit.py --quiet    # n'affiche que les problèmes

Code de sortie : 0 si tout passe, 1 sinon.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# Les scripts ne forment pas un paquet : le module partagé vit à côté, et Python
# ne l'ajoute pas au chemin quand le script est chargé par les tests.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kit_layout import (  # noqa: E402
    AGENTS_ROOT,
    COMMANDS_ROOT,
    DOCS_ROOT,
    SKILLS_ROOT,
    TARGETS_ROOT,
)

ROOT = Path(__file__).resolve().parent.parent

# Le kit attendu par le garde-fou. Ces ensembles font autorité pour le contrôle de
# structure ; leur alignement avec le README est vérifié par `TestReadmeContract`.
EXPECTED_SKILLS = {
    "agent-harness",
    "architecture-practice",
    "build-trap",
    "mapping-opportunities",
    "clean-architecture",
    "clean-code",
    "conducting-weekly-customer-interviews",
    "ddd",
    "ddd-deep-modeling",
    "ddd-implementing",
    "ddd-integrating",
    "ddd-strategic",
    "ddd-tactical",
    "defining-core-functional-jobs",
    "enterprise-persistence",
    "framing-outcomes",
    "generating-solutions",
    "impact-mapping",
    "legacy-code",
    "mapping-jobs",
    "mutation-testing",
    "outside-in-tdd",
    "prioritizing-opportunities",
    "refactoring",
    "resilience",
    "scrum",
    "specification-by-example",
    "story-slicing",
    "tdd-by-example",
    "testing-assumptions",
    "use-cases",
    "user-stories",
}

# Skills importés d'un corpus externe (Hamster Skills, MIT). Ils n'ont pas de digest
# dans `docs/agent-kit/` : leur provenance est `UPSTREAM.md`, qui pointe la source web.
# Le kit n'en contient aucun : chaque skill est adossé à un livre paginé. Le contrôle
# reste disponible pour un skill repris tel quel.
IMPORTED_SKILLS: set[str] = set()
EXPECTED_SKILLS = EXPECTED_SKILLS | IMPORTED_SKILLS
EXPECTED_AGENTS = {"code-reviewer", "domain-modeler", "loop-engineer", "tdd-pair", "tdd-worker"}
EXPECTED_COMMANDS = {
    "backlog",
    "discover",
    "graph",
    "impact-map",
    "refine-us",
    "route",
    "setup",
    "start",
    "survey",
    "sync-docs",
    "verify-us",
}
# Dossiers livrés sous `docs/agent-kit/` qui ne sont pas des digests de livre :
# ils n'ont ni `00-index.md` de pagination ni source à déclarer.
DOC_FOLDERS_WITHOUT_BOOK = {"examples", "graphs"}

EXPECTED_BOOKS = {
    "architecture-practice",
    "clean-architecture",
    "clean-code",
    "continuous-discovery",
    "ddd",
    "escaping-the-build-trap",
    "goos",
    "iddd",
    "impact-mapping",
    "jtbd",
    "legacy-code",
    "poeaa",
    "refactoring",
    "resilience",
    "scrum",
    "software-testing",
    "specification-by-example",
    "tdd",
    "use-cases",
    "user-stories",
    "user-story-mapping",
}

# `ddd` est un routeur : il n'a pas de « Référence complète » unique, il renvoie
# vers les skills spécialisés.
ROUTER_SKILLS = {"ddd"}

# En deçà, la description ne porte pas assez de contexte pour déclencher le skill.
MIN_DESCRIPTION_CHARS = 40

# Budgets de contexte. Les descriptions de skills sont annoncées au modèle à chaque
# requête ; un SKILL.md ou un agent est rechargé dans le contexte à chaque usage.
# Les plafonds individuels (CEILINGS) sont un cliquet : une dette connue ne grossit
# pas, et la retirer de la table est le seul moyen de la solder.
MAX_SKILL_DESCRIPTION_CHARS = 200
MAX_SKILL_DESCRIPTIONS_TOTAL_CHARS = 6_500
MAX_SKILL_BYTES = 16_000
SKILL_BYTES_CEILINGS: dict[str, int] = {}
MAX_AGENT_BYTES = 12_000
AGENT_BYTES_CEILINGS = {"tdd-pair": 14_000}
MAX_ROUTING_BYTES = 5_000
ROUTING_DOC = f"{DOCS_ROOT}/routing.md"

# La source est neutre : aucun chemin d'hôte. Les livraisons sont construites
# dans `dist/` par `scripts/build.py`, à partir d'un manifeste par cible.
# L'arborescence est définie une seule fois, dans `kit_layout.py`.

# Sans ces chemins, les contrôles lèveraient une exception au lieu de rapporter.
REQUIRED_PATHS = (
    SKILLS_ROOT,
    AGENTS_ROOT,
    COMMANDS_ROOT,
    DOCS_ROOT,
    f"{DOCS_ROOT}/skills-map.md",
    f"{DOCS_ROOT}/README.md",
    ROUTING_DOC,
    "README.md",
    "LICENSE",
    "LICENSE-docs",
)

# Champs qui n'appartiennent qu'à un hôte : la source canonique ne doit en porter aucun,
# sinon la projection d'une cible devient une réécriture.
HOST_FIELDS = ("permission", "permissions", "tools", "prompt", "system", "disabled", "subtask", "subagent")
VALID_ACCESS = {"read-only"}
VALID_ISOLATION = {"child"}

# Dossiers que le projet crée à l'exécution (sorties de commandes) : ils n'existent pas dans le kit.
PROJECT_OUTPUTS = ("docs/us/", "docs/architecture/", "docs/discovery/")

MARKDOWN_FILE = re.compile(r"\b\d{2}-[a-z0-9-]+\.md\b")
DOC_PATH_IN_BACKTICKS = re.compile(r"`(docs/[^`\s]+)`")
BARE_DOC_REF = re.compile(r"(?<![\w/`])(\d{2}-[a-z0-9-]+\.md)")
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
DECLARED_PAGES = re.compile(r"\*{0,2}(\d+) pages\*{0,2}|\((\d+) pages\)")
CITATION = re.compile(r"p\.\s*(\d+)(?:\s*[-–]\s*(\d+))?")
SKILL_TOKEN = re.compile(
    r"`(agent-harness|ddd(?:-[a-z-]+)?|clean-code|clean-architecture|architecture-practice|tdd-by-example|"
    r"outside-in-tdd|refactoring|legacy-code|resilience|user-stories|use-cases|enterprise-persistence|"
    r"framing-outcomes|impact-mapping|mutation-testing|build-trap|specification-by-example|code-reviewer|domain-modeler|loop-engineer|tdd-pair)`"
)
README_AGENTS = ("## The agents", "## Les agents")
README_PROVENANCE = "## Provenance des textes"
README_TARGETS = "## Cibles et build"
# Section optionnelle du README, présente seulement si le kit contient un skill importé.
README_IMPORTED = "## Skills importés"
MAP_OWNERS = "## Qui possède quoi"
ANY_BACKTICKED = re.compile(r"`([a-z][a-z0-9*-]*)`")


class Report:
    def __init__(self, quiet: bool = False) -> None:
        self.quiet = quiet
        self.failures: list[str] = []

    def check(self, name: str, problems: list[str], detail: str = "") -> None:
        if problems:
            self.failures.extend(problems)
            if not self.quiet:
                print(f"  FAIL  {name}{' — ' + detail if detail else ''}")
        elif not self.quiet:
            print(f"  ok    {name}{' — ' + detail if detail else ''}")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def frontmatter(path: Path) -> dict[str, str] | None:
    """Lit un frontmatter YAML plat (clé: valeur), sans dépendance externe."""
    text = read(path)
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    block, body = text[4:end], text[end + 5 :]
    values: dict[str, str] = {}
    for line in block.splitlines():
        if not line.strip() or line.startswith((" ", "\t", "#")):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            return None
        values[key.strip()] = value.strip().strip("'\"")
    return values


def check_budgets(r: Report, root: Path) -> None:
    """Le coût en contexte est une propriété du kit : il a un plafond observable."""
    problems: list[str] = []
    total = 0

    for skill in sorted(EXPECTED_SKILLS):
        path = root / SKILLS_ROOT / skill / "SKILL.md"
        if not path.is_file():
            continue
        meta = frontmatter(path) or {}
        length = len(meta.get("description", ""))
        total += length
        if length > MAX_SKILL_DESCRIPTION_CHARS:
            problems.append(
                f"[budget] {path.relative_to(root)} : description de {length} caractères "
                f"(plafond {MAX_SKILL_DESCRIPTION_CHARS}) ; les renvois vont dans la carte des skills"
            )
        size = len(path.read_bytes())
        ceiling = SKILL_BYTES_CEILINGS.get(skill, MAX_SKILL_BYTES)
        if size > ceiling:
            problems.append(
                f"[budget] {path.relative_to(root)} : {size} octets (plafond {ceiling}) ; "
                f"déplacer le détail vers la documentation du livre"
            )

    if total > MAX_SKILL_DESCRIPTIONS_TOTAL_CHARS:
        problems.append(
            f"[budget] descriptions de skills : {total} caractères au total "
            f"(plafond {MAX_SKILL_DESCRIPTIONS_TOTAL_CHARS}), annoncés à chaque requête"
        )

    for agent in sorted(EXPECTED_AGENTS):
        path = root / AGENTS_ROOT / f"{agent}.md"
        if not path.is_file():
            continue
        size = len(path.read_bytes())
        ceiling = AGENT_BYTES_CEILINGS.get(agent, MAX_AGENT_BYTES)
        if size > ceiling:
            problems.append(
                f"[budget] {path.relative_to(root)} : {size} octets (plafond {ceiling}) ; "
                f"le corps d'un agent est renvoyé à chaque tour"
            )

    routing = root / ROUTING_DOC
    if routing.is_file():
        text = read(routing)
        size = len(text.encode("utf-8"))
        if size > MAX_ROUTING_BYTES:
            problems.append(f"[budget] {ROUTING_DOC} : {size} octets (plafond {MAX_ROUTING_BYTES})")
        named = set(ANY_BACKTICKED.findall(text))
        for label, expected in (
            ("skill", EXPECTED_SKILLS),
            ("agent", EXPECTED_AGENTS),
            ("commande", {f"/{c}" for c in EXPECTED_COMMANDS}),
        ):
            for name in sorted(expected):
                if name not in named and f"`{name}`" not in text:
                    problems.append(f"[routage] {ROUTING_DOC} : {label} « {name} » absent")

    r.check("budgets", problems, f"{total} caractères de descriptions de skills")


def check_structure(r: Report, root: Path) -> None:
    problems: list[str] = []
    skills = {p.name for p in (root / SKILLS_ROOT).iterdir() if p.is_dir()}
    agents = {p.stem for p in (root / AGENTS_ROOT).glob("*.md")}
    commands = {p.stem for p in (root / COMMANDS_ROOT).glob("*.md")}
    books = {
        p.name
        for p in (root / DOCS_ROOT).iterdir()
        if p.is_dir() and p.name not in DOC_FOLDERS_WITHOUT_BOOK
    }

    for label, found, expected in (
        ("skill", skills, EXPECTED_SKILLS),
        ("agent", agents, EXPECTED_AGENTS),
        ("commande", commands, EXPECTED_COMMANDS),
        ("livre", books, EXPECTED_BOOKS),
    ):
        for missing in sorted(expected - found):
            problems.append(f"[structure] {label} attendu mais absent : {missing}")
        for extra in sorted(found - expected):
            problems.append(f"[structure] {label} présent mais non prévu : {extra}")

    for skill in sorted(skills & EXPECTED_SKILLS):
        if not (root / SKILLS_ROOT / skill / "SKILL.md").is_file():
            problems.append(f"[structure] {SKILLS_ROOT}/{skill}/SKILL.md manquant")

    for skill in sorted(skills & IMPORTED_SKILLS):
        if not (root / SKILLS_ROOT / skill / "UPSTREAM.md").is_file():
            problems.append(
                f"[structure] {SKILLS_ROOT}/{skill}/UPSTREAM.md manquant "
                f"(provenance obligatoire pour un skill importé)"
            )

    for book in sorted(books & EXPECTED_BOOKS):
        index = root / DOCS_ROOT / book / "00-index.md"
        if not index.is_file():
            problems.append(f"[structure] {DOCS_ROOT}/{book}/00-index.md manquant")

    r.check(
        "structure",
        problems,
        f"{len(skills)} skills, {len(agents)} agents, {len(commands)} commandes, {len(books)} livres",
    )


def _frontmatter_of(path: Path, root: Path, problems: list[str]) -> dict[str, str] | None:
    """Le frontmatter d'un fichier attendu ; son absence est signalée une fois."""
    if not path.is_file():
        return None
    meta = frontmatter(path)
    if meta is None:
        problems.append(
            f"[frontmatter] {path.relative_to(root)} : frontmatter absent ou non fermé"
        )
    return meta


def check_frontmatter(r: Report, root: Path) -> None:
    problems: list[str] = []

    def reject_host_fields(path: Path, meta: dict[str, str]) -> None:
        """La source est neutre : un champ d'hôte trahit une fuite de cible."""
        for field in HOST_FIELDS:
            if field in meta:
                problems.append(
                    f"[frontmatter] {path.relative_to(root)} : champ d'hôte « {field} » "
                    f"dans la source canonique"
                )

    def load(path: Path) -> dict[str, str] | None:
        meta = _frontmatter_of(path, root, problems)
        if meta is not None:
            reject_host_fields(path, meta)
        return meta

    def check_description(path: Path, meta: dict[str, str], suffix: str = "") -> None:
        if len(meta.get("description", "")) < MIN_DESCRIPTION_CHARS:
            problems.append(
                f"[frontmatter] {path.relative_to(root)} : description absente ou trop courte{suffix}"
            )

    for skill in sorted(EXPECTED_SKILLS):
        path = root / SKILLS_ROOT / skill / "SKILL.md"
        meta = load(path)
        if meta is None:
            continue
        if meta.get("name") != skill:
            problems.append(
                f"[frontmatter] {path.relative_to(root)} : name « {meta.get('name')} » != dossier « {skill} »"
            )
        check_description(path, meta, " pour déclencher le skill")

    for agent in sorted(EXPECTED_AGENTS):
        path = root / AGENTS_ROOT / f"{agent}.md"
        meta = load(path)
        if meta is None:
            continue
        if meta.get("mode") not in {"primary", "subagent", "all"}:
            problems.append(
                f"[frontmatter] {path.relative_to(root)} : mode « {meta.get('mode')} » invalide"
            )
        access = meta.get("access")
        if access is not None and access not in VALID_ACCESS:
            problems.append(
                f"[frontmatter] {path.relative_to(root)} : access « {access} » inconnu"
            )
        check_description(path, meta)

    for command in sorted(EXPECTED_COMMANDS):
        path = root / COMMANDS_ROOT / f"{command}.md"
        meta = load(path)
        if meta is None:
            continue
        agent = meta.get("agent")
        if agent is not None and agent not in EXPECTED_AGENTS:
            problems.append(
                f"[frontmatter] {path.relative_to(root)} : agent « {agent} » inconnu"
            )
        isolation = meta.get("isolation")
        if isolation is not None and isolation not in VALID_ISOLATION:
            problems.append(
                f"[frontmatter] {path.relative_to(root)} : isolation « {isolation} » inconnue"
            )
        check_description(path, meta)

    r.check("frontmatter", problems, f"{len(EXPECTED_SKILLS)} skills, {len(EXPECTED_AGENTS)} agents")


def _is_external(target: str) -> bool:
    """Une cible qui ne désigne pas un chemin local : URL, ancre, placeholder."""
    return target.startswith(("http://", "https://", "mailto:", "#")) or any(
        char in target for char in "<>…"
    )


def _check_targets(
    base: Path, targets: list[str], where: Path, root: Path, problems: list[str]
) -> int:
    """Vérifie des cibles de lien ; retourne le nombre de chemins qui résolvent."""
    resolved = 0
    for target in targets:
        if _is_external(target):
            continue
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        if (base / clean).resolve().exists():
            resolved += 1
        else:
            problems.append(
                f"[référence] {where.relative_to(root)} : « {target} » ne résout pas"
            )
    return resolved


def source_files(root: Path) -> list[Path]:
    """Tous les artefacts canoniques en Markdown : skills, agents, commandes."""
    return sorted(
        path
        for folder in (SKILLS_ROOT, AGENTS_ROOT, COMMANDS_ROOT)
        for path in (root / folder).rglob("*.md")
    )


def check_doc_references(r: Report, root: Path) -> None:
    problems: list[str] = []
    resolved = 0

    files = source_files(root) + [
        root / "README.md",
        root / DOCS_ROOT / "README.md",
    ]
    files = [path for path in files if path.is_file()]

    for path in files:
        text = read(path)
        kit_paths = [
            target
            for target in DOC_PATH_IN_BACKTICKS.findall(text)
            if not target.startswith(PROJECT_OUTPUTS)
        ]
        resolved += _check_targets(root, kit_paths, path, root, problems)
        resolved += _check_targets(
            path.parent, MARKDOWN_LINK.findall(text), path, root, problems
        )

    for path in sorted((root / DOCS_ROOT).rglob("*.md")):
        # Ces deux fichiers sont déjà lus ci-dessus : les relire doublerait
        # chaque lien cassé dans le rapport.
        if path in {root / DOCS_ROOT / "skills-map.md", root / DOCS_ROOT / "README.md"}:
            continue
        text = read(path)
        resolved += _check_targets(
            path.parent, MARKDOWN_LINK.findall(text), path, root, problems
        )
        resolved += _check_targets(
            path.parent,
            [target for target in BARE_DOC_REF.findall(text) if target != path.name],
            path,
            root,
            problems,
        )

    r.check("références", problems, f"{resolved} chemins résolus")


def check_indexes(r: Report, root: Path) -> None:
    problems: list[str] = []
    indexed = 0

    for book in sorted(EXPECTED_BOOKS):
        folder = root / DOCS_ROOT / book
        index = folder / "00-index.md"
        if not index.is_file():
            continue
        listing = set(MARKDOWN_FILE.findall(read(index)))
        actual = {p.name for p in folder.glob("*.md") if p.name != "00-index.md"}

        for missing in sorted(listing - actual):
            problems.append(f"[index] {DOCS_ROOT}/{book}/00-index.md cite un fichier absent : {missing}")
        for forgotten in sorted(actual - listing):
            problems.append(f"[index] {DOCS_ROOT}/{book}/00-index.md n'indexe pas : {forgotten}")
        indexed += len(listing & actual)

    r.check("index", problems, f"{indexed} fichiers documentés indexés")


def check_pagination(r: Report, root: Path) -> int:
    problems: list[str] = []
    total = 0

    for book in sorted(EXPECTED_BOOKS):
        folder = root / DOCS_ROOT / book
        index = folder / "00-index.md"
        if not index.is_file():
            continue
        source_line = next(
            (line for line in read(index).splitlines() if line.startswith("**Source**")), ""
        )
        declared = None
        for first, second in DECLARED_PAGES.findall(source_line):
            declared = int(first or second)
            break
        if declared is None:
            problems.append(f"[pagination] {DOCS_ROOT}/{book}/00-index.md : nombre de pages du PDF introuvable")
            continue

        for path in sorted(folder.glob("*.md")):
            for start, end in CITATION.findall(read(path)):
                page = int(end or start)
                total += 1
                if page > declared:
                    problems.append(
                        f"[pagination] {path.relative_to(root)} : p. {page} > {declared} pages déclarées"
                    )

    r.check("pagination", problems, f"{total} citations dans les bornes déclarées")
    return total


def check_delegations(r: Report, root: Path) -> None:
    problems: list[str] = []
    known = EXPECTED_SKILLS | EXPECTED_AGENTS
    mentions = 0

    for path in source_files(root) + [root / DOCS_ROOT / "skills-map.md"]:
        for token in SKILL_TOKEN.findall(read(path)):
            mentions += 1
            if token not in known:
                problems.append(
                    f"[délégation] {path.relative_to(root)} : « {token} » n'existe pas dans le kit"
                )

    for skill in sorted(EXPECTED_SKILLS - ROUTER_SKILLS - IMPORTED_SKILLS):
        path = root / SKILLS_ROOT / skill / "SKILL.md"
        if path.is_file() and "Référence complète" not in read(path) and "Full reference" not in read(path):
            problems.append(
                f"[délégation] {path.relative_to(root)} : pas de ligne « Référence complète » vers les docs"
            )

    r.check("délégations", problems, f"{mentions} renvois entre skills et agents")


def check_imported(r: Report, root: Path) -> None:
    """Un skill importé déclare sa source et ne prétend pas être un digest du kit."""
    problems: list[str] = []
    upstream_marker = "github.com/gethamster/skills"

    for skill in sorted(IMPORTED_SKILLS):
        path = root / SKILLS_ROOT / skill / "SKILL.md"
        if not path.is_file():
            continue
        text = read(path)
        if "UPSTREAM.md" not in text:
            problems.append(
                f"[import] {path.relative_to(root)} : ne renvoie pas à UPSTREAM.md"
            )
        if upstream_marker not in text:
            problems.append(
                f"[import] {path.relative_to(root)} : ne nomme pas la source amont"
            )
        upstream = path.with_name("UPSTREAM.md")
        if upstream.is_file() and upstream_marker not in read(upstream):
            problems.append(
                f"[import] {upstream.relative_to(root)} : ne nomme pas la source amont"
            )

    r.check("imports", problems, f"{len(IMPORTED_SKILLS)} skills importés tracés")


def readme_targets(text: str) -> set[str] | None:
    """Les cibles que le README déclare sous « Cibles et build », ou None si la section manque."""
    lines = text.splitlines()
    if README_TARGETS not in lines:
        return None
    section = []
    for line in lines[lines.index(README_TARGETS) + 1 :]:
        if line.startswith("## "):
            break
        section.append(line)

    names: set[str] = set()
    for line in section:
        if not line.startswith("|") or "---" in line:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        match = re.fullmatch(r"`([a-z0-9-]+)`", cells[0]) if cells else None
        if match:
            names.add(match.group(1))
    return names


def check_targets(r: Report, root: Path) -> None:
    """Chaque cible déclare où atterrissent les artefacts et quels champs elle lit."""
    problems: list[str] = []
    folder = root / TARGETS_ROOT
    manifests = sorted(folder.glob("*.json")) if folder.is_dir() else []

    if not manifests:
        problems.append(f"[cibles] aucun manifeste dans {TARGETS_ROOT}/")

    names: set[str] = set()

    for path in manifests:
        where = path.relative_to(root)
        try:
            data = json.loads(read(path))
        except json.JSONDecodeError as error:
            problems.append(f"[cibles] {where} : JSON invalide ({error})")
            continue
        if not isinstance(data, dict):
            problems.append(f"[cibles] {where} : un manifeste est un objet JSON")
            continue
        for key in ("name", "paths", "frontmatter"):
            if key not in data:
                problems.append(f"[cibles] {where} : clé « {key} » absente")
        paths = data.get("paths", {})
        frontmatter = data.get("frontmatter", {})
        for kind in ("skills", "agents", "commands"):
            if kind not in paths:
                problems.append(f"[cibles] {where} : chemin « {kind} » absent")
            elif "{name}" not in paths[kind]:
                problems.append(f"[cibles] {where} : le chemin « {kind} » doit contenir {{name}}")
            if kind not in frontmatter:
                problems.append(f"[cibles] {where} : frontmatter « {kind} » absent")
        if "docs" not in paths:
            problems.append(f"[cibles] {where} : chemin « docs » absent")
        if "capabilities" in data:
            capabilities = data.get("capabilities")
            if not isinstance(capabilities, dict):
                problems.append(
                    f"[cibles] {where} : « capabilities » doit être un objet JSON"
                )
            else:
                for capability, agent in capabilities.items():
                    if not isinstance(capability, str) or not capability:
                        problems.append(
                            f"[cibles] {where} : capacité invalide dans « capabilities »"
                        )
                    if agent is not None and not isinstance(agent, str):
                        problems.append(
                            f"[cibles] {where} : « capabilities.{capability} » "
                            "doit nommer un agent ou valoir null"
                        )

        name = data.get("name")
        if isinstance(name, str) and name:
            names.add(name)

    readme = root / "README.md"
    declared = readme_targets(read(readme)) if readme.is_file() else None
    if declared is not None:
        for missing in sorted(names - declared):
            problems.append(
                f"[cibles] README.md : cible « {missing} » absente du tableau « Cibles et build »"
            )
        for extra in sorted(declared - names):
            problems.append(
                f"[cibles] README.md : cible « {extra} » déclarée sans manifeste dans {TARGETS_ROOT}/"
            )

    detail = f"{len(manifests)} manifeste(s) d'hôte"
    if declared is not None:
        detail += f", {len(declared)} déclarée(s) au README"
    r.check("cibles", problems, detail)


def readme_agent_skills(text: str) -> dict[str, set[str]]:
    """Pour chaque agent, les skills que le tableau « Les agents » du README déclare."""
    lines = text.splitlines()
    headings = [heading for heading in README_AGENTS if heading in lines]
    if not headings:
        return {}
    start = lines.index(headings[0]) + 1
    section = []
    for line in lines[start:]:
        if line.startswith("## "):
            break
        section.append(line)

    declared: dict[str, set[str]] = {}
    for line in section:
        if not line.startswith("|") or "---" in line:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        agent = ANY_BACKTICKED.findall(cells[0])
        if not agent:
            continue
        skills: set[str] = set()
        for token in ANY_BACKTICKED.findall(cells[3]):
            if token.endswith("*"):
                skills |= {skill for skill in EXPECTED_SKILLS if skill.startswith(token[:-1])}
            else:
                skills.add(token)
        declared[agent[0]] = skills
    return declared


def without_section(text: str, *titles: str) -> str:
    """Le texte sans les sections `##` nommées ; les délégations ne comptent pas comme chargements."""
    skipped = {title.strip() for title in titles}
    kept: list[str] = []
    skipping = False
    for line in text.splitlines():
        if line.startswith("## "):
            skipping = line.strip() in skipped
        if not skipping:
            kept.append(line)
    return "\n".join(kept)


def check_graphs(r: Report, root: Path) -> None:
    """Les blocs ```graph livrés par le kit restent conformes au format du harnais."""
    problems: list[str] = []
    total = 0
    try:
        import graph_check
    except ImportError:  # pragma: no cover — le vérificateur vit à côté
        problems.append("[graphes] graph_check.py introuvable")
    else:
        registry_paths = graph_check.default_graph_paths(root)
        registry, registry_problems = graph_check.load_registry(registry_paths)
        problems.extend(f"[graphes] {problem}" for problem in registry_problems)
        total = len(registry)
        known = {path.resolve() for path in registry_paths}
        paths = source_files(root) + [
            root / "README.md",
            *sorted((root / DOCS_ROOT).rglob("*.md")),
        ]
        for path in dict.fromkeys(paths):
            if not path.is_file() or path.resolve() in known:
                continue
            count, found = graph_check.check_file(path, registry)
            total += count
            problems.extend(
                f"[graphes] {path.relative_to(root)} : {problem}" for problem in found
            )
    r.check("graphes", problems, f"{total} bloc(s) graph conforme(s)")


def check_agent_skills(r: Report, root: Path) -> None:
    """Un agent ne charge que des skills que le README déclare pour lui."""
    problems: list[str] = []
    readme = root / "README.md"
    declared = readme_agent_skills(read(readme)) if readme.is_file() else {}
    loaded_total = 0

    for agent in sorted(EXPECTED_AGENTS):
        path = root / AGENTS_ROOT / f"{agent}.md"
        if not path.is_file():
            continue
        body = without_section(read(path), "## Passage de relais", "## Handoff")
        loaded = {token for token in ANY_BACKTICKED.findall(body) if token in EXPECTED_SKILLS}
        loaded_total += len(loaded)
        for skill in sorted(loaded - declared.get(agent, set())):
            problems.append(
                f"[agents] {path.relative_to(root)} charge « {skill} » "
                f"mais le README ne le déclare pas dans « Les agents »"
            )

    r.check("agents", problems, f"{loaded_total} skills chargés par les agents, tous déclarés")


def section_after(lines: list[str], title: str) -> list[str] | None:
    """Les lignes d'une section `##`, ou None si le titre est absent."""
    if title not in lines:
        return None
    section: list[str] = []
    for line in lines[lines.index(title) + 1 :]:
        if line.startswith("## "):
            break
        section.append(line)
    return section


def check_skills_map(r: Report, root: Path) -> None:
    """Chaque skill attendu possède sa ligne dans la carte, et chaque agent aussi."""
    problems: list[str] = []
    path = root / DOCS_ROOT / "skills-map.md"
    text = read(path) if path.is_file() else ""
    section = section_after(text.splitlines(), MAP_OWNERS)
    if section is not None:
        listed = {
            token
            for line in section
            if line.startswith("|")
            for token in [line.strip("|").split("|")[0].strip().strip("`")]
            if token in EXPECTED_SKILLS
        }
        for missing in sorted(EXPECTED_SKILLS - listed):
            problems.append(
                f"[carte] {DOCS_ROOT}/skills-map.md : « {missing} » absent de « Qui possède quoi »"
            )

    agents_section = section_after(text.splitlines(), "## Agents fournis")
    if agents_section is not None:
        listed_agents = {
            token
            for line in agents_section
            if line.startswith("|")
            for token in [line.strip("|").split("|")[0].strip().strip("`")]
            if token in EXPECTED_AGENTS
        }
        for missing in sorted(EXPECTED_AGENTS - listed_agents):
            problems.append(
                f"[carte] {DOCS_ROOT}/skills-map.md : « {missing} » absent de « Agents fournis »"
            )

    r.check(
        "carte",
        problems,
        f"{len(EXPECTED_SKILLS)} skills et {len(EXPECTED_AGENTS)} agents déclarés comme propriétaires",
    )


def check_licence(r: Report, root: Path) -> None:
    """Le kit dit sous quelles licences il se réutilise, et ce qu'il exclut."""
    problems: list[str] = []
    mit = read(root / "LICENSE") if (root / "LICENSE").is_file() else ""
    docs = read(root / "LICENSE-docs") if (root / "LICENSE-docs").is_file() else ""

    if "MIT License" not in mit:
        problems.append("[licence] LICENSE : texte MIT introuvable")
    if "CC BY-SA 4.0" not in docs:
        problems.append("[licence] LICENSE-docs : CC BY-SA 4.0 absente")
    if "digest" not in docs.lower():
        problems.append("[licence] LICENSE-docs : les digests ne sont pas exclus")

    r.check(
        "licence",
        problems,
        "MIT pour le code, CC BY-SA 4.0 pour les textes, digests exclus",
    )


def check_provenance(r: Report, root: Path) -> None:
    """Le README déclare une source par livre du kit."""
    problems: list[str] = []
    readme = root / "README.md"
    section = section_after(read(readme).splitlines(), README_PROVENANCE) if readme.is_file() else None
    if section is not None:
        rows = [
            line
            for line in section
            if line.startswith("|") and "---" not in line and not line.startswith("| Livre")
        ]
        if len(rows) != len(EXPECTED_BOOKS):
            problems.append(
                f"[provenance] README.md : {len(rows)} source(s) déclarée(s) "
                f"pour {len(EXPECTED_BOOKS)} livres"
            )
    r.check("provenance", problems, f"{len(EXPECTED_BOOKS)} sources déclarées")


def missing_required_paths(root: Path) -> list[str]:
    """Les artefacts racine absents, sans leurs descendants déjà couverts."""
    missing = [path for path in REQUIRED_PATHS if not (root / path).exists()]
    return [
        path
        for path in missing
        if not any(other != path and path.startswith(other + "/") for other in missing)
    ]


def run(root: Path = ROOT, quiet: bool = False) -> int:
    report = Report(quiet=quiet)
    if not quiet:
        print(f"verify-kit — {root}\n")

    missing = missing_required_paths(root)
    total = 0
    if missing:
        report.check("structure", [f"[structure] {path} absent" for path in missing], "kit incomplet")
    else:
        check_structure(report, root)
        check_frontmatter(report, root)
        check_budgets(report, root)
        total = check_pagination(report, root)
        check_doc_references(report, root)
        check_indexes(report, root)
        check_delegations(report, root)
        check_imported(report, root)
        check_targets(report, root)
        check_graphs(report, root)
        check_agent_skills(report, root)
        check_skills_map(report, root)
        check_licence(report, root)
        check_provenance(report, root)

    lines = sum(len(read(p).splitlines()) for p in sorted((root / DOCS_ROOT).rglob("*.md")))
    lines += sum(len(read(p).splitlines()) for p in source_files(root))

    if report.failures:
        print("\nProblèmes :")
        for failure in report.failures:
            print(f"  - {failure}")
        print(f"\n{len(report.failures)} problème(s) — {total} citations, {lines} lignes vérifiées")
        return 1

    if not quiet:
        print(f"\nTout passe — {total} citations, {lines} lignes vérifiées")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Vérifie l'intégrité du kit.")
    parser.add_argument("--quiet", action="store_true", help="n'affiche que les problèmes")
    args = parser.parse_args()
    return run(quiet=args.quiet)


if __name__ == "__main__":
    sys.exit(main())
