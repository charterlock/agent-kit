"""Tests for `verify-kit.py` — the guardrail is itself guarded.

The script has no dependencies: these tests use `unittest` only.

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

DESCRIPTION = "Description long enough to trigger the skill correctly."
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


def _section(lines: list[str], titles: str | tuple[str, ...]) -> list[str]:
    """The lines of a `##` section, without its title or the next section."""
    variants = (titles,) if isinstance(titles, str) else titles
    title = next((variant for variant in variants if variant in lines), None)
    if title is None:
        return []
    start = lines.index(title) + 1
    for index, line in enumerate(lines[start:], start):
        if line.startswith("## "):
            return lines[start:index]
    return lines[start:]


def declared_in_readme(text: str) -> Declared:
    """What the README tables declare: books, skills, agents, commands."""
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
    """A minimal, conforming kit that each test degrades by one notch."""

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
            "CC BY-SA 4.0\nDigests are excluded from this license.\n",
            encoding="utf-8",
        )
        docs = self.root / verify_kit.DOCS_ROOT
        docs.mkdir(parents=True)
        (docs / "skills-map.md").write_text("# Map\n", encoding="utf-8")
        (docs / "README.md").write_text("# Installed kit\n", encoding="utf-8")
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
                    "Source: https://github.com/gethamster/skills — see UPSTREAM.md.\n",
                    encoding="utf-8",
                )
                (folder / "UPSTREAM.md").write_text(
                    "https://github.com/gethamster/skills\n", encoding="utf-8"
                )
                continue
            (folder / "SKILL.md").write_text(
                f"---\nname: {skill}\ndescription: {DESCRIPTION}\n---\n"
                "Full reference: see the kit documents.\n",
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
        """The routing table cites every expected skill, agent and command."""
        names = (
            sorted(verify_kit.EXPECTED_SKILLS)
            + sorted(verify_kit.EXPECTED_AGENTS)
            + [f"/{c}" for c in sorted(verify_kit.EXPECTED_COMMANDS)]
        )
        lines = ["# Routing", ""] + [f"- `{n}`" for n in names if n != omit]
        (self.root / verify_kit.ROUTING_DOC).write_text("\n".join(lines) + "\n", encoding="utf-8")

    def reindex(self, book: str) -> None:
        """Rewrite a book's index from the files actually present."""
        folder = self.root / verify_kit.DOCS_ROOT / book
        names = sorted(p.name for p in folder.glob("*.md") if p.name != "00-index.md")
        lines = ["# Index", "", f"**Source**: PDF of {BOOK_PAGE_COUNT} pages", ""]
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
        """The kit is refused for exactly one reason, with exit code 1."""
        run = self.run_kit()
        self.assertEqual(1, run.status)
        self.assertEqual([failure], run.failures)


class TestPagination(KitFixture):
    def test_rejects_citation_beyond_declared_pages(self) -> None:
        self.add_doc("tdd", "01-violation.md", "See p. 101.\n")

        self.assert_rejected(
            f"[pagination] {verify_kit.DOCS_ROOT}/tdd/01-violation.md: p. 101 > 100 declared pages"
        )

    def test_bounds_a_page_range_by_its_last_page(self) -> None:
        self.add_doc("tdd", "01-range.md", "See p. 99-101.\n")

        self.assert_rejected(
            f"[pagination] {verify_kit.DOCS_ROOT}/tdd/01-range.md: p. 101 > 100 declared pages"
        )


class TestIndex(KitFixture):
    def test_rejects_unindexed_file(self) -> None:
        (self.root / verify_kit.DOCS_ROOT / "tdd" / "01-forgotten.md").write_text(
            "See p. 1.\n", encoding="utf-8"
        )

        self.assert_rejected(
            f"[index] {verify_kit.DOCS_ROOT}/tdd/00-index.md does not index: 01-forgotten.md"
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
            "  does: do something\n"
            "  check: none\n"
            "  gate: human:dev\n"
            "  sees: the result\n"
            "  pass: stop:finished\n"
            "  fail: stop:finished\n"
            "\n"
            "stop finished\n"
            "  event: the result looks good\n"
            "```\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[graphs] {verify_kit.DOCS_ROOT}/broken.md: [x] stop \"finished\": "
            "the event must be a backticked command or human:role, "
            "not \"the result looks good\""
        )


