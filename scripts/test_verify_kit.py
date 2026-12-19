"""Tests de `verify-kit.py` — le garde-fou est lui-même gardé.

Le script n'a aucune dépendance : ces tests utilisent `unittest` seul.

    python3 -m unittest discover -s scripts -p 'test_*.py'
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from typing import NamedTuple

SCRIPT = Path(__file__).with_name("verify-kit.py")
_spec = importlib.util.spec_from_file_location("verify_kit", SCRIPT)
verify_kit = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(verify_kit)
sys.path.insert(0, str(SCRIPT.parent))
import graph_check  # noqa: E402

DESCRIPTION = "Description assez longue pour déclencher le skill correctement."
BOOK_PAGE_COUNT = 100


class Run(NamedTuple):
    status: int
    output: str
    failures: list[str]


class Declared(NamedTuple):
    books: set[str]
    skills: set[str]
    agents: set[str]
    commands: set[str]


README_STATE = "## Book status"
README_COMMANDS = "## The commands"
BOOK_CELL = re.compile(rf"`{re.escape(verify_kit.DOCS_ROOT)}/([a-z0-9-]+)/`")
TOKEN = re.compile(r"`([a-z][a-z0-9-]*)`")
COMMAND_CELL = re.compile(r"^\|\s*`/([a-z0-9-]+)")


def _section(lines: list[str], title: str) -> list[str]:
    """Les lignes d'une section `##`, sans son titre ni la suivante."""
    try:
        start = lines.index(title) + 1
    except ValueError:
        return []
    for index, line in enumerate(lines[start:], start):
        if line.startswith("## "):
            return lines[start:index]
    return lines[start:]


def declared_in_readme(text: str) -> Declared:
    """Ce que les tableaux du README déclarent : livres, skills, agents, commandes."""
    lines = text.splitlines()
    books: set[str] = set()
    skills: set[str] = set()
    agents: set[str] = set()

    for line in _section(lines, README_STATE):
        if not line.startswith("|") or "---" in line:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        book = BOOK_CELL.search(cells[2])
        if book:
            books.add(book.group(1))
        skills.update(TOKEN.findall(cells[3]))
        agents.update(TOKEN.findall(cells[4]))

    for line in _section(lines, verify_kit.README_IMPORTED):
        if not line.startswith("|") or "---" in line:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells and cells[0].startswith("`"):
            skills.update(TOKEN.findall(cells[0]))

    commands: set[str] = set()
    for line in _section(lines, README_COMMANDS):
        command = COMMAND_CELL.match(line.strip())
        if command:
            commands.add(command.group(1))

    return Declared(books, skills, agents, commands)


