"""Garde-fou du harness de routage : cas valides, couverture, score honnête."""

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

        self.assertTrue(any("dupliqué" in problem for problem in problems))


class TestRoutingDoc(unittest.TestCase):
    """La doc de routage dit à l'humain dans l'UI et à l'appel outillé quoi prendre."""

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
        # When le test lit la documentation,
        # Then /graph est routé pour l'humain dans l'UI et loop-engineer pour
        # l'appel outillé, sans recopier la méthode de l'agent.
        graph_blocks = [block for block in self.blocks if "/graph" in block]
        self.assertTrue(graph_blocks, "la doc ne route pas /graph")
        self.assertTrue(
            any(
                "humain" in block and re.search(r"\bui\b", block)
                for block in graph_blocks
            ),
            "la doc ne dit pas que /graph sert à l'humain dans l'UI",
        )

        agent_blocks = [block for block in self.blocks if "loop-engineer" in block]
        self.assertTrue(agent_blocks, "la doc ne cite pas l'agent loop-engineer")
        self.assertTrue(
            any("outill" in block for block in agent_blocks),
            "la doc ne dit pas que loop-engineer sert à l'appel outillé",
        )

        for copied in ("## règles dures", "### les trois entrées", "## format de réponse"):
            self.assertNotIn(copied, self.text.lower(), "la doc recopie la méthode")


class TestRunIndex(unittest.TestCase):
    """Un run non documenté, ou documenté sans exister, est une preuve qui ment."""

    def test_every_run_is_listed_and_every_link_resolves(self) -> None:
        runs = ROOT / "evals" / "routing" / "runs"
        readme = (ROOT / "evals" / "routing" / "README.md").read_text(encoding="utf-8")
        linked = set(re.findall(r"\]\(runs/([^/]+)/README\.md\)", readme))
        present = {path.name for path in runs.iterdir() if path.is_dir()}

        self.assertEqual(set(), present - linked, "run présent mais absent du tableau")
        self.assertEqual(set(), linked - present, "run annoncé mais absent du disque")
        for name in sorted(present):
            self.assertTrue((runs / name / "README.md").is_file(), name)


if __name__ == "__main__":
    unittest.main()