class TestSkillsMap(KitFixture):
    def test_rejects_agent_missing_from_map(self) -> None:
        (self.root / verify_kit.DOCS_ROOT / "skills-map.md").write_text(
            "# Map\n\n"
            "## Provided agents\n\n"
            "| Agent | Mode | Owns |\n"
            "|---|---|---|\n"
            "| `domain-modeler` | primary | |\n"
            "| `tdd-pair` | primary | |\n"
            "| `tdd-worker` | subagent | |\n"
            "| `code-reviewer` | subagent | |\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[map] {verify_kit.DOCS_ROOT}/skills-map.md: "
            "\"loop-engineer\" missing from \"Provided agents\""
        )


class TestFrontmatter(KitFixture):
    def test_rejects_skill_name_not_matching_folder(self) -> None:
        (self.root / "skills/clean-code/SKILL.md").write_text(
            f"---\nname: clean-codex\ndescription: {DESCRIPTION}\n---\n"
            "Full reference: see the kit documents.\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[frontmatter] skills/clean-code/SKILL.md: "
            "name \"clean-codex\" != folder \"clean-code\""
        )

    def test_rejects_short_skill_description(self) -> None:
        (self.root / "skills/clean-code/SKILL.md").write_text(
            "---\nname: clean-code\ndescription: Too short.\n---\n"
            "Full reference: see the kit documents.\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[frontmatter] skills/clean-code/SKILL.md: "
            "description missing or too short to trigger the skill"
        )

    def test_rejects_invalid_agent_mode(self) -> None:
        (self.root / "agents/domain-modeler.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nmode: sometimes\n---\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[frontmatter] agents/domain-modeler.md: invalid mode \"sometimes\""
        )

    def test_rejects_command_without_description(self) -> None:
        (self.root / "commands/refine-us.md").write_text(
            "---\nname: refine-us\n---\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[frontmatter] commands/refine-us.md: description missing or too short"
        )

    def test_rejects_short_command_description(self) -> None:
        (self.root / "commands/refine-us.md").write_text(
            "---\ndescription: Too short.\n---\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[frontmatter] commands/refine-us.md: description missing or too short"
        )

    def test_rejects_command_without_frontmatter(self) -> None:
        (self.root / "commands/refine-us.md").write_text(
            "No frontmatter.\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[frontmatter] commands/refine-us.md: frontmatter missing or unclosed"
        )


class TestCanonicalPurity(KitFixture):
    """The source carries no host field: projection remains a projection."""

    def test_rejects_a_host_field_in_a_source_agent(self) -> None:
        (self.root / "agents/code-reviewer.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nmode: subagent\npermission:\n  edit: deny\n---\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[frontmatter] agents/code-reviewer.md: "
            "host field \"permission\" in the canonical source"
        )

    def test_rejects_an_unknown_access_capability(self) -> None:
        (self.root / "agents/domain-modeler.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nmode: primary\naccess: write-anywhere\n---\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[frontmatter] agents/domain-modeler.md: unknown access \"write-anywhere\""
        )

    def test_rejects_an_unknown_isolation_capability(self) -> None:
        (self.root / "commands/refine-us.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nisolation: sandbox\n---\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[frontmatter] commands/refine-us.md: unknown isolation \"sandbox\""
        )

    def test_accepts_the_child_isolation_capability(self) -> None:
        (self.root / "commands/refine-us.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nisolation: child\n---\n", encoding="utf-8"
        )

        self.assertEqual(0, verify_kit.run(self.root, quiet=True))