class KitFixture(unittest.TestCase):
    """Un kit minimal et conforme, que chaque test dégrade d'un seul cran."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self._build_valid_kit()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _build_valid_kit(self) -> None:
        (self.root / "README.md").write_text("# Kit\n", encoding="utf-8")
        (self.root / "LICENSE").write_text("MIT License\n", encoding="utf-8")
        (self.root / "LICENSE-docs").write_text(
            "CC BY-SA 4.0\nLes digests sont exclus de cette licence.\n",
            encoding="utf-8",
        )
        docs = self.root / verify_kit.DOCS_ROOT
        docs.mkdir(parents=True)
        (docs / "skills-map.md").write_text("# Carte\n", encoding="utf-8")
        (docs / "README.md").write_text("# Kit installé\n", encoding="utf-8")
        self.write_routing()

        targets = self.root / verify_kit.TARGETS_ROOT
        targets.mkdir()
        (targets / "test.json").write_text(
            json.dumps(
                {
                    "name": "test",
                    "paths": {
                        "skills": ".opencode/skill/{name}/SKILL.md",
                        "agents": ".opencode/agent/{name}.md",
                        "commands": ".opencode/command/{name}.md",
                        "docs": verify_kit.DOCS_ROOT,
                    },
                    "frontmatter": {
                        "skills": ["name", "description"],
                        "agents": ["description", "mode"],
                        "commands": ["description"],
                    },
                }
            ),
            encoding="utf-8",
        )

        for book in verify_kit.EXPECTED_BOOKS:
            (docs / book).mkdir()
            self.reindex(book)

        for skill in verify_kit.EXPECTED_SKILLS:
            folder = self.root / "skills" / skill
            folder.mkdir(parents=True)
            if skill in verify_kit.IMPORTED_SKILLS:
                (folder / "SKILL.md").write_text(
                    f"---\nname: {skill}\ndescription: {DESCRIPTION}\n---\n"
                    "Source : https://github.com/gethamster/skills — voir UPSTREAM.md.\n",
                    encoding="utf-8",
                )
                (folder / "UPSTREAM.md").write_text(
                    "https://github.com/gethamster/skills\n", encoding="utf-8"
                )
                continue
            (folder / "SKILL.md").write_text(
                f"---\nname: {skill}\ndescription: {DESCRIPTION}\n---\n"
                "Référence complète : voir les documents du kit.\n",
                encoding="utf-8",
            )

        for agent in verify_kit.EXPECTED_AGENTS:
            path = self.root / "agents" / f"{agent}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(
                f"---\nname: {agent}\ndescription: {DESCRIPTION}\nmode: primary\n---\n",
                encoding="utf-8",
            )

        for command in verify_kit.EXPECTED_COMMANDS:
            path = self.root / "commands" / f"{command}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"---\ndescription: {DESCRIPTION}\n---\n", encoding="utf-8")

    def write_routing(self, omit: str | None = None) -> None:
        """La table de routage cite chaque skill, agent et commande attendus."""
        names = (
            sorted(verify_kit.EXPECTED_SKILLS)
            + sorted(verify_kit.EXPECTED_AGENTS)
            + [f"/{c}" for c in sorted(verify_kit.EXPECTED_COMMANDS)]
        )
        lines = ["# Routage", ""] + [f"- `{n}`" for n in names if n != omit]
        (self.root / verify_kit.ROUTING_DOC).write_text("\n".join(lines) + "\n", encoding="utf-8")

    def reindex(self, book: str) -> None:
        """Réécrit l'index d'un livre à partir des fichiers réellement présents."""
        folder = self.root / verify_kit.DOCS_ROOT / book
        names = sorted(p.name for p in folder.glob("*.md") if p.name != "00-index.md")
        lines = ["# Index", "", f"**Source** : PDF de {BOOK_PAGE_COUNT} pages", ""]
        lines += [f"- [{name}]({name})" for name in names]
        (folder / "00-index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    def add_doc(self, book: str, name: str, content: str) -> None:
        (self.root / verify_kit.DOCS_ROOT / book / name).write_text(content, encoding="utf-8")
        self.reindex(book)

    def run_kit(self, root: Path | None = None, quiet: bool = True) -> Run:
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            status = verify_kit.run(root=root or self.root, quiet=quiet)
        output = buffer.getvalue()
        failures = [line.strip()[2:] for line in output.splitlines() if line.startswith("  - ")]
        return Run(status, output, failures)

    def assert_rejected(self, failure: str) -> None:
        """Le kit est refusé, pour exactement une raison, avec un code de sortie 1."""
        run = self.run_kit()
        self.assertEqual(1, run.status)
        self.assertEqual([failure], run.failures)


class TestPagination(KitFixture):
    def test_rejects_citation_beyond_declared_pages(self) -> None:
        self.add_doc("tdd", "01-violation.md", "Voir p. 101.\n")

        self.assert_rejected(
            f"[pagination] {verify_kit.DOCS_ROOT}/tdd/01-violation.md : p. 101 > 100 pages déclarées"
        )

    def test_bounds_a_page_range_by_its_last_page(self) -> None:
        self.add_doc("tdd", "01-range.md", "Voir p. 99-101.\n")

        self.assert_rejected(
            f"[pagination] {verify_kit.DOCS_ROOT}/tdd/01-range.md : p. 101 > 100 pages déclarées"
        )


class TestIndex(KitFixture):
    def test_rejects_unindexed_file(self) -> None:
        (self.root / verify_kit.DOCS_ROOT / "tdd" / "01-forgotten.md").write_text(
            "Voir p. 1.\n", encoding="utf-8"
        )

        self.assert_rejected(
            f"[index] {verify_kit.DOCS_ROOT}/tdd/00-index.md n'indexe pas : 01-forgotten.md"
        )


class TestGraphs(KitFixture):
    def test_rejects_an_invalid_graph_in_the_delivered_docs(self) -> None:
        (self.root / verify_kit.DOCS_ROOT / "broken.md").write_text(
            "```graph\n"
            "graph: x\n"
            "cap: y\n"
            "start: a\n"
            "\n"
            "node a\n"
            "  does: faire\n"
            "  check: none\n"
            "  gate: human:dev\n"
            "  sees: le résultat\n"
            "  pass: stop:fini\n"
            "  fail: stop:fini\n"
            "\n"
            "stop fini\n"
            "  event: le résultat semble bon\n"
            "```\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[graphes] {verify_kit.DOCS_ROOT}/broken.md : [x] arrêt « fini » : "
            "l'événement doit être une commande backtickée ou human:rôle, "
            "pas « le résultat semble bon »"
        )


class TestSkillsMap(KitFixture):
    def test_rejects_agent_missing_from_map(self) -> None:
        (self.root / verify_kit.DOCS_ROOT / "skills-map.md").write_text(
            "# Carte\n\n"
            "## Agents fournis\n\n"
            "| Agent | Mode | Il possède |\n"
            "|---|---|---|\n"
            "| `domain-modeler` | primary | |\n"
            "| `tdd-pair` | primary | |\n"
            "| `tdd-worker` | subagent | |\n"
            "| `code-reviewer` | subagent | |\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[carte] {verify_kit.DOCS_ROOT}/skills-map.md : "
            "« loop-engineer » absent de « Agents fournis »"
        )


class TestFrontmatter(KitFixture):
    def test_rejects_skill_name_not_matching_folder(self) -> None:
        (self.root / "skills/clean-code/SKILL.md").write_text(
            f"---\nname: clean-codex\ndescription: {DESCRIPTION}\n---\n"
            "Référence complète : voir les documents du kit.\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[frontmatter] skills/clean-code/SKILL.md : "
            "name « clean-codex » != dossier « clean-code »"
        )

    def test_rejects_short_skill_description(self) -> None:
        (self.root / "skills/clean-code/SKILL.md").write_text(
            "---\nname: clean-code\ndescription: Trop courte.\n---\n"
            "Référence complète : voir les documents du kit.\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[frontmatter] skills/clean-code/SKILL.md : "
            "description absente ou trop courte pour déclencher le skill"
        )

    def test_rejects_invalid_agent_mode(self) -> None:
        (self.root / "agents/domain-modeler.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nmode: sometimes\n---\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[frontmatter] agents/domain-modeler.md : mode « sometimes » invalide"
        )

    def test_rejects_command_without_description(self) -> None:
        (self.root / "commands/refine-us.md").write_text(
            "---\nname: refine-us\n---\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[frontmatter] commands/refine-us.md : description absente ou trop courte"
        )

    def test_rejects_short_command_description(self) -> None:
        (self.root / "commands/refine-us.md").write_text(
            "---\ndescription: Trop courte.\n---\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[frontmatter] commands/refine-us.md : description absente ou trop courte"
        )

    def test_rejects_command_without_frontmatter(self) -> None:
        (self.root / "commands/refine-us.md").write_text(
            "Pas de frontmatter.\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[frontmatter] commands/refine-us.md : frontmatter absent ou non fermé"
        )


class TestCanonicalPurity(KitFixture):
    """La source ne porte aucun champ d'hôte : la projection reste une projection."""

    def test_rejects_a_host_field_in_a_source_agent(self) -> None:
        (self.root / "agents/code-reviewer.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nmode: subagent\npermission:\n  edit: deny\n---\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[frontmatter] agents/code-reviewer.md : "
            "champ d'hôte « permission » dans la source canonique"
        )

    def test_rejects_an_unknown_access_capability(self) -> None:
        (self.root / "agents/domain-modeler.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nmode: primary\naccess: write-anywhere\n---\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[frontmatter] agents/domain-modeler.md : access « write-anywhere » inconnu"
        )

    def test_rejects_an_unknown_isolation_capability(self) -> None:
        (self.root / "commands/refine-us.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nisolation: sandbox\n---\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[frontmatter] commands/refine-us.md : isolation « sandbox » inconnue"
        )

    def test_accepts_the_child_isolation_capability(self) -> None:
        (self.root / "commands/refine-us.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nisolation: child\n---\n", encoding="utf-8"
        )

        self.assertEqual(0, verify_kit.run(self.root, quiet=True))


