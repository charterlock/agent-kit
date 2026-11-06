"""Tests de `scripts/graph_check.py` — le format de graphe est lui-même gardé.

Un graphe est conforme par sa forme : porte exécutable sur chaque nœud, arrêt
sur un événement, suspension sur une question ouverte, boucle bornée. Chaque
test dégrade un graphe valide d'un seul cran et exige le problème correspondant.

    python3 -m unittest discover -s scripts -p 'test_*.py'
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import graph_check  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

VALID = """\
```graph
graph: demo
cap: livrer une tranche de bout en bout
start: build

node build
  does: construire la tranche
  check: `pytest`
  gate: auto
  max: 3
  pass: review
  fail: build

node review
  does: relire le diff
  check: none
  gate: human:dev
  sees: le diff et les findings
  pass: done
  fail: build

stop done
  event: `pytest` passe et human:dev approuve

suspend blocked
  asks: le PO accepte-t-il la tranche ?
  owner: PO
  resume: review
```
"""


def problems(text: str) -> list[str]:
    return graph_check.check_text(text)


def variant(before: str, after: str) -> list[str]:
    text = VALID.replace(before, after, 1)
    assert text != VALID, f"variante inopérante : {before!r}"
    return problems(text)


class TestValidGraph(unittest.TestCase):
    def test_the_valid_fixture_passes(self) -> None:
        self.assertEqual([], problems(VALID))

    def test_an_unprefixed_stop_target_resolves(self) -> None:
        self.assertEqual([], problems(VALID))


class TestNodes(unittest.TestCase):
    def test_auto_gate_without_a_command_is_refused(self) -> None:
        found = variant("  check: `pytest`\n  gate: auto", "  check: none\n  gate: auto")
        self.assertTrue(any("gate auto sans commande" in p for p in found), found)

    def test_human_gate_without_sees_is_refused(self) -> None:
        found = variant("  sees: le diff et les findings\n", "")
        self.assertTrue(any("sans champ « sees »" in p for p in found), found)

    def test_unknown_gate_is_refused(self) -> None:
        found = variant("  gate: human:dev", "  gate: model")
        self.assertTrue(any("inconnue" in p for p in found), found)

    def test_missing_field_is_refused(self) -> None:
        found = variant("  does: relire le diff\n", "")
        self.assertTrue(any("champ « does » absent" in p for p in found), found)

    def test_edge_to_nowhere_is_refused(self) -> None:
        found = variant("  pass: done", "  pass: nowhere")
        self.assertTrue(any("ne désigne rien" in p for p in found), found)


class TestStops(unittest.TestCase):
    def test_a_graph_without_a_stop_is_refused(self) -> None:
        text = VALID.replace("stop done", "node done").replace(
            "  event: `pytest` passe et human:dev approuve", "  does: finir"
        )
        self.assertTrue(any("aucun arrêt" in p for p in problems(text)))

    def test_an_event_that_is_a_judgement_is_refused(self) -> None:
        found = variant(
            "  event: `pytest` passe et human:dev approuve",
            "  event: le modèle estime que c'est fini",
        )
        self.assertTrue(any("commande backtickée" in p for p in found), found)


class TestSuspends(unittest.TestCase):
    def test_asks_must_be_a_question(self) -> None:
        found = variant("  asks: le PO accepte-t-il la tranche ?", "  asks: le PO accepte la tranche")
        self.assertTrue(any("question ouverte" in p for p in found), found)

    def test_resume_must_point_to_a_node(self) -> None:
        found = variant("  resume: review", "  resume: nowhere")
        self.assertTrue(any("ne désigne aucun nœud" in p for p in found), found)


class TestLoops(unittest.TestCase):
    def test_a_loop_without_an_executable_gate_is_refused(self) -> None:
        text = VALID.replace("  check: `pytest`\n  gate: auto", "  check: none\n  gate: human:dev")
        text = text.replace("  sees: le diff et les findings\n  pass: done", "  sees: le diff\n  pass: done")
        found = problems(text)
        self.assertTrue(any("aucune porte exécutable" in p for p in found), found)

    def test_a_loop_without_a_bound_is_refused(self) -> None:
        text = VALID.replace("  max: 3\n", "")
        found = problems(text)
        self.assertTrue(any("aucune borne" in p for p in found), found)


class TestStructure(unittest.TestCase):
    def test_an_unreachable_node_is_refused(self) -> None:
        text = VALID.replace(
            "stop done",
            "node orphan\n  does: rien\n  check: none\n  gate: human:dev\n"
            "  sees: rien\n  pass: stop:done\n  fail: stop:done\n\nstop done",
        )
        found = problems(text)
        self.assertTrue(any("inatteignable" in p for p in found), found)

    def test_a_duplicate_identifier_is_refused(self) -> None:
        text = VALID.replace("suspend blocked", "suspend review")
        found = problems(text)
        self.assertTrue(any("plusieurs nœuds" in p for p in found), found)

    def test_a_missing_cap_is_refused(self) -> None:
        found = variant("cap: livrer une tranche de bout en bout\n", "")
        self.assertTrue(any("« cap » absent" in p for p in found), found)


class TestKitGraphs(unittest.TestCase):
    """Les graphes livrés dans le kit restent conformes."""

    def test_the_delivered_graphs_pass(self) -> None:
        count, found = graph_check.check_file(ROOT / "docs" / "agent-kit" / "graphs.md")
        self.assertGreaterEqual(count, 1)
        self.assertEqual([], found)

    def test_the_skill_example_passes(self) -> None:
        count, found = graph_check.check_file(
            ROOT / "skills" / "agent-harness" / "SKILL.md"
        )
        self.assertGreaterEqual(count, 1)
        self.assertEqual([], found)


if __name__ == "__main__":
    unittest.main()