class TestTargets(KitFixture):
    """A target without a valid manifest would make the build silently empty."""

    def test_rejects_a_kit_without_any_target(self) -> None:
        shutil.rmtree(self.root / verify_kit.TARGETS_ROOT)

        self.assert_rejected(f"[targets] no manifest in {verify_kit.TARGETS_ROOT}/")

    def test_rejects_a_target_without_a_docs_path(self) -> None:
        path = self.root / verify_kit.TARGETS_ROOT / "test.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        del data["paths"]["docs"]
        path.write_text(json.dumps(data), encoding="utf-8")

        self.assert_rejected(
            f"[targets] {verify_kit.TARGETS_ROOT}/test.json: path \"docs\" missing"
        )

    def test_rejects_non_object_capabilities(self) -> None:
        path = self.root / verify_kit.TARGETS_ROOT / "test.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["capabilities"] = ["agent"]
        path.write_text(json.dumps(data), encoding="utf-8")

        self.assert_rejected(
            f"[targets] {verify_kit.TARGETS_ROOT}/test.json: "
            "\"capabilities\" must be a JSON object"
        )

    def test_rejects_an_empty_capability_name(self) -> None:
        path = self.root / verify_kit.TARGETS_ROOT / "test.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["capabilities"] = {"": None}
        path.write_text(json.dumps(data), encoding="utf-8")

        self.assert_rejected(
            f"[targets] {verify_kit.TARGETS_ROOT}/test.json: "
            "invalid capability in \"capabilities\""
        )

    def test_rejects_a_capability_agent_that_is_neither_string_nor_null(self) -> None:
        path = self.root / verify_kit.TARGETS_ROOT / "test.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["capabilities"] = {"review:code": 42}
        path.write_text(json.dumps(data), encoding="utf-8")

        self.assert_rejected(
            f"[targets] {verify_kit.TARGETS_ROOT}/test.json: "
            "\"capabilities.review:code\" must name an agent or be null"
        )

    def test_rejects_a_manifest_the_readme_does_not_declare(self) -> None:
        (self.root / "README.md").write_text(
            "# Kit\n\n## Targets and build\n\n| Target | Skills |\n|---|---|\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[targets] README.md: target \"test\" missing from the \"Targets and build\" table"
        )

    def test_rejects_a_readme_target_without_a_manifest(self) -> None:
        (self.root / "README.md").write_text(
            "# Kit\n\n## Targets and build\n\n| Target | Skills |\n|---|---|\n"
            "| `test` | x |\n| `phantom` | y |\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[targets] README.md: target \"phantom\" declared without a manifest in {verify_kit.TARGETS_ROOT}/"
        )


class TestReferences(KitFixture):
    def test_rejects_unresolved_doc_path(self) -> None:
        (self.root / "README.md").write_text("# Kit\n\nSee `docs/absent/`.\n", encoding="utf-8")

        self.assert_rejected("[reference] README.md: \"docs/absent/\" does not resolve")


class TestProjectOutputs(KitFixture):
    def test_accepts_a_reference_to_a_project_output_folder(self) -> None:
        (self.root / "README.md").write_text("# Kit\n\nWrites to `docs/us/`.\n", encoding="utf-8")

        run = self.run_kit()

        self.assertEqual(0, run.status)
        self.assertEqual([], run.failures)

    def test_accepts_a_reference_to_the_architecture_survey(self) -> None:
        (self.root / "README.md").write_text(
            "# Kit\n\nWrites to `docs/architecture/survey.md`.\n", encoding="utf-8"
        )

        run = self.run_kit()

        self.assertEqual(0, run.status)
        self.assertEqual([], run.failures)


