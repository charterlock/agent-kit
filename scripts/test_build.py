"""Tests for `build.py` — the per-host projection is itself guarded.

    python3 -m unittest discover -s scripts -p 'test_*.py'

Like `test_verify_kit.py`, these tests have no dependencies: `unittest` only.
"""

from __future__ import annotations

import importlib.util
import json
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT = Path(__file__).with_name("build.py")
_spec = importlib.util.spec_from_file_location("build_kit", SCRIPT)
build_kit = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build_kit)

DESCRIPTION = "Long enough description to trigger the skill correctly."

V1 = {
    "name": "opencode-v1",
    "paths": {
        "skills": ".opencode/skill/{name}/SKILL.md",
        "agents": ".opencode/agent/{name}.md",
        "commands": ".opencode/command/{name}.md",
        "docs": "docs/agent-kit",
    },
    "frontmatter": {
        "skills": ["name", "description"],
        "agents": ["description", "mode"],
        "commands": ["description"],
    },
    "access": {
        "read-only": {"permission": {"edit": "deny", "bash": "deny", "webfetch": "deny"}}
    },
    "isolation": {"child": {"subtask": "true"}},
}

V2 = {
    "name": "opencode-v2",
    "paths": {
        "skills": ".opencode/skills/{name}/SKILL.md",
        "agents": ".opencode/agents/{name}.md",
        "commands": ".opencode/commands/{name}.md",
        "docs": "docs/agent-kit",
    },
    "frontmatter": {
        "skills": ["name", "description"],
        "agents": ["description", "mode"],
        "commands": ["description"],
    },
    "access": {
        "read-only": {
            "permissions": [
                {"action": "edit", "resource": "*", "effect": "deny"},
                {"action": "shell", "resource": "*", "effect": "deny"},
            ]
        }
    },
    "isolation": {"child": {"subagent": "true"}},
}


