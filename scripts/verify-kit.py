#!/usr/bin/env python3
"""Verify kit integrity: structure, frontmatter, paths, index, pagination.

The kit has no dependencies: this script uses the standard library only.
It applies steps 6 and 7 of "Adding a book" in the README: every cited
reference exists, every file is indexed, and no cited page falls outside
the pagination bounds declared by the book.

Usage:
    python3 scripts/verify-kit.py            # readable report
    python3 scripts/verify-kit.py --quiet    # only shows problems

Exit code: 0 if everything passes, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# Scripts are not a package: the shared module lives alongside, and Python
# does not add it to the path when the script is loaded by the tests.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kit_layout import (  # noqa: E402
    AGENTS_ROOT,
    COMMANDS_ROOT,
    DOCS_ROOT,
    SKILLS_ROOT,
    TARGETS_ROOT,
)

ROOT = Path(__file__).resolve().parent.parent

# The kit expected by the guardrail. These sets are authoritative for the
# structure check; their alignment with the README is verified by `TestReadmeContract`.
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

# Skills imported from an external corpus (Hamster Skills, MIT). They have no
# digest in `docs/agent-kit/`: their provenance is `UPSTREAM.md`, which points
# to the web source. The kit contains none: every skill is backed by a paginated
# book. The check remains available for a skill taken over as is.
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
# Folders delivered under `docs/agent-kit/` that are not book digests:
# they have neither a pagination `00-index.md` nor a source to declare.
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

# `ddd` is a router: it has no single "Full reference" line; it points
# to specialized skills.
ROUTER_SKILLS = {"ddd"}

# Below this threshold, the description does not carry enough context to trigger the skill.
MIN_DESCRIPTION_CHARS = 40

# Context budgets. Skill descriptions are announced to the model on every
# request; a SKILL.md or an agent is reloaded into context on every use.
# Individual ceilings (CEILINGS) are a ratchet: a known debt does not grow,
# and removing it from the table is the only way to pay it off.
MAX_SKILL_DESCRIPTION_CHARS = 200
MAX_SKILL_DESCRIPTIONS_TOTAL_CHARS = 6_500
MAX_SKILL_BYTES = 16_000
SKILL_BYTES_CEILINGS: dict[str, int] = {}
MAX_AGENT_BYTES = 12_000
AGENT_BYTES_CEILINGS = {"tdd-pair": 14_000}
MAX_ROUTING_BYTES = 5_000
ROUTING_DOC = f"{DOCS_ROOT}/routing.md"

# The source is neutral: no host paths. Deliveries are built in `dist/`
# by `scripts/build.py`, from one manifest per target.
# The tree is defined once, in `kit_layout.py`.

# Without these paths, the checks would raise an exception instead of reporting.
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

# Fields that belong only to a host: the canonical source must carry none of them,
# otherwise projecting a target becomes a rewrite.
HOST_FIELDS = ("permission", "permissions", "tools", "prompt", "system", "disabled", "subtask", "subagent")
VALID_ACCESS = {"read-only"}
VALID_ISOLATION = {"child"}

# Folders the project creates at runtime (command outputs): they do not exist in the kit.
PROJECT_OUTPUTS = ("docs/us/", "docs/architecture/", "docs/discovery/")

MARKDOWN_FILE = re.compile(r"\b\d{2}-[a-z0-9-]+\.md\b")
DOC_PATH_IN_BACKTICKS = re.compile(r"`(docs/[^`\s]+)`")
BARE_DOC_REF = re.compile(r"(?<![\w/`])(\d{2}-[a-z0-9-]+\.md)")
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
DECLARED_PAGES = re.compile(r"\*{0,2}(\d+)[ -]pages?\*{0,2}|\((\d+) pages\)")
CITATION = re.compile(r"p\.\s*(\d+)(?:\s*[-–]\s*(\d+))?")
SKILL_TOKEN = re.compile(
    r"`(agent-harness|ddd(?:-[a-z-]+)?|clean-code|clean-architecture|architecture-practice|tdd-by-example|"
    r"outside-in-tdd|refactoring|legacy-code|resilience|user-stories|use-cases|enterprise-persistence|"
    r"framing-outcomes|impact-mapping|mutation-testing|build-trap|specification-by-example|code-reviewer|domain-modeler|loop-engineer|tdd-pair)`"
)
README_AGENTS = ("## The agents", "## Les agents")
README_PROVENANCE = ("## Text provenance", "## Provenance des textes")
README_TARGETS = ("## Targets and build", "## Cibles et build")
# Optional README section, present only if the kit contains an imported skill.
README_IMPORTED = ("## Imported skills",)
MAP_OWNERS = ("## Who owns what",)
MAP_AGENTS = ("## Provided agents", "## Agents fournis", "## Agents provided", "## The agents provided")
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
    """Read a flat YAML frontmatter (key: value), without external dependencies."""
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
    """Context cost is a property of the kit: it has an observable cap."""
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
                f"[budget] {path.relative_to(root)}: description is {length} characters "
                f"(cap {MAX_SKILL_DESCRIPTION_CHARS}); references belong in the skills map"
            )
        size = len(path.read_bytes())
        ceiling = SKILL_BYTES_CEILINGS.get(skill, MAX_SKILL_BYTES)
        if size > ceiling:
            problems.append(
                f"[budget] {path.relative_to(root)}: {size} bytes (cap {ceiling}); "
                f"move details to the book documentation"
            )

    if total > MAX_SKILL_DESCRIPTIONS_TOTAL_CHARS:
        problems.append(
            f"[budget] skill descriptions: {total} characters total "
            f"(cap {MAX_SKILL_DESCRIPTIONS_TOTAL_CHARS}), announced on every request"
        )

    for agent in sorted(EXPECTED_AGENTS):
        path = root / AGENTS_ROOT / f"{agent}.md"
        if not path.is_file():
            continue
        size = len(path.read_bytes())
        ceiling = AGENT_BYTES_CEILINGS.get(agent, MAX_AGENT_BYTES)
        if size > ceiling:
            problems.append(
                f"[budget] {path.relative_to(root)}: {size} bytes (cap {ceiling}); "
                f"an agent's body is resent on every turn"
            )

    routing = root / ROUTING_DOC
    if routing.is_file():
        text = read(routing)
        size = len(text.encode("utf-8"))
        if size > MAX_ROUTING_BYTES:
            problems.append(f"[budget] {ROUTING_DOC}: {size} bytes (cap {MAX_ROUTING_BYTES})")
        named = set(ANY_BACKTICKED.findall(text))
        for label, expected in (
            ("skill", EXPECTED_SKILLS),
            ("agent", EXPECTED_AGENTS),
            ("command", {f"/{c}" for c in EXPECTED_COMMANDS}),
        ):
            for name in sorted(expected):
                if name not in named and f"`{name}`" not in text:
                    problems.append(f"[routing] {ROUTING_DOC}: {label} \"{name}\" missing")

    r.check("budgets", problems, f"{total} characters of skill descriptions")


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
        ("command", commands, EXPECTED_COMMANDS),
        ("book", books, EXPECTED_BOOKS),
    ):
        for missing in sorted(expected - found):
            problems.append(f"[structure] expected {label} missing: {missing}")
        for extra in sorted(found - expected):
            problems.append(f"[structure] unexpected {label} present: {extra}")

    for skill in sorted(skills & EXPECTED_SKILLS):
        if not (root / SKILLS_ROOT / skill / "SKILL.md").is_file():
            problems.append(f"[structure] {SKILLS_ROOT}/{skill}/SKILL.md missing")

    for skill in sorted(skills & IMPORTED_SKILLS):
        if not (root / SKILLS_ROOT / skill / "UPSTREAM.md").is_file():
            problems.append(
                f"[structure] {SKILLS_ROOT}/{skill}/UPSTREAM.md missing "
                f"(provenance mandatory for an imported skill)"
            )

    for book in sorted(books & EXPECTED_BOOKS):
        index = root / DOCS_ROOT / book / "00-index.md"
        if not index.is_file():
            problems.append(f"[structure] {DOCS_ROOT}/{book}/00-index.md missing")

    r.check(
        "structure",
        problems,
        f"{len(skills)} skills, {len(agents)} agents, {len(commands)} commands, {len(books)} books",
    )


def _frontmatter_of(path: Path, root: Path, problems: list[str]) -> dict[str, str] | None:
    """The frontmatter of an expected file; its absence is reported once."""
    if not path.is_file():
        return None
    meta = frontmatter(path)
    if meta is None:
        problems.append(
            f"[frontmatter] {path.relative_to(root)}: frontmatter missing or unclosed"
        )
    return meta


def check_frontmatter(r: Report, root: Path) -> None:
    problems: list[str] = []

    def reject_host_fields(path: Path, meta: dict[str, str]) -> None:
        """The source is neutral: a host field reveals a target leak."""
        for field in HOST_FIELDS:
            if field in meta:
                problems.append(
                    f"[frontmatter] {path.relative_to(root)}: host field \"{field}\" "
                    f"in the canonical source"
                )

    def load(path: Path) -> dict[str, str] | None:
        meta = _frontmatter_of(path, root, problems)
        if meta is not None:
            reject_host_fields(path, meta)
        return meta

    def check_description(path: Path, meta: dict[str, str], suffix: str = "") -> None:
        if len(meta.get("description", "")) < MIN_DESCRIPTION_CHARS:
            problems.append(
                f"[frontmatter] {path.relative_to(root)}: description missing or too short{suffix}"
            )

    for skill in sorted(EXPECTED_SKILLS):
        path = root / SKILLS_ROOT / skill / "SKILL.md"
        meta = load(path)
        if meta is None:
            continue
        if meta.get("name") != skill:
            problems.append(
                f"[frontmatter] {path.relative_to(root)}: name \"{meta.get('name')}\" != folder \"{skill}\""
            )
        check_description(path, meta, " to trigger the skill")

    for agent in sorted(EXPECTED_AGENTS):
        path = root / AGENTS_ROOT / f"{agent}.md"
        meta = load(path)
        if meta is None:
            continue
        if meta.get("mode") not in {"primary", "subagent", "all"}:
            problems.append(
                f"[frontmatter] {path.relative_to(root)}: invalid mode \"{meta.get('mode')}\""
            )
        access = meta.get("access")
        if access is not None and access not in VALID_ACCESS:
            problems.append(
                f"[frontmatter] {path.relative_to(root)}: unknown access \"{access}\""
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
                f"[frontmatter] {path.relative_to(root)}: unknown agent \"{agent}\""
            )
        isolation = meta.get("isolation")
        if isolation is not None and isolation not in VALID_ISOLATION:
            problems.append(
                f"[frontmatter] {path.relative_to(root)}: unknown isolation \"{isolation}\""
            )
        check_description(path, meta)

    r.check("frontmatter", problems, f"{len(EXPECTED_SKILLS)} skills, {len(EXPECTED_AGENTS)} agents")


def _is_external(target: str) -> bool:
    """A target that does not designate a local path: URL, anchor, placeholder."""
    return target.startswith(("http://", "https://", "mailto:", "#")) or any(
        char in target for char in "<>…"
    )


def _check_targets(
    base: Path, targets: list[str], where: Path, root: Path, problems: list[str]
) -> int:
    """Check link targets; return the number of paths that resolve."""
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
                f"[reference] {where.relative_to(root)}: \"{target}\" does not resolve"
            )
    return resolved


def source_files(root: Path) -> list[Path]:
    """All canonical Markdown artifacts: skills, agents, commands."""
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
        # These two files are already read above: reading them again would
        # double each broken link in the report.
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

    r.check("references", problems, f"{resolved} paths resolved")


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
            problems.append(f"[index] {DOCS_ROOT}/{book}/00-index.md cites a missing file: {missing}")
        for forgotten in sorted(actual - listing):
            problems.append(f"[index] {DOCS_ROOT}/{book}/00-index.md does not index: {forgotten}")
        indexed += len(listing & actual)

    r.check("index", problems, f"{indexed} documented files indexed")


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
            problems.append(f"[pagination] {DOCS_ROOT}/{book}/00-index.md: PDF page count not found")
            continue

        for path in sorted(folder.glob("*.md")):
            for start, end in CITATION.findall(read(path)):
                page = int(end or start)
                total += 1
                if page > declared:
                    problems.append(
                        f"[pagination] {path.relative_to(root)}: p. {page} > {declared} declared pages"
                    )

    r.check("pagination", problems, f"{total} citations within declared bounds")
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
                    f"[delegation] {path.relative_to(root)}: \"{token}\" does not exist in the kit"
                )

    for skill in sorted(EXPECTED_SKILLS - ROUTER_SKILLS - IMPORTED_SKILLS):
        path = root / SKILLS_ROOT / skill / "SKILL.md"
        if path.is_file() and "Full reference" not in read(path):
            problems.append(
                f"[delegation] {path.relative_to(root)}: no \"Full reference\" line to the docs"
            )

    r.check("delegations", problems, f"{mentions} cross-references between skills and agents")


def check_imported(r: Report, root: Path) -> None:
    """An imported skill declares its source and does not claim to be a kit digest."""
    problems: list[str] = []
    upstream_marker = "github.com/gethamster/skills"

    for skill in sorted(IMPORTED_SKILLS):
        path = root / SKILLS_ROOT / skill / "SKILL.md"
        if not path.is_file():
            continue
        text = read(path)
        if "UPSTREAM.md" not in text:
            problems.append(
                f"[import] {path.relative_to(root)}: does not point to UPSTREAM.md"
            )
        if upstream_marker not in text:
            problems.append(
                f"[import] {path.relative_to(root)}: does not name the upstream source"
            )
        upstream = path.with_name("UPSTREAM.md")
        if upstream.is_file() and upstream_marker not in read(upstream):
            problems.append(
                f"[import] {upstream.relative_to(root)}: does not name the upstream source"
            )

    r.check("imports", problems, f"{len(IMPORTED_SKILLS)} imported skills tracked")


def _first_present(lines: list[str], titles: str | tuple[str, ...]) -> str | None:
    variants = (titles,) if isinstance(titles, str) else titles
    return next((title for title in variants if title in lines), None)


def readme_targets(text: str) -> set[str] | None:
    """The targets the README declares under "Targets and build", or None if the section is missing."""
    lines = text.splitlines()
    title = _first_present(lines, README_TARGETS)
    if title is None:
        return None
    section = []
    for line in lines[lines.index(title) + 1 :]:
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
    """Each target declares where artifacts land and which fields it reads."""
    problems: list[str] = []
    folder = root / TARGETS_ROOT
    manifests = sorted(folder.glob("*.json")) if folder.is_dir() else []

    if not manifests:
        problems.append(f"[targets] no manifest in {TARGETS_ROOT}/")

    names: set[str] = set()

    for path in manifests:
        where = path.relative_to(root)
        try:
            data = json.loads(read(path))
        except json.JSONDecodeError as error:
            problems.append(f"[targets] {where}: invalid JSON ({error})")
            continue
        if not isinstance(data, dict):
            problems.append(f"[targets] {where}: a manifest is a JSON object")
            continue
        for key in ("name", "paths", "frontmatter"):
            if key not in data:
                problems.append(f"[targets] {where}: key \"{key}\" missing")
        paths = data.get("paths", {})
        frontmatter = data.get("frontmatter", {})
        for kind in ("skills", "agents", "commands"):
            if kind not in paths:
                problems.append(f"[targets] {where}: path \"{kind}\" missing")
            elif "{name}" not in paths[kind]:
                problems.append(f"[targets] {where}: path \"{kind}\" must contain {{name}}")
            if kind not in frontmatter:
                problems.append(f"[targets] {where}: frontmatter \"{kind}\" missing")
        if "docs" not in paths:
            problems.append(f"[targets] {where}: path \"docs\" missing")
        if "capabilities" in data:
            capabilities = data.get("capabilities")
            if not isinstance(capabilities, dict):
                problems.append(
                    f"[targets] {where}: \"capabilities\" must be a JSON object"
                )
            else:
                for capability, agent in capabilities.items():
                    if not isinstance(capability, str) or not capability:
                        problems.append(
                            f"[targets] {where}: invalid capability in \"capabilities\""
                        )
                    if agent is not None and not isinstance(agent, str):
                        problems.append(
                            f"[targets] {where}: \"capabilities.{capability}\" "
                            "must name an agent or be null"
                        )

        name = data.get("name")
        if isinstance(name, str) and name:
            names.add(name)

    readme = root / "README.md"
    declared = readme_targets(read(readme)) if readme.is_file() else None
    if declared is not None:
        for missing in sorted(names - declared):
            problems.append(
                f"[targets] README.md: target \"{missing}\" missing from the \"Targets and build\" table"
            )
        for extra in sorted(declared - names):
            problems.append(
                f"[targets] README.md: target \"{extra}\" declared without a manifest in {TARGETS_ROOT}/"
            )

    detail = f"{len(manifests)} host manifest(s)"
    if declared is not None:
        detail += f", {len(declared)} declared in the README"
    r.check("targets", problems, detail)


def readme_agent_skills(text: str) -> dict[str, set[str]]:
    """For each agent, the skills declared by the README's "The agents" table."""
    lines = text.splitlines()
    heading = _first_present(lines, README_AGENTS)
    if heading is None:
        return {}
    start = lines.index(heading) + 1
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
    """The text without the named `##` sections; delegations do not count as loads."""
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
    """The ```graph blocks delivered by the kit still conform to the harness format."""
    problems: list[str] = []
    total = 0
    try:
        import graph_check
    except ImportError:  # pragma: no cover — the checker lives alongside
        problems.append("[graphs] graph_check.py not found")
    else:
        registry_paths = graph_check.default_graph_paths(root)
        registry, registry_problems = graph_check.load_registry(registry_paths)
        problems.extend(f"[graphs] {problem}" for problem in registry_problems)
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
                f"[graphs] {path.relative_to(root)}: {problem}" for problem in found
            )
    r.check("graphs", problems, f"{total} compliant graph block(s)")