class TestTargets(KitFixture):
    """Une cible sans manifeste valide rendrait le build silencieusement vide."""

    def test_rejects_a_kit_without_any_target(self) -> None:
        shutil.rmtree(self.root / verify_kit.TARGETS_ROOT)

        self.assert_rejected(f"[cibles] aucun manifeste dans {verify_kit.TARGETS_ROOT}/")

    def test_rejects_a_target_without_a_docs_path(self) -> None:
        path = self.root / verify_kit.TARGETS_ROOT / "test.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        del data["paths"]["docs"]
        path.write_text(json.dumps(data), encoding="utf-8")

        self.assert_rejected(
            f"[cibles] {verify_kit.TARGETS_ROOT}/test.json : chemin « docs » absent"
        )

    def test_rejects_non_object_capabilities(self) -> None:
        path = self.root / verify_kit.TARGETS_ROOT / "test.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["capabilities"] = ["agent"]
        path.write_text(json.dumps(data), encoding="utf-8")

        self.assert_rejected(
            f"[cibles] {verify_kit.TARGETS_ROOT}/test.json : "
            "« capabilities » doit être un objet JSON"
        )

    def test_rejects_an_empty_capability_name(self) -> None:
        path = self.root / verify_kit.TARGETS_ROOT / "test.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["capabilities"] = {"": None}
        path.write_text(json.dumps(data), encoding="utf-8")

        self.assert_rejected(
            f"[cibles] {verify_kit.TARGETS_ROOT}/test.json : "
            "capacité invalide dans « capabilities »"
        )

    def test_rejects_a_capability_agent_that_is_neither_string_nor_null(self) -> None:
        path = self.root / verify_kit.TARGETS_ROOT / "test.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["capabilities"] = {"review:code": 42}
        path.write_text(json.dumps(data), encoding="utf-8")

        self.assert_rejected(
            f"[cibles] {verify_kit.TARGETS_ROOT}/test.json : "
            "« capabilities.review:code » doit nommer un agent ou valoir null"
        )

    def test_rejects_a_manifest_the_readme_does_not_declare(self) -> None:
        (self.root / "README.md").write_text(
            "# Kit\n\n## Cibles et build\n\n| Cible | Skills |\n|---|---|\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[cibles] README.md : cible « test » absente du tableau « Cibles et build »"
        )

    def test_rejects_a_readme_target_without_a_manifest(self) -> None:
        (self.root / "README.md").write_text(
            "# Kit\n\n## Cibles et build\n\n| Cible | Skills |\n|---|---|\n"
            "| `test` | x |\n| `fantome` | y |\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[cibles] README.md : cible « fantome » déclarée sans manifeste dans {verify_kit.TARGETS_ROOT}/"
        )