class TestDocsLayout(KitFixture):
    """Docs live under `docs/agent-kit/`, as in a host project."""

    def test_accepts_a_reference_to_docs_under_agent_kit(self) -> None:
        path = self.root / "skills/clean-code/SKILL.md"
        path.write_text(
            f"---\nname: clean-code\ndescription: {DESCRIPTION}\n---\n"
            "Full reference: `docs/agent-kit/tdd/`.\n",
            encoding="utf-8",
        )

        self.assertEqual(0, self.run_kit().status)

    def test_rejects_an_unresolved_reference_under_agent_kit(self) -> None:
        path = self.root / "skills/clean-code/SKILL.md"
        path.write_text(
            f"---\nname: clean-code\ndescription: {DESCRIPTION}\n---\n"
            "Full reference: `docs/agent-kit/absent/`.\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[reference] skills/clean-code/SKILL.md: \"docs/agent-kit/absent/\" does not resolve"
        )


class TestDelegations(KitFixture):
    def test_rejects_unknown_delegation(self) -> None:
        path = self.root / "skills/clean-code/SKILL.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "Delegate to `ddd-ghost`.\n", encoding="utf-8"
        )

        self.assert_rejected(
            "[delegation] skills/clean-code/SKILL.md: "
            "\"ddd-ghost\" does not exist in the kit"
        )


class TestAgentSkills(KitFixture):
    def test_rejects_skill_loaded_by_agent_but_missing_from_readme(self) -> None:
        (self.root / "README.md").write_text(
            "## The agents\n\n| Agent | Mode | Role | Skills loaded |\n|---|---|---|---|\n"
            "| `tdd-pair` | primary | Loop | `tdd-by-example` |\n",
            encoding="utf-8",
        )
        path = self.root / "agents/tdd-pair.md"
        path.write_text(path.read_text(encoding="utf-8") + "Loads `clean-code`.\n", encoding="utf-8")

        self.assert_rejected(
            "[agents] agents/tdd-pair.md loads \"clean-code\" "
            "but the README does not declare it in \"The agents\""
        )

    def test_accepts_a_wildcard_declaration_in_readme(self) -> None:
        (self.root / "README.md").write_text(
            "## The agents\n\n| Agent | Mode | Role | Skills loaded |\n|---|---|---|---|\n"
            "| `code-reviewer` | subagent | Reviews | `ddd-*` |\n",
            encoding="utf-8",
        )
        path = self.root / "agents/code-reviewer.md"
        path.write_text(path.read_text(encoding="utf-8") + "Loads `ddd-tactical`.\n", encoding="utf-8")

        run = self.run_kit()

        self.assertEqual(0, run.status)
        self.assertEqual([], run.failures)


class TestImportedSkills(KitFixture):
    """An imported skill carries its provenance, and the guardrail checks it."""

    def imported_skill(self) -> str:
        if not verify_kit.IMPORTED_SKILLS:
            self.skipTest("no imported skill: provenance tracking has nothing to check")
        return sorted(verify_kit.IMPORTED_SKILLS)[0]

    def test_rejects_imported_skill_without_upstream_file(self) -> None:
        skill = self.imported_skill()
        (self.root / f"skills/{skill}/UPSTREAM.md").unlink()

        self.assert_rejected(
            f"[structure] skills/{skill}/UPSTREAM.md "
            "missing (provenance mandatory for an imported skill)"
        )

    def test_rejects_imported_skill_that_does_not_name_its_source(self) -> None:
        skill = self.imported_skill()
        path = self.root / f"skills/{skill}/SKILL.md"
        path.write_text(
            f"---\nname: {skill}\ndescription: {DESCRIPTION}\n---\n"
            "See UPSTREAM.md.\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[import] skills/{skill}/SKILL.md: "
            "does not name the upstream source"
        )

    def test_accepts_an_imported_skill_with_provenance(self) -> None:
        run = self.run_kit()

        self.assertEqual(0, run.status)
        self.assertEqual([], run.failures)