def check_agent_skills(r: Report, root: Path) -> None:
    """An agent only loads skills that the README declares for it."""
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
                f"[agents] {path.relative_to(root)} loads \"{skill}\" "
                f"but the README does not declare it in \"The agents\""
            )

    r.check("agents", problems, f"{loaded_total} skills loaded by agents, all declared")


def section_after(lines: list[str], titles: str | tuple[str, ...]) -> list[str] | None:
    """The lines of a `##` section, or None if the title is absent."""
    title = _first_present(lines, titles)
    if title is None:
        return None
    section: list[str] = []
    for line in lines[lines.index(title) + 1 :]:
        if line.startswith("## "):
            break
        section.append(line)
    return section


def check_skills_map(r: Report, root: Path) -> None:
    """Each expected skill has its row in the map, and so does each agent."""
    problems: list[str] = []
    path = root / DOCS_ROOT / "skills-map.md"
    text = read(path) if path.is_file() else ""
    lines = text.splitlines()
    owners_title = _first_present(lines, MAP_OWNERS)
    section = section_after(lines, owners_title) if owners_title else None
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
                f"[map] {DOCS_ROOT}/skills-map.md: \"{missing}\" missing from \"{owners_title[3:]}\""
            )

    agents_title = _first_present(lines, MAP_AGENTS)
    agents_section = section_after(lines, agents_title) if agents_title else None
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
                f"[map] {DOCS_ROOT}/skills-map.md: \"{missing}\" missing from \"{agents_title[3:]}\""
            )

    r.check(
        "map",
        problems,
        f"{len(EXPECTED_SKILLS)} skills and {len(EXPECTED_AGENTS)} agents declared as owners",
    )