class TestReferences(KitFixture):
    def test_rejects_unresolved_doc_path(self) -> None:
        (self.root / "README.md").write_text("# Kit\n\nVoir `docs/absent/`.\n", encoding="utf-8")

        self.assert_rejected("[référence] README.md : « docs/absent/ » ne résout pas")


class TestProjectOutputs(KitFixture):
    def test_accepts_a_reference_to_a_project_output_folder(self) -> None:
        (self.root / "README.md").write_text("# Kit\n\nÉcrit dans `docs/us/`.\n", encoding="utf-8")

        run = self.run_kit()

        self.assertEqual(0, run.status)
        self.assertEqual([], run.failures)

    def test_accepts_a_reference_to_the_architecture_survey(self) -> None:
        (self.root / "README.md").write_text(
            "# Kit\n\nÉcrit dans `docs/architecture/survey.md`.\n", encoding="utf-8"
        )

        run = self.run_kit()

        self.assertEqual(0, run.status)
        self.assertEqual([], run.failures)


class TestDocsLayout(KitFixture):
    """Les docs vivent sous `docs/agent-kit/`, comme dans un projet hôte."""

    def test_accepts_a_reference_to_docs_under_agent_kit(self) -> None:
        path = self.root / "skills/clean-code/SKILL.md"
        path.write_text(
            f"---\nname: clean-code\ndescription: {DESCRIPTION}\n---\n"
            "Référence complète : `docs/agent-kit/tdd/`.\n",
            encoding="utf-8",
        )

        self.assertEqual(0, self.run_kit().status)

    def test_rejects_an_unresolved_reference_under_agent_kit(self) -> None:
        path = self.root / "skills/clean-code/SKILL.md"
        path.write_text(
            f"---\nname: clean-code\ndescription: {DESCRIPTION}\n---\n"
            "Référence complète : `docs/agent-kit/absent/`.\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[référence] skills/clean-code/SKILL.md : « docs/agent-kit/absent/ » ne résout pas"
        )


class TestDelegations(KitFixture):
    def test_rejects_unknown_delegation(self) -> None:
        path = self.root / "skills/clean-code/SKILL.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "Déléguer à `ddd-ghost`.\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[délégation] skills/clean-code/SKILL.md : "
            "« ddd-ghost » n'existe pas dans le kit"
        )


class TestAgentSkills(KitFixture):
    def test_rejects_skill_loaded_by_agent_but_missing_from_readme(self) -> None:
        (self.root / "README.md").write_text(
            "## Les agents\n\n| Agent | Mode | Rôle | Skills chargés |\n|---|---|---|---|\n"
            "| `tdd-pair` | primary | Boucle | `tdd-by-example` |\n",
            encoding="utf-8",
        )
        path = self.root / "agents/tdd-pair.md"
        path.write_text(path.read_text(encoding="utf-8") + "Charge `clean-code`.\n", encoding="utf-8")

        self.assert_rejected(
            "[agents] agents/tdd-pair.md charge « clean-code » "
            "mais le README ne le déclare pas dans « Les agents »"
        )

    def test_accepts_a_wildcard_declaration_in_readme(self) -> None:
        (self.root / "README.md").write_text(
            "## Les agents\n\n| Agent | Mode | Rôle | Skills chargés |\n|---|---|---|---|\n"
            "| `code-reviewer` | subagent | Relit | `ddd-*` |\n",
            encoding="utf-8",
        )
        path = self.root / "agents/code-reviewer.md"
        path.write_text(path.read_text(encoding="utf-8") + "Charge `ddd-tactical`.\n", encoding="utf-8")

        run = self.run_kit()

        self.assertEqual(0, run.status)
        self.assertEqual([], run.failures)