class BuildFixture(unittest.TestCase):
    """A minimal canonical kit, two targets, no real host."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

        (self.root / "skills/clean-code").mkdir(parents=True)
        (self.root / "skills/clean-code/SKILL.md").write_text(
            f"---\nname: clean-code\ndescription: {DESCRIPTION}\n---\n\n# Clean code\n",
            encoding="utf-8",
        )
        (self.root / "skills/clean-code/reference.md").write_text("aide\n", encoding="utf-8")

        (self.root / "agents").mkdir()
        (self.root / "agents/reviewer.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nmode: subagent\naccess: read-only\n---\n\n"
            "# Reviewer\n",
            encoding="utf-8",
        )
        (self.root / "agents/writer.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nmode: primary\n---\n\n# Writer\n",
            encoding="utf-8",
        )

        (self.root / "commands").mkdir()
        (self.root / "commands/refine-us.md").write_text(
            f"---\ndescription: {DESCRIPTION}\n---\n\nStory: $ARGUMENTS\n",
            encoding="utf-8",
        )

        (self.root / "commands/verify-us.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nisolation: child\n---\n\nStory: $ARGUMENTS\n",
            encoding="utf-8",
        )

        (self.root / "docs/agent-kit/tdd").mkdir(parents=True)
        (self.root / "docs/agent-kit/tdd/00-index.md").write_text("# Index\n", encoding="utf-8")
        (self.root / "docs/agent-kit/README.md").write_text("# Installed kit\n", encoding="utf-8")

        (self.root / "targets").mkdir()
        for target in (V1, V2):
            (self.root / "targets" / f"{target['name']}.json").write_text(
                json.dumps(target), encoding="utf-8"
            )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def build(self, names: list[str] | None = None) -> list[Path]:
        return build_kit.build(root=self.root, names=names)

    def read(self, *parts: str) -> str:
        return (self.root / "dist").joinpath(*parts).read_text(encoding="utf-8")


class TestPaths(BuildFixture):
    def test_emits_each_target_layout(self) -> None:
        self.build()

        for path in (
            "opencode-v1/.opencode/skill/clean-code/SKILL.md",
            "opencode-v1/.opencode/agent/reviewer.md",
            "opencode-v1/.opencode/command/refine-us.md",
            "opencode-v2/.opencode/skills/clean-code/SKILL.md",
            "opencode-v2/.opencode/agents/reviewer.md",
            "opencode-v2/.opencode/commands/refine-us.md",
        ):
            self.assertTrue((self.root / "dist" / path).is_file(), path)

    def test_copies_the_docs_beside_the_host_folder(self) -> None:
        self.build()

        self.assertTrue((self.root / "dist/opencode-v2/docs/agent-kit/tdd/00-index.md").is_file())
        self.assertTrue((self.root / "dist/opencode-v2/docs/agent-kit/README.md").is_file())

    def test_copies_graph_check_beside_the_docs_when_present(self) -> None:
        (self.root / "scripts").mkdir()
        (self.root / "scripts/graph_check.py").write_text("# checker\n", encoding="utf-8")

        self.build()

        for target in ("opencode-v1", "opencode-v2"):
            with self.subTest(target=target):
                shipped = self.root / "dist" / target / "scripts" / "graph_check.py"
                self.assertEqual("# checker\n", shipped.read_text(encoding="utf-8"))

    def test_does_not_ship_the_repository_readme(self) -> None:
        (self.root / "README.md").write_text("# Repository\n", encoding="utf-8")

        self.build()

        self.assertFalse((self.root / "dist/opencode-v2/README.md").exists())
        self.assertEqual("# Installed kit\n", self.read("opencode-v2/docs/agent-kit/README.md"))

    def test_copies_supporting_files_of_a_skill(self) -> None:
        self.build()

        self.assertTrue(
            (self.root / "dist/opencode-v2/.opencode/skills/clean-code/reference.md").is_file()
        )

    def test_a_single_target_can_be_built(self) -> None:
        built = self.build(names=["opencode-v2"])

        self.assertEqual(["opencode-v2"], [path.name for path in built])
        self.assertFalse((self.root / "dist/opencode-v1").exists())


class TestProjection(BuildFixture):
    def test_keeps_the_skill_frontmatter_and_drops_the_capability(self) -> None:
        self.build()

        text = self.read("opencode-v2/.opencode/skills/clean-code/SKILL.md")

        self.assertIn("name: clean-code", text)
        self.assertIn(f"description: {DESCRIPTION}", text)
        self.assertNotIn("access:", text)

    def test_v1_emits_a_permission_mapping(self) -> None:
        self.build()

        text = self.read("opencode-v1/.opencode/agent/reviewer.md")

        self.assertIn("permission:\n  edit: deny\n  bash: deny\n  webfetch: deny\n---", text)
        self.assertNotIn("access:", text)

    def test_v2_emits_an_ordered_permission_list(self) -> None:
        self.build()

        text = self.read("opencode-v2/.opencode/agents/reviewer.md")

        self.assertIn(
            'permissions:\n  - action: edit\n    resource: "*"\n    effect: deny\n'
            '  - action: shell\n    resource: "*"\n    effect: deny\n---',
            text,
        )

    def test_an_agent_without_capability_gets_no_permission_block(self) -> None:
        self.build()

        self.assertNotIn("permissions:", self.read("opencode-v2/.opencode/agents/writer.md"))
        self.assertNotIn("permission:", self.read("opencode-v2/.opencode/agents/writer.md"))

    def test_v2_translates_isolation_to_a_background_child(self) -> None:
        self.build()

        text = self.read("opencode-v2/.opencode/commands/verify-us.md")

        self.assertIn("subagent: true\n---", text)
        self.assertNotIn("isolation:", text)

    def test_v1_translates_isolation_to_a_subtask(self) -> None:
        self.build()

        text = self.read("opencode-v1/.opencode/command/verify-us.md")

        self.assertIn("subtask: true\n---", text)
        self.assertNotIn("isolation:", text)

    def test_a_command_without_isolation_runs_in_the_current_session(self) -> None:
        self.build()

        text = self.read("opencode-v2/.opencode/commands/refine-us.md")

        self.assertNotIn("subagent", text)
        self.assertNotIn("subtask", text)

    def test_the_body_is_copied_verbatim(self) -> None:
        self.build()

        self.assertTrue(
            self.read("opencode-v2/.opencode/commands/refine-us.md").endswith("Story: $ARGUMENTS\n")
        )

    def test_the_source_is_not_modified(self) -> None:
        before = (self.root / "agents/reviewer.md").read_bytes()

        self.build()

        self.assertEqual(before, (self.root / "agents/reviewer.md").read_bytes())

    def test_projects_the_agent_field_of_commands_to_both_targets(self) -> None:
        """Given a command carrying agent: loop-engineer and targets that
        declare projecting that field, When build.py projects the commands,
        Then the delivered frontmatter carries agent: loop-engineer and a
        command without an agent is still built without error."""
        for target in (V1, V2):
            manifest = self.root / "targets" / f"{target['name']}.json"
            data = json.loads(manifest.read_text(encoding="utf-8"))
            data["frontmatter"]["commands"] = ["description", "agent"]
            manifest.write_text(json.dumps(data), encoding="utf-8")

        (self.root / "commands/brief.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nagent: loop-engineer\n---\n\n"
            "Brief: $ARGUMENTS\n",
            encoding="utf-8",
        )

        try:
            self.build()
        except build_kit.BuildError as error:
            self.fail(f"a command without an agent must remain buildable: {error}")

        for path in (
            "opencode-v1/.opencode/command/brief.md",
            "opencode-v2/.opencode/commands/brief.md",
        ):
            with self.subTest(path=path):
                self.assertIn("agent: loop-engineer\n---", self.read(path))


class TestErrors(BuildFixture):
    def test_rejects_an_unknown_target(self) -> None:
        with self.assertRaises(build_kit.BuildError) as caught:
            self.build(names=["claude"])

        self.assertIn("unknown target(s): claude", str(caught.exception))

    def test_rejects_a_capability_the_target_does_not_translate(self) -> None:
        data = json.loads((self.root / "targets/opencode-v2.json").read_text())
        del data["access"]
        (self.root / "targets/opencode-v2.json").write_text(json.dumps(data), encoding="utf-8")

        with self.assertRaises(build_kit.BuildError) as caught:
            self.build(names=["opencode-v2"])

        self.assertIn('access "read-only" not translated', str(caught.exception))

    def test_rejects_an_isolation_the_target_does_not_translate(self) -> None:
        data = json.loads((self.root / "targets/opencode-v2.json").read_text())
        del data["isolation"]
        (self.root / "targets/opencode-v2.json").write_text(json.dumps(data), encoding="utf-8")

        with self.assertRaises(build_kit.BuildError) as caught:
            self.build(names=["opencode-v2"])

        self.assertIn('isolation "child" not translated', str(caught.exception))

    def test_rejects_a_missing_required_field(self) -> None:
        (self.root / "commands/refine-us.md").write_text("---\nname: refine-us\n---\n")

        with self.assertRaises(build_kit.BuildError) as caught:
            self.build(names=["opencode-v2"])

        self.assertIn("field(s) required", str(caught.exception))

    def test_rejects_a_malformed_manifest(self) -> None:
        (self.root / "targets/broken.json").write_text("{", encoding="utf-8")

        with self.assertRaises(build_kit.BuildError) as caught:
            self.build()

        self.assertIn("invalid JSON", str(caught.exception))

    def test_rejects_a_source_field_the_target_does_not_project(self) -> None:
        (self.root / "commands/refine-us.md").write_text(
            f"---\ndescription: {DESCRIPTION}\nlicense: MIT\n---\n\nStory: $ARGUMENTS\n",
            encoding="utf-8",
        )

        with self.assertRaises(build_kit.BuildError) as caught:
            self.build(names=["opencode-v2"])

        self.assertIn('not projected by "opencode-v2"', str(caught.exception))


class TestCheck(BuildFixture):
    def test_a_fresh_build_is_up_to_date(self) -> None:
        self.build()

        self.assertEqual([], build_kit.check(root=self.root))

    def test_reports_a_stale_dist(self) -> None:
        self.build()
        (self.root / "dist/opencode-v2/.opencode/skills/clean-code/SKILL.md").write_text(
            "---\nname: clean-code\n---\n", encoding="utf-8"
        )

        self.assertEqual(
            ["[dist] opencode-v2/.opencode/skills/clean-code/SKILL.md differs from source"],
            build_kit.check(root=self.root),
        )

    def test_reports_a_missing_dist(self) -> None:
        self.assertIn(
            "[dist] opencode-v1/ missing or empty: run the build",
            build_kit.check(root=self.root),
        )

    def test_a_fresh_install_is_up_to_date(self) -> None:
        self.build()
        build_kit.install(root=self.root, name="opencode-v2")

        self.assertEqual([], build_kit.check(root=self.root))

    def test_reports_a_stale_install(self) -> None:
        self.build()
        build_kit.install(root=self.root, name="opencode-v2")
        (self.root / ".opencode/skills/clean-code/SKILL.md").write_text(
            "---\nname: clean-code\n---\n", encoding="utf-8"
        )

        self.assertIn(
            "[install] .opencode/skills/clean-code/SKILL.md differs from dist/: rerun --install",
            build_kit.check(root=self.root),
        )

    def test_ignores_a_foreign_host_folder(self) -> None:
        self.build()
        (self.root / ".opencode").mkdir()
        (self.root / ".opencode/keep.md").write_text("x\n", encoding="utf-8")

        self.assertEqual([], build_kit.check(root=self.root))

    def test_ignores_the_host_gitignore_inside_the_install(self) -> None:
        self.build()
        build_kit.install(root=self.root, name="opencode-v2")
        (self.root / ".opencode/.gitignore").write_text("node_modules\n", encoding="utf-8")

        self.assertEqual([], build_kit.check(root=self.root))


class TestInstall(BuildFixture):
    def test_copies_the_host_folder_to_the_repository_root(self) -> None:
        self.build()

        installed = build_kit.install(root=self.root, name="opencode-v2")

        self.assertFalse(installed.is_symlink())
        self.assertTrue((installed / "skills/clean-code/SKILL.md").is_file())

    def test_replaces_a_previous_install(self) -> None:
        self.build()
        build_kit.install(root=self.root, name="opencode-v2")
        (self.root / ".opencode/stale.md").write_text("x\n", encoding="utf-8")

        build_kit.install(root=self.root, name="opencode-v2")

        self.assertFalse((self.root / ".opencode/stale.md").exists())

    def test_replaces_an_empty_directory_left_by_the_host(self) -> None:
        self.build()
        (self.root / ".opencode").mkdir()

        installed = build_kit.install(root=self.root, name="opencode-v2")

        self.assertTrue((installed / "skills/clean-code/SKILL.md").is_file())

    def test_refuses_to_overwrite_a_non_empty_directory_without_force(self) -> None:
        self.build()
        (self.root / ".opencode").mkdir()
        (self.root / ".opencode/keep.md").write_text("x\n", encoding="utf-8")

        with self.assertRaises(build_kit.BuildError) as caught:
            build_kit.install(root=self.root, name="opencode-v2")

        self.assertIn("refusing to overwrite without --force", str(caught.exception))

    def test_force_overwrites_a_non_empty_directory(self) -> None:
        self.build()
        (self.root / ".opencode").mkdir()
        (self.root / ".opencode/keep.md").write_text("x\n", encoding="utf-8")

        build_kit.install(root=self.root, name="opencode-v2", force=True)

        self.assertFalse((self.root / ".opencode/keep.md").exists())


class TestClean(BuildFixture):
    def test_removes_the_dist_and_the_installed_folder(self) -> None:
        self.build()
        build_kit.install(root=self.root, name="opencode-v2")

        build_kit.clean(root=self.root)

        self.assertFalse((self.root / "dist").exists())
        self.assertFalse((self.root / ".opencode").exists())

    def test_leaves_a_foreign_host_folder_alone(self) -> None:
        self.build()
        (self.root / ".opencode").mkdir()
        (self.root / ".opencode/keep.md").write_text("x\n", encoding="utf-8")

        build_kit.clean(root=self.root)

        self.assertTrue((self.root / ".opencode/keep.md").is_file())


class TestArchive(BuildFixture):
    def test_archives_the_overlay_from_its_root(self) -> None:
        self.build()

        written = build_kit.archive(root=self.root, names=["opencode-v2"])

        self.assertEqual([self.root / "dist/opencode-v2.zip"], written)
        with zipfile.ZipFile(written[0]) as bundle:
            names = set(bundle.namelist())
        self.assertIn(".opencode/skills/clean-code/SKILL.md", names)
        self.assertIn("docs/agent-kit/tdd/00-index.md", names)
        self.assertIn("docs/agent-kit/README.md", names)


class TestRealKit(unittest.TestCase):
    def test_builds_both_opencode_targets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            built = build_kit.build(root=build_kit.ROOT, dest=Path(tmp))

            self.assertEqual(["opencode-v1", "opencode-v2"], [path.name for path in built])
            self.assertTrue((built[0] / ".opencode/skill/ddd/SKILL.md").is_file())
            self.assertTrue((built[1] / ".opencode/skills/ddd/SKILL.md").is_file())
            self.assertTrue((built[1] / ".opencode/agents/code-reviewer.md").is_file())
            self.assertTrue((built[0] / ".opencode/command/start.md").is_file())
            self.assertTrue((built[1] / ".opencode/commands/start.md").is_file())
            self.assertTrue((built[1] / "docs/agent-kit/skills-map.md").is_file())
            self.assertTrue((built[1] / "docs/agent-kit/README.md").is_file())
            self.assertTrue((built[1] / "scripts/graph_check.py").is_file())
            self.assertEqual(
                (build_kit.ROOT / "scripts/graph_check.py").read_bytes(),
                (built[1] / "scripts/graph_check.py").read_bytes(),
            )

    def test_targets_declare_the_review_and_agent_capabilities(self) -> None:
        for name in ("opencode-v1", "opencode-v2"):
            with self.subTest(target=name):
                target = json.loads(
                    (build_kit.ROOT / "targets" / f"{name}.json").read_text(
                        encoding="utf-8"
                    )
                )
                capabilities = target.get("capabilities", {})
                self.assertEqual(
                    capabilities.get("review:code"), "code-reviewer"
                )
                self.assertIn("agent", capabilities)
                self.assertIsNone(capabilities["agent"])

    def test_targets_declare_the_agent_field_for_commands(self) -> None:
        """Given the v1/v2 manifests, When we read frontmatter.commands,
        Then each target declares projecting the commands' agent field."""
        for name in ("opencode-v1", "opencode-v2"):
            with self.subTest(target=name):
                target = json.loads(
                    (build_kit.ROOT / "targets" / f"{name}.json").read_text(
                        encoding="utf-8"
                    )
                )
                commands_fields = target.get("frontmatter", {}).get("commands", [])
                self.assertIn("agent", commands_fields)


if __name__ == "__main__":
    unittest.main()