def check_licence(r: Report, root: Path) -> None:
    """The kit states under which licenses it can be reused, and what it excludes."""
    problems: list[str] = []
    mit = read(root / "LICENSE") if (root / "LICENSE").is_file() else ""
    docs = read(root / "LICENSE-docs") if (root / "LICENSE-docs").is_file() else ""

    if "MIT License" not in mit:
        problems.append("[license] LICENSE: MIT text not found")
    if "CC BY-SA 4.0" not in docs:
        problems.append("[license] LICENSE-docs: CC BY-SA 4.0 missing")
    if "digest" not in docs.lower():
        problems.append("[license] LICENSE-docs: digests are not excluded")

    r.check(
        "license",
        problems,
        "MIT for code, CC BY-SA 4.0 for texts, digests excluded",
    )


def check_provenance(r: Report, root: Path) -> None:
    """The README declares one source per book in the kit."""
    problems: list[str] = []
    readme = root / "README.md"
    section = section_after(read(readme).splitlines(), README_PROVENANCE) if readme.is_file() else None
    if section is not None:
        rows = [
            line
            for line in section
            if line.startswith("|")
            and "---" not in line
            and not line.startswith(("| Livre", "| Book"))
        ]
        if len(rows) != len(EXPECTED_BOOKS):
            problems.append(
                f"[provenance] README.md: {len(rows)} source(s) declared "
                f"for {len(EXPECTED_BOOKS)} books"
            )
    r.check("provenance", problems, f"{len(EXPECTED_BOOKS)} sources declared")


def missing_required_paths(root: Path) -> list[str]:
    """Missing root artifacts, without their descendants already covered."""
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
        report.check("structure", [f"[structure] {path} missing" for path in missing], "incomplete kit")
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
        print("\nProblems:")
        for failure in report.failures:
            print(f"  - {failure}")
        print(f"\n{len(report.failures)} problem(s) — {total} citations, {lines} lines checked")
        return 1

    if not quiet:
        print(f"\nAll checks passed — {total} citations, {lines} lines checked")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify kit integrity.")
    parser.add_argument("--quiet", action="store_true", help="only show problems")
    args = parser.parse_args()
    return run(quiet=args.quiet)


if __name__ == "__main__":
    sys.exit(main())