class TestImportedSkills(KitFixture):
    """Un skill importé porte sa provenance, et le garde-fou le vérifie."""

    def imported_skill(self) -> str:
        if not verify_kit.IMPORTED_SKILLS:
            self.skipTest("aucun skill importé : la traçabilité n'a plus d'objet")
        return sorted(verify_kit.IMPORTED_SKILLS)[0]

    def test_rejects_imported_skill_without_upstream_file(self) -> None:
        skill = self.imported_skill()
        (self.root / f"skills/{skill}/UPSTREAM.md").unlink()

        self.assert_rejected(
            f"[structure] skills/{skill}/UPSTREAM.md "
            "manquant (provenance obligatoire pour un skill importé)"
        )

    def test_rejects_imported_skill_that_does_not_name_its_source(self) -> None:
        skill = self.imported_skill()
        path = self.root / f"skills/{skill}/SKILL.md"
        path.write_text(
            f"---\nname: {skill}\ndescription: {DESCRIPTION}\n---\n"
            "Voir UPSTREAM.md.\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[import] skills/{skill}/SKILL.md : "
            "ne nomme pas la source amont"
        )

    def test_accepts_an_imported_skill_with_provenance(self) -> None:
        run = self.run_kit()

        self.assertEqual(0, run.status)
        self.assertEqual([], run.failures)


class TestRegistries(KitFixture):
    def test_rejects_skill_missing_from_the_skills_map(self) -> None:
        owners = [skill for skill in sorted(verify_kit.EXPECTED_SKILLS) if skill != "clean-code"]
        rows = "\n".join(f"| `{skill}` | question | possède | délègue |" for skill in owners)
        (self.root / verify_kit.DOCS_ROOT / "skills-map.md").write_text(
            f"{verify_kit.MAP_OWNERS}\n\n| Skill | Question | Possède | Délègue |\n|---|---|---|---|\n{rows}\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[carte] {verify_kit.DOCS_ROOT}/skills-map.md : "
            "« clean-code » absent de « Qui possède quoi »"
        )

    def test_rejects_readme_provenance_missing_a_book(self) -> None:
        (self.root / "README.md").write_text(
            f"{verify_kit.README_PROVENANCE}\n\n| Livre | Source | Pagination |\n|---|---|---|\n"
            "| Un | PDF | Page du PDF |\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[provenance] README.md : 1 source(s) déclarée(s) "
            f"pour {len(verify_kit.EXPECTED_BOOKS)} livres"
        )


class TestStructure(KitFixture):
    def test_rejects_missing_skill(self) -> None:
        shutil.rmtree(self.root / "skills/clean-code")

        self.assert_rejected("[structure] skill attendu mais absent : clean-code")


class TestBudgets(KitFixture):
    def _skill(self, name: str, description: str = DESCRIPTION, body: str = "") -> None:
        (self.root / "skills" / name / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: {description}\n---\n"
            f"Référence complète : voir les documents du kit.\n{body}",
            encoding="utf-8",
        )

    def test_rejects_a_skill_description_over_the_budget(self) -> None:
        long = "x" * (verify_kit.MAX_SKILL_DESCRIPTION_CHARS + 1)
        self._skill("clean-code", long)

        self.assert_rejected(
            f"[budget] skills/clean-code/SKILL.md : description de {len(long)} caractères "
            f"(plafond {verify_kit.MAX_SKILL_DESCRIPTION_CHARS}) ; les renvois vont dans la carte des skills"
        )

    def test_rejects_a_skill_over_its_size_ceiling(self) -> None:
        self._skill("resilience", body="x" * verify_kit.MAX_SKILL_BYTES)

        run = self.run_kit()
        self.assertEqual(1, run.status)
        self.assertEqual(1, len(run.failures))
        self.assertIn("[budget] skills/resilience/SKILL.md", run.failures[0])

    def test_a_known_debt_keeps_its_own_ceiling(self) -> None:
        self._skill("enterprise-persistence", body="x" * (verify_kit.MAX_SKILL_BYTES + 100))

        with mock.patch.dict(
            verify_kit.SKILL_BYTES_CEILINGS,
            {"enterprise-persistence": verify_kit.MAX_SKILL_BYTES + 1_000},
        ):
            self.assertEqual(0, self.run_kit().status)

    def test_rejects_an_agent_over_the_budget(self) -> None:
        (self.root / "agents/loop-engineer.md").write_text(
            f"---\nname: loop-engineer\ndescription: {DESCRIPTION}\nmode: primary\n---\n"
            + "x" * verify_kit.MAX_AGENT_BYTES,
            encoding="utf-8",
        )

        run = self.run_kit()
        self.assertEqual(1, run.status)
        self.assertIn("[budget] agents/loop-engineer.md", run.failures[0])

    def test_rejects_a_routing_table_that_forgets_a_skill(self) -> None:
        self.write_routing(omit="resilience")

        self.assert_rejected(f"[routage] {verify_kit.ROUTING_DOC} : skill « resilience » absent")

    def test_rejects_a_routing_table_over_the_budget(self) -> None:
        with (self.root / verify_kit.ROUTING_DOC).open("a", encoding="utf-8") as handle:
            handle.write("x" * verify_kit.MAX_ROUTING_BYTES)

        run = self.run_kit()
        self.assertEqual(1, run.status)
        self.assertIn(f"[budget] {verify_kit.ROUTING_DOC}", run.failures[0])