class TestRegistries(KitFixture):
    def test_rejects_skill_missing_from_the_skills_map(self) -> None:
        owners = [skill for skill in sorted(verify_kit.EXPECTED_SKILLS) if skill != "clean-code"]
        rows = "\n".join(f"| `{skill}` | question | owns | delegates |" for skill in owners)
        (self.root / verify_kit.DOCS_ROOT / "skills-map.md").write_text(
            f"{verify_kit.MAP_OWNERS[0]}\n\n| Skill | Question | Owns | Delegates |\n|---|---|---|---|\n{rows}\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[map] {verify_kit.DOCS_ROOT}/skills-map.md: "
            "\"clean-code\" missing from \"Who owns what\""
        )

    def test_rejects_readme_provenance_missing_a_book(self) -> None:
        (self.root / "README.md").write_text(
            f"{verify_kit.README_PROVENANCE[0]}\n\n| Book | Source | Pagination |\n|---|---|---|\n"
            "| One | PDF | PDF page |\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            f"[provenance] README.md: 1 source(s) declared "
            f"for {len(verify_kit.EXPECTED_BOOKS)} books"
        )


class TestStructure(KitFixture):
    def test_rejects_missing_skill(self) -> None:
        shutil.rmtree(self.root / "skills/clean-code")

        self.assert_rejected("[structure] expected skill missing: clean-code")


