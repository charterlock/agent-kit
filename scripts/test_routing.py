"""Guardrail for the routing harness: valid cases, coverage, honest score."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "evals" / "routing"))

import score_routing  # noqa: E402


class TestRoutingCases(unittest.TestCase):
    def setUp(self) -> None:
        self.cases = score_routing.load_cases()
        self.catalog = score_routing.load_catalog()

    def test_real_case_set_is_valid(self) -> None:
        self.assertEqual([], score_routing.validate(self.cases, self.catalog))

    def test_every_catalog_entry_has_a_case(self) -> None:
        covered = {
            (case["expected"]["kind"], case["expected"]["name"])
            for case in self.cases
        }
        missing = [
            (entry["kind"], entry["name"])
            for entry in self.catalog
            if (entry["kind"], entry["name"]) not in covered
        ]

        self.assertEqual([], missing)

    def test_scores_an_exact_answer_and_a_miss(self) -> None:
        cases = [
            {
                "id": "a",
                "prompt": "x",
                "expected": {"kind": "skill", "name": "clean-code"},
            },
            {
                "id": "b",
                "prompt": "y",
                "expected": {"kind": "none", "name": "none"},
            },
        ]
        answers = {
            "a": {"choice": "clean-code", "kind": "skill"},
            "b": "refactoring",
        }

        rows = score_routing.score(cases, answers)

        self.assertEqual(["ok", "miss"], [row["status"] for row in rows])
        self.assertTrue(rows[0]["exact"])
        self.assertFalse(rows[1]["exact"])

    def test_rejects_duplicate_ids(self) -> None:
        cases = [
            {
                "id": "a",
                "prompt": "x",
                "expected": {"kind": "none", "name": "none"},
            },
            {
                "id": "a",
                "prompt": "y",
                "expected": {"kind": "none", "name": "none"},
            },
        ]

        problems = score_routing.validate(cases, [])

        self.assertTrue(any("duplicate" in problem for problem in problems))


class TestRoutingDoc(unittest.TestCase):
    """The routing doc tells the human in the UI and the tooled call what to pick."""

    def setUp(self) -> None:
        self.text = (ROOT / "docs" / "agent-kit" / "routing.md").read_text(
            encoding="utf-8"
        )
        self.blocks = [
            block.lower()
            for block in re.split(r"\n\s*\n", self.text)
            if block.strip()
        ]

    def test_graph_distinguishes_human_ui_from_tooled_agent_call(self) -> None:
        # Given docs/agent-kit/routing.md,
        # When the test reads the documentation,
        # Then /graph is routed to the human in the UI and loop-engineer to the
        # tooled call, without copying the agent's method.
        graph_rows = [
            line.lower()
            for line in self.text.splitlines()
            if re.match(r"^\|\s*`/graph`\s*\|", line)
        ]
        self.assertEqual(1, len(graph_rows), "the doc does not have one /graph row")
        row = graph_rows[0]
        self.assertIn("human", row, "the /graph row does not name the human")
        self.assertRegex(row, r"\bui\b", "the /graph row does not mention the UI")

        agent_blocks = [block for block in self.blocks if "loop-engineer" in block]
        self.assertTrue(agent_blocks, "the doc does not mention the loop-engineer agent")
        self.assertTrue(
            any("tooled" in block for block in agent_blocks),
            "the doc does not say loop-engineer serves the tooled call",
        )

        for copied in (
            r"##\s+hard rules\b",
            r"###\s+(?:the\s+)?three inputs\b",
            r"##\s+response format\b",
        ):
            self.assertNotRegex(
                self.text, re.compile(copied, re.IGNORECASE), "the doc copies the method"
            )


class TestRunIndex(unittest.TestCase):
    """An undocumented run, or a documented one that does not exist, is evidence that lies."""

    def test_every_run_is_listed_and_every_link_resolves(self) -> None:
        runs = ROOT / "evals" / "routing" / "runs"
        readme = (ROOT / "evals" / "routing" / "README.md").read_text(encoding="utf-8")
        linked = set(re.findall(r"\]\(runs/([^/]+)/README\.md\)", readme))
        present = {path.name for path in runs.iterdir() if path.is_dir()}

        self.assertEqual(set(), present - linked, "run present but missing from the table")
        self.assertEqual(set(), linked - present, "run announced but missing from disk")
        for name in sorted(present):
            self.assertTrue((runs / name / "README.md").is_file(), name)


if __name__ == "__main__":
    unittest.main()