class TestIncompleteKit(KitFixture):
    def test_reports_missing_docs_root_without_crashing(self) -> None:
        shutil.rmtree(self.root / verify_kit.DOCS_ROOT)

        self.assert_rejected(f"[structure] {verify_kit.DOCS_ROOT} absent")

    def test_reports_missing_installed_readme_without_crashing(self) -> None:
        (self.root / verify_kit.DOCS_ROOT / "README.md").unlink()

        self.assert_rejected(f"[structure] {verify_kit.DOCS_ROOT}/README.md absent")


class TestLicence(KitFixture):
    def test_rejects_a_docs_licence_that_covers_the_digests(self) -> None:
        (self.root / "LICENSE-docs").write_text(
            "Les textes sont sous CC BY-SA 4.0.\n", encoding="utf-8"
        )

        self.assert_rejected("[licence] LICENSE-docs : les digests ne sont pas exclus")


class TestAcceptedKit(KitFixture):
    def test_accepts_a_conforming_fixture(self) -> None:
        run = self.run_kit()

        self.assertEqual(0, run.status)
        self.assertEqual([], run.failures)

    def test_quiet_run_prints_nothing_on_success(self) -> None:
        self.assertEqual("", self.run_kit().output)

    def test_verbose_run_reports_each_check(self) -> None:
        run = self.run_kit(quiet=False)

        self.assertEqual(0, run.status)
        for label in (
            "structure",
            "frontmatter",
            "pagination",
            "références",
            "index",
            "délégations",
            "cibles",
            "agents",
        ):
            self.assertIn(f"  ok    {label}", run.output)

    def test_accepts_the_real_kit(self) -> None:
        self.assertEqual(0, self.run_kit(root=verify_kit.ROOT).status)

    def test_the_repository_readme_states_the_licence(self) -> None:
        readme = (verify_kit.ROOT / "README.md").read_text(encoding="utf-8")

        self.assertIn("## License", readme)
        self.assertIn("](LICENSE)", readme)
        self.assertIn("](LICENSE-docs)", readme)

    def test_the_installed_readme_states_the_licence(self) -> None:
        readme = (verify_kit.ROOT / verify_kit.DOCS_ROOT / "README.md").read_text(
            encoding="utf-8"
        )

        self.assertIn("## Licence", readme)
        self.assertIn("CC BY-SA 4.0", readme)