class TestBudgets(KitFixture):
    def _skill(self, name: str, description: str = DESCRIPTION, body: str = "") -> None:
        (self.root / "skills" / name / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: {description}\n---\n"
            f"Full reference: see the kit documents.\n{body}",
            encoding="utf-8",
        )

    def test_rejects_a_skill_description_over_the_budget(self) -> None:
        long = "x" * (verify_kit.MAX_SKILL_DESCRIPTION_CHARS + 1)
        self._skill("clean-code", long)

        self.assert_rejected(
            f"[budget] skills/clean-code/SKILL.md: description is {len(long)} characters "
            f"(cap {verify_kit.MAX_SKILL_DESCRIPTION_CHARS}); references belong in the skills map"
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

        self.assert_rejected(f"[routing] {verify_kit.ROUTING_DOC}: skill \"resilience\" missing")

    def test_rejects_a_routing_table_over_the_budget(self) -> None:
        with (self.root / verify_kit.ROUTING_DOC).open("a", encoding="utf-8") as handle:
            handle.write("x" * verify_kit.MAX_ROUTING_BYTES)

        run = self.run_kit()
        self.assertEqual(1, run.status)
        self.assertIn(f"[budget] {verify_kit.ROUTING_DOC}", run.failures[0])


class TestIncompleteKit(KitFixture):
    def test_reports_missing_docs_root_without_crashing(self) -> None:
        shutil.rmtree(self.root / verify_kit.DOCS_ROOT)

        self.assert_rejected(f"[structure] {verify_kit.DOCS_ROOT} missing")

    def test_reports_missing_installed_readme_without_crashing(self) -> None:
        (self.root / verify_kit.DOCS_ROOT / "README.md").unlink()

        self.assert_rejected(f"[structure] {verify_kit.DOCS_ROOT}/README.md missing")


class TestLicence(KitFixture):
    def test_rejects_a_docs_licence_that_covers_the_digests(self) -> None:
        (self.root / "LICENSE-docs").write_text(
            "The texts are under CC BY-SA 4.0.\n", encoding="utf-8"
        )

        self.assert_rejected("[license] LICENSE-docs: digests are not excluded")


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
            "references",
            "index",
            "delegations",
            "targets",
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

        self.assertTrue("## License" in readme or "## Licence" in readme)
        self.assertIn("CC BY-SA 4.0", readme)


class TestReviewFindingsContract(unittest.TestCase):
    """The JSON findings contract is declared by the docs and by the reviewer agent."""

    FIELDS = (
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
    SEVERITIES = ("blocking", "major", "minor", "nit")
    KINDS = ("behavior", "structure", "nit")
    CATEGORIES = ("behaviour", "architecture", "scope", "spec-gap", "debt", "test-debt")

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
            "${finding.location}",
        ):
            self.assertIn(marker, self.doc, f"review-findings.md: \"{marker}\" missing")
        for pattern, label in (
            (r"\$\{finding\.<[^>]+>\}", "finding field placeholder"),
            (r"bloc absent|(?:missing|absent|no)\s+(?:findings\s+)?block", "missing block"),
            (r"invalide|invalid", "invalid block"),
        ):
            self.assertRegex(
                self.doc,
                re.compile(pattern, re.IGNORECASE),
                f"review-findings.md: {label} missing",
            )
        for field in self.FIELDS:
            self.assertIn(f"`{field}`", self.doc, f"review-findings.md: field \"{field}\" missing")
        for value in self.SEVERITIES + self.KINDS + self.CATEGORIES:
            self.assertIn(f"`{value}`", self.doc, f"review-findings.md: value \"{value}\" missing")

    def test_the_code_reviewer_requires_the_findings_block(self) -> None:
        for marker in (
            "review-findings.md",
            "```findings",
            "schema_version",
            "artifact",
            "grid",
            "${finding.location}",
        ):
            self.assertIn(marker, self.agent, f"code-reviewer.md: \"{marker}\" missing")
        for pattern, label in (
            (r"\$\{finding\.<[^>]+>\}", "finding field placeholder"),
        ):
            self.assertRegex(
                self.agent,
                re.compile(pattern),
                f"code-reviewer.md: {label} missing",
            )
        for field in self.FIELDS:
            self.assertIn(f"`{field}`", self.agent, f"code-reviewer.md: field \"{field}\" missing")
        for value in self.SEVERITIES + self.KINDS + self.CATEGORIES:
            self.assertIn(value, self.agent, f"code-reviewer.md: value \"{value}\" missing")
        self.assertLessEqual(
            len((verify_kit.ROOT / verify_kit.AGENTS_ROOT / "code-reviewer.md").read_bytes()),
            verify_kit.MAX_AGENT_BYTES,
        )

    def test_the_documented_examples_are_valid_v1_payloads(self) -> None:
        blocks = re.findall(r"^```findings\r?\n(.*?)\r?\n```$", self.doc, re.M | re.S)
        self.assertTrue(blocks, "review-findings.md: no findings example")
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
        self.assertTrue(saw_finding, "review-findings.md: example without finding")


class TestReadmeContract(unittest.TestCase):
    """Repository contract: the README and the guardrail constants cannot drift."""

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

        self.assertTrue(flow, "README.md: \"Complete flow\" line missing")
        self.assertIn("`code-reviewer`", flow)
        self.assertIn("`/sync-docs`", flow)
        self.assertLess(flow.index("`code-reviewer`"), flow.index("`/sync-docs`"))

    def test_every_command_names_its_next_step(self) -> None:
        next_step = re.compile(
            r"^(#{2,3} |\*\*)(Next step|First step)", re.M
        )
        exempt = {"route"}

        for name in sorted(verify_kit.EXPECTED_COMMANDS - exempt):
            path = verify_kit.ROOT / verify_kit.COMMANDS_ROOT / f"{name}.md"
            text = path.read_text(encoding="utf-8")

            self.assertRegex(text, next_step, f"/{name}: no \"Next step\" section")

    def test_us_index_carries_a_stage_column_that_later_commands_update(self) -> None:
        commands = verify_kit.ROOT / verify_kit.COMMANDS_ROOT
        backlog = (commands / "backlog.md").read_text(encoding="utf-8")

        self.assertIn("ID / capability / level / horizon / stage / verdict", backlog)
        for value in ("`/refine-us`", "`tdd-pair`", "`/verify-us`", "`/sync-docs`", "`delivered`"):
            self.assertIn(value, backlog)
        for name in ("refine-us", "verify-us", "sync-docs"):
            text = (commands / f"{name}.md").read_text(encoding="utf-8")
            self.assertIn("`Stage`", text, f"/{name}: does not say which Stage value to write")

    def test_verify_us_writes_its_report_by_default_and_points_to_it(self) -> None:
        text = (verify_kit.ROOT / verify_kit.COMMANDS_ROOT / "verify-us.md").read_text(encoding="utf-8")

        self.assertIn("**By default**, write the full report to `docs/us/verification/NN-<slug>.md`", text)
        self.assertIn("Report written:", text)
        self.assertNotIn("If the user asks for a file", text)

    def test_po_validation_is_a_named_and_dated_gesture(self) -> None:
        commands = verify_kit.ROOT / verify_kit.COMMANDS_ROOT
        for name in ("backlog", "refine-us"):
            text = (commands / f"{name}.md").read_text(encoding="utf-8")
            self.assertTrue(
                "**Validated by**" in text,
                f"/{name}: validation gesture missing",
            )

        example = (verify_kit.ROOT / verify_kit.DOCS_ROOT / "examples" / "02-user-story.md").read_text(encoding="utf-8")
        self.assertRegex(example, r"\*\*Validated by\*\*\s*:\s*.+, \d{4}-\d{2}-\d{2}")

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
            self.assertTrue(flows, f"{relative}: no flow line")
            for line in flows:
                seen = [name for name in chain.findall(line) if name in nodes]
                self.assertIn("design-gate", seen, f"{relative}: design-gate missing from \"{line[:60]}\"")
                self.assertEqual(
                    sorted(dict.fromkeys(seen), key=nodes.index),
                    list(dict.fromkeys(seen)),
                    f"{relative}: order differs from the graph in \"{line[:60]}\"",
                )

    def test_code_reviewer_hands_off_to_sync_docs(self) -> None:
        text = (verify_kit.ROOT / "agents" / "code-reviewer.md").read_text(encoding="utf-8")

        self.assertIn("/sync-docs", text)


class TestGraphWrapperCommand(unittest.TestCase):
    """The `/graph` command is a thin wrapper wired to the `loop-engineer` agent."""

    def test_graph_command_declares_agent_and_defers_method_to_loop_engineer(self) -> None:
        """Given the kit ships `/graph` as a thin wrapper on the `loop-engineer` agent,
        When the test reads the command,
        Then its frontmatter carries `agent: loop-engineer`, its body points to
        the agent's method and to the `agent-harness` skill without copying them, and
        its output announces a proposal to validate that is not executed."""
        path = verify_kit.ROOT / verify_kit.COMMANDS_ROOT / "graph.md"
        text = path.read_text(encoding="utf-8")
        meta = verify_kit.frontmatter(path)

        self.assertIsNotNone(meta, "commands/graph.md: frontmatter missing or unclosed")
        body = text.split("\n---\n", 1)[1]
        self.assertEqual("loop-engineer", meta.get("agent"))
        self.assertIn("agent-harness", body)
        self.assertRegex(
            body,
            r"(?i)(method|rules).{0,100}loop-engineer|loop-engineer.{0,100}(method|rules)",
            "commands/graph.md: does not point to the loop-engineer agent's method",
        )
        self.assertNotIn("## Steps", body, "commands/graph.md: the method is copied")
        self.assertNotIn("Reformulate the goal", body, "commands/graph.md: the method is copied")
        self.assertRegex(body, r"(?i)proposal.{0,200}validat|validat.{0,200}proposal")
        self.assertRegex(
            body,
            r"(?i)(does not execute it|without executing it|never executes it)",
        )


class TestCommandAgent(KitFixture):
    """A command only references an agent known to the kit."""

    def test_rejects_a_command_referencing_an_unknown_agent(self) -> None:
        """Given a kit command whose frontmatter references `agent: ghost`,
        When `scripts/verify-kit.py` checks commands,
        Then it rejects the unknown agent with a `[frontmatter]` problem naming
        the command and the agent."""
        path = self.root / "commands/refine-us.md"
        path.write_text(
            f"---\ndescription: {DESCRIPTION}\nagent: ghost\n---\n",
            encoding="utf-8",
        )

        self.assert_rejected(
            "[frontmatter] commands/refine-us.md: unknown agent \"ghost\""
        )

    def test_accepts_a_command_referencing_a_known_agent(self) -> None:
        """Given a command carrying `agent: loop-engineer`,
        When `scripts/verify-kit.py` checks commands,
        Then the command remains accepted."""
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
