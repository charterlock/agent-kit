"""Tests de `evals/score.py` — le harness d'évaluation est lui-même gardé.

Le harness mesure si un skill améliore la sortie d'un agent ; ces tests
vérifient que la mécanique qui totalise les verdicts ne se trompe pas.

    python3 -m unittest discover -s scripts -p 'test_*.py'
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path

SCORE = Path(__file__).resolve().parent.parent / "evals" / "score.py"
_spec = importlib.util.spec_from_file_location("score", SCORE)
score = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(score)


def _task() -> dict:
    return {
        "id": "t-1",
        "name": "Tâche factice",
        "skill": "x",
        "prompt": "p",
        "rubric": [
            {"id": "a", "rule": "r1", "source": "s1"},
            {"id": "b", "rule": "r2", "source": "s2"},
        ],
    }


class TestTally(unittest.TestCase):
    def test_counts_pass_fail_unjudged(self) -> None:
        passed, failed, unjudged, _ = score.tally(_task(), {"t-1": {"a": True}})
        self.assertEqual((1, 0, 1), (passed, failed, unjudged))

    def test_counts_a_false_verdict(self) -> None:
        passed, failed, unjudged, _ = score.tally(_task(), {"t-1": {"a": True, "b": False}})
        self.assertEqual((1, 1, 0), (passed, failed, unjudged))

    def test_an_unjudged_item_is_never_a_failure(self) -> None:
        passed, failed, unjudged, _ = score.tally(_task(), {})
        self.assertEqual((0, 0, 2), (passed, failed, unjudged))

    def test_score_label(self) -> None:
        self.assertEqual("2/3", score.score_label(2, 1))
        self.assertEqual("—", score.score_label(0, 0))


class TestLoadTask(unittest.TestCase):
    def test_rejects_a_task_without_rubric(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "t.json"
            path.write_text(json.dumps({"id": "t"}), encoding="utf-8")
            with self.assertRaises(SystemExit):
                score.load_task(path)


class TestTaskSet(unittest.TestCase):
    """Le jeu de tâches réel reste valide : skill existant, items uniques, sources tracées."""

    def setUp(self) -> None:
        root = Path(__file__).resolve().parent.parent
        self.tasks = [score.load_task(path) for path in score.task_files(str(root / "evals" / "tasks"))]
        self.skills = {path.parent.name for path in (root / "skills").glob("*/SKILL.md")}

    def test_ids_are_unique(self) -> None:
        ids = [task["id"] for task in self.tasks]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_task_points_to_a_real_skill(self) -> None:
        missing = [task["id"] for task in self.tasks if task["skill"] not in self.skills]
        self.assertEqual([], missing)

    def test_every_agent_task_points_to_a_real_agent(self) -> None:
        root = Path(__file__).resolve().parent.parent
        agents = {path.stem for path in (root / "agents").glob("*.md")}
        missing = [task["id"] for task in self.tasks if task.get("agent") and task["agent"] not in agents]
        self.assertEqual([], missing)

    def test_rubric_items_are_unique_and_sourced(self) -> None:
        for task in self.tasks:
            ids = [item["id"] for item in task["rubric"]]
            self.assertEqual(len(ids), len(set(ids)), task["id"])
            self.assertTrue(all(item.get("source") for item in task["rubric"]), task["id"])
            self.assertTrue(task["prompt"].strip(), task["id"])


class TestCompare(unittest.TestCase):
    def _fixture(self) -> str:
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
        (root / "tasks").mkdir()
        (root / "tasks" / "t-1.json").write_text(json.dumps(_task()), encoding="utf-8")
        for cond in ("base", "skill"):
            (root / cond).mkdir()
            (root / cond / "t-1.md").write_text(cond, encoding="utf-8")
        (root / "vb.json").write_text(
            json.dumps({"t-1": {"a": True, "b": False}}), encoding="utf-8"
        )
        (root / "vs.json").write_text(
            json.dumps({"t-1": {"a": True, "b": True}}), encoding="utf-8"
        )
        self._tmp = tmp
        return str(root)

    def tearDown(self) -> None:
        if hasattr(self, "_tmp"):
            self._tmp.cleanup()

    def test_compare_requires_both_verdicts(self) -> None:
        with self.assertRaises(SystemExit):
            score.main(["--compare", "a", "b"])

    def test_compare_scores_each_condition_separately(self) -> None:
        root = Path(self._fixture())
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            status = score.main(
                [
                    "--compare",
                    str(root / "base"),
                    str(root / "skill"),
                    "--task",
                    str(root / "tasks"),
                    "--judge-baseline",
                    str(root / "vb.json"),
                    "--judge-skill",
                    str(root / "vs.json"),
                ]
            )
        self.assertEqual(0, status)
        out = buffer.getvalue()
        self.assertIn("t-1", out)
        self.assertIn("1/2", out)  # baseline : a vrai, b faux
        self.assertIn("2/2", out)  # skill : a et b vrais


if __name__ == "__main__":
    unittest.main()