class TestReviewFindingsContract(unittest.TestCase):
    """Le contrat JSON des findings est déclaré par la doc et par l'agent relecteur."""

    FIELDS = (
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
    SEVERITIES = ("blocking", "major", "minor", "nit")
    KINDS = ("behavior", "structure", "nit")

    def setUp(self) -> None:
        self.doc = (
            verify_kit.ROOT / verify_kit.DOCS_ROOT / "review-findings.md"
        ).read_text(encoding="utf-8")
        self.agent = (
            verify_kit.ROOT / verify_kit.AGENTS_ROOT / "code-reviewer.md"
        ).read_text(encoding="utf-8")

    def test_the_finding_fields_match_the_graph_check_contract(self) -> None:
        self.assertEqual(graph_check.FINDING_FIELDS, self.FIELDS)

    def test_the_doc_declares_the_stable_v1_contract(self) -> None:
        for marker in (
            "schema_version",
            "artifact",
            "grid",
            "findings",
            "evidence/<revue>.<essai>.findings.json",
            "${finding.<champ>}",
            "${finding.location}",
            "bloc absent",
            "invalide",
        ):
            self.assertIn(marker, self.doc, f"review-findings.md : « {marker} » absent")
        for field in self.FIELDS:
            self.assertIn(f"`{field}`", self.doc, f"review-findings.md : champ « {field} » absent")
        for value in self.SEVERITIES + self.KINDS:
            self.assertIn(f"`{value}`", self.doc, f"review-findings.md : valeur « {value} » absente")

    def test_the_code_reviewer_requires_the_findings_block(self) -> None:
        for marker in (
            "review-findings.md",
            "```findings",
            "schema_version",
            "artifact",
            "grid",
            "evidence/<revue>.<essai>.findings.json",
            "${finding.<champ>}",
            "${finding.location}",
        ):
            self.assertIn(marker, self.agent, f"code-reviewer.md : « {marker} » absent")
        for field in self.FIELDS:
            self.assertIn(f"`{field}`", self.agent, f"code-reviewer.md : champ « {field} » absent")
        for value in self.SEVERITIES + self.KINDS:
            self.assertIn(value, self.agent, f"code-reviewer.md : valeur « {value} » absente")
        self.assertLessEqual(
            len((verify_kit.ROOT / verify_kit.AGENTS_ROOT / "code-reviewer.md").read_bytes()),
            verify_kit.MAX_AGENT_BYTES,
        )

    def test_the_documented_examples_are_valid_v1_payloads(self) -> None:
        blocks = re.findall(r"^```findings\r?\n(.*?)\r?\n```$", self.doc, re.M | re.S)
        self.assertTrue(blocks, "review-findings.md : aucun exemple findings")
        saw_finding = False
        required = ("id", "severity", "kind", "title", "file", "line", "symptom", "fix")
        for block in blocks:
            payload = json.loads(block)
            self.assertEqual(1, payload["schema_version"])
            self.assertIsInstance(payload["artifact"], str)
            self.assertTrue(payload["artifact"])
            self.assertIsInstance(payload["grid"], str)
            self.assertTrue(payload["grid"])
            self.assertIsInstance(payload["findings"], list)
            ids: set[str] = set()
            for finding in payload["findings"]:
                saw_finding = True
                for field in required:
                    self.assertIn(field, finding)
                self.assertNotIn(finding["id"], ids)
                ids.add(finding["id"])
                self.assertIn(finding["severity"], self.SEVERITIES)
                self.assertIn(finding["kind"], self.KINDS)
                line = finding["line"]
                self.assertTrue(
                    line is None
                    or (isinstance(line, int) and line >= 1 and not isinstance(line, bool))
                )
        self.assertTrue(saw_finding, "review-findings.md : exemple sans finding")


class TestReadmeContract(unittest.TestCase):
    """Contrat du dépôt : le README et les constantes du garde-fou ne peuvent pas dériver."""

    def test_readme_tables_declare_exactly_the_expected_kit(self) -> None:
        text = (verify_kit.ROOT / "README.md").read_text(encoding="utf-8")

        declared = declared_in_readme(text)

        self.assertEqual(verify_kit.EXPECTED_BOOKS, declared.books)
        self.assertEqual(verify_kit.EXPECTED_SKILLS, declared.skills)
        self.assertEqual(verify_kit.EXPECTED_AGENTS, declared.agents)
        self.assertEqual(verify_kit.EXPECTED_COMMANDS, declared.commands)

    def test_readme_flow_keeps_docs_sync_after_code_review(self) -> None:
        text = (verify_kit.ROOT / "README.md").read_text(encoding="utf-8")
        flow = next(
            (line for line in text.splitlines()
             if line.startswith(("Complete flow:", "Flux complet :"))),
            "",
        )

        self.assertTrue(flow, "README.md : ligne « Complete flow » absente")
        self.assertIn("`code-reviewer`", flow)
        self.assertIn("`/sync-docs`", flow)
        self.assertLess(flow.index("`code-reviewer`"), flow.index("`/sync-docs`"))

    def test_every_command_names_its_next_step(self) -> None:
        next_step = re.compile(r"^(#{2,3} |\*\*)(Prochaine étape|Première étape|Next step|First step)", re.M)
        exempt = {"route"}

        for name in sorted(verify_kit.EXPECTED_COMMANDS - exempt):
            path = verify_kit.ROOT / verify_kit.COMMANDS_ROOT / f"{name}.md"
            text = path.read_text(encoding="utf-8")

            self.assertRegex(text, next_step, f"/{name} : aucune « Prochaine étape »")

    def test_us_index_carries_a_stage_column_that_later_commands_update(self) -> None:
        commands = verify_kit.ROOT / verify_kit.COMMANDS_ROOT
        backlog = (commands / "backlog.md").read_text(encoding="utf-8")

        self.assertIn("ID / capability / level / horizon / stage / verdict", backlog)
        for value in ("`/refine-us`", "`tdd-pair`", "`/verify-us`", "`/sync-docs`", "`delivered`"):
            self.assertIn(value, backlog)
        for name in ("refine-us", "verify-us", "sync-docs"):
            text = (commands / f"{name}.md").read_text(encoding="utf-8")
            self.assertIn("`Stage`", text, f"/{name} : ne dit pas quelle valeur d'Étape écrire")

    def test_verify_us_writes_its_report_by_default_and_points_to_it(self) -> None:
        text = (verify_kit.ROOT / verify_kit.COMMANDS_ROOT / "verify-us.md").read_text(encoding="utf-8")

        self.assertIn("**By default**, write the full report to `docs/us/verification/NN-<slug>.md`", text)
        self.assertIn("Report written:", text)
        self.assertNotIn("If the user asks for a file", text)

    def test_po_validation_is_a_named_and_dated_gesture(self) -> None:
        commands = verify_kit.ROOT / verify_kit.COMMANDS_ROOT
        for name in ("backlog", "refine-us"):
            text = (commands / f"{name}.md").read_text(encoding="utf-8")
            self.assertIn("**Validated by**", text, f"/{name} : geste de validation absent")

        example = (verify_kit.ROOT / verify_kit.DOCS_ROOT / "examples" / "02-user-story.md").read_text(encoding="utf-8")
        self.assertRegex(example, r"\*\*Validé par\*\* : .+, \d{4}-\d{2}-\d{2}")

    def test_flow_lines_follow_the_feature_to_docs_graph(self) -> None:
        graphs = (verify_kit.ROOT / verify_kit.DOCS_ROOT / "graphs.md").read_text(encoding="utf-8")
        block = graphs.split("graph: feature-to-docs", 1)[1].split("```", 1)[0]
        nodes = re.findall(r"^node (\S+)", block, re.M)
        self.assertIn("design-gate", nodes)

        chain = re.compile(r"`/?([a-z][a-z0-9-]*)`")
        for relative in (
            "README.md",
            f"{verify_kit.DOCS_ROOT}/routing.md",
            f"{verify_kit.DOCS_ROOT}/README.md",
        ):
            text = (verify_kit.ROOT / relative).read_text(encoding="utf-8")
            flows = [
                sentence
                for line in text.splitlines()
                for sentence in re.split(r"(?<=\.)\s+", line)
                if "→" in sentence and "`tdd-pair`" in sentence and "`code-reviewer`" in sentence
            ]
            self.assertTrue(flows, f"{relative} : aucune ligne de flux")
            for line in flows:
                seen = [name for name in chain.findall(line) if name in nodes]
                self.assertIn("design-gate", seen, f"{relative} : design-gate absent de « {line[:60]} »")
                self.assertEqual(
                    sorted(dict.fromkeys(seen), key=nodes.index),
                    list(dict.fromkeys(seen)),
                    f"{relative} : ordre différent du graphe dans « {line[:60]} »",
                )

    def test_code_reviewer_hands_off_to_sync_docs(self) -> None:
        text = (verify_kit.ROOT / "agents" / "code-reviewer.md").read_text(encoding="utf-8")

        self.assertIn("/sync-docs", text)


class TestGraphWrapperCommand(unittest.TestCase):
    """La commande `/graph` est un wrapper mince câblé sur l'agent `loop-engineer`."""

    def test_graph_command_declares_agent_and_defers_method_to_loop_engineer(self) -> None:
        """Given `commands/graph.md` aujourd'hui porteur de la méthode complète,
        When le test lit la commande,
        Then son frontmatter porte `agent: loop-engineer`, son corps renvoie à
        la méthode de l'agent et au skill `agent-harness` sans la recopier, et
        la sortie annonce une proposition à valider qui ne s'exécute pas."""
        path = verify_kit.ROOT / verify_kit.COMMANDS_ROOT / "graph.md"
        text = path.read_text(encoding="utf-8")
        meta = verify_kit.frontmatter(path)
        body = text.split("\n---\n", 1)[1]

        self.assertIsNotNone(meta, "commands/graph.md : frontmatter absent ou non fermé")
        self.assertEqual("loop-engineer", meta.get("agent"))
        self.assertIn("agent-harness", body)
        self.assertRegex(
            body,
            r"(?i)(method|rules).{0,100}loop-engineer|loop-engineer.{0,100}(method|rules)",
            "commands/graph.md : ne renvoie pas à la méthode de l'agent loop-engineer",
        )
        self.assertNotIn("## Steps", body, "commands/graph.md : la méthode est recopiée")
        self.assertNotIn("Reformulate the goal", body, "commands/graph.md : la méthode est recopiée")
        self.assertRegex(body, r"(?i)proposal.{0,200}validat|validat.{0,200}proposal")
        self.assertRegex(
            body,
            r"(?i)(does not execute it|without executing it|never executes it)",
        )


class TestCommandAgent(KitFixture):
    """Une commande ne référence qu'un agent connu du kit."""

    def test_rejects_a_command_referencing_an_unknown_agent(self) -> None:
        """Given une commande du kit dont le frontmatter référence `agent: ghost`,
        When `scripts/verify-kit.py` vérifie les commandes,
        Then il rejette l'agent inconnu par un problème `[frontmatter]` qui nomme
        la commande et l'agent."""
        path = self.root / "commands/refine-us.md"
        path.write_text(
            f"---\ndescription: {DESCRIPTION}\nagent: ghost\n---\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[frontmatter] commands/refine-us.md : agent « ghost » inconnu"
        )

    def test_accepts_a_command_referencing_a_known_agent(self) -> None:
        """Given une commande portant `agent: loop-engineer`,
        When `scripts/verify-kit.py` vérifie les commandes,
        Then la commande reste acceptée."""
        path = self.root / "commands/refine-us.md"
        path.write_text(
            f"---\ndescription: {DESCRIPTION}\nagent: loop-engineer\n---\n",
            encoding="utf-8",
        )

        run = self.run_kit()

        self.assertEqual(0, run.status)
        self.assertEqual([], run.failures)


if __name__ == "__main__":
    unittest.main()
