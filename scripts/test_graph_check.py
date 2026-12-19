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

    def test_agent_true_is_accepted(self) -> None:
        found = variant("  check: `pytest`\n  gate: auto", "  check: `pytest`\n  agent: true\n  gate: auto")
        self.assertEqual([], found)

    def test_agent_value_must_be_true(self) -> None:
        found = variant("  check: `pytest`\n  gate: auto", "  check: `pytest`\n  agent: oui\n  gate: auto")
        self.assertTrue(any("doit valoir « true »" in p for p in found), found)

    def test_budgets_on_a_node_are_accepted(self) -> None:
        found = variant(
            "  max: 3\n",
            "  max: 3\n  max_cost: 0.50\n  max_tokens: 10000\n  max_time: 120\n",
        )
        self.assertEqual([], found)

    def test_budgets_in_the_header_are_accepted(self) -> None:
        found = variant(
            "cap: livrer une tranche de bout en bout\n",
            "cap: livrer une tranche de bout en bout\n"
            "max_cost: 2\nmax_tokens: 50000\nmax_time: 900.5\n",
        )
        self.assertEqual([], found)

    def test_budget_values_must_be_strictly_positive_numbers(self) -> None:
        cases = (
            ("  max: 3\n", "  max: 3\n  max_tokens: beaucoup\n", "max_tokens"),
            ("  max: 3\n", "  max: 3\n  max_tokens: 0\n", "max_tokens"),
            ("  max: 3\n", "  max: 3\n  max_cost: -1\n", "max_cost"),
            ("  max: 3\n", "  max: 3\n  max_cost: cher\n", "max_cost"),
            ("  max: 3\n", "  max: 3\n  max_time: 0\n", "max_time"),
        )
        for before, after, field in cases:
            with self.subTest(field=field, after=after):
                found = variant(before, after)
                self.assertTrue(any(field in p and "positif" in p for p in found), found)

    def test_header_budget_values_must_be_strictly_positive_numbers(self) -> None:
        found = variant(
            "cap: livrer une tranche de bout en bout\n",
            "cap: livrer une tranche de bout en bout\nmax_tokens: -5\n",
        )
        self.assertTrue(any("max_tokens" in p and "positif" in p for p in found), found)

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

    def test_f1_unreachable_stop_is_refused(self) -> None:
        text = VALID.replace(
            "stop done\n",
            "stop orphan\n  event: `pytest` passe\n\nstop done\n",
            1,
        )
        self.assertNotEqual(VALID, text)
        found = problems(text)
        self.assertTrue(
            any(
                "inatteignable" in p and "arrêt" in p and "orphan" in p
                for p in found
            ),
            found,
        )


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


MICRO = """\
graph: micro
version: 1
cap: un cycle borné pour un scénario
inputs: scenario, test-command
outputs: proof
start: red

node red
  does: écrire le test du scénario
  check: `test-command`
  gate: auto
  max: 3
  pass: green
  fail: suspend:blocked

node green
  does: écrire le code qui fait passer le test
  check: `test-command`
  gate: auto
  max: 5
  pass: stop:done
  fail: green

stop done
  event: `test-command` passe

suspend blocked
  asks: le scénario est-il clair ?
  owner: dev
  resume: red
"""

CALLER = """\
```graph
graph: caller
cap: appeler un sous-graphe borné
start: call

node call
  uses: micro@1
  with: scenario=S1, test-command=`pytest -q`
  out: proof
  max: 2
  pass: stop:done
  fail: stop:done

stop done
  event: `pytest -q` passe
```
"""


def micro_registry() -> dict:
    registry, found = graph_check.load_registry_text([MICRO])
    assert found == [], found
    return registry


class TestComposition(unittest.TestCase):
    def test_a_valid_call_passes(self) -> None:
        self.assertEqual([], graph_check.check_text(CALLER, micro_registry()))

    def test_a_call_without_version_is_refused(self) -> None:
        text = CALLER.replace("uses: micro@1", "uses: micro")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("nom@version" in p for p in found), found)

    def test_an_unknown_subgraph_is_refused(self) -> None:
        text = CALLER.replace("uses: micro@1", "uses: micro@2")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("introuvable" in p for p in found), found)

    def test_a_missing_input_is_refused(self) -> None:
        text = CALLER.replace(", test-command=`pytest -q`", "")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("entrée(s) manquante(s)" in p for p in found), found)

    def test_an_unknown_input_is_refused(self) -> None:
        text = CALLER.replace("scenario=S1", "scenario=S1, other=x")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("entrée(s) inconnue(s)" in p for p in found), found)

    def test_a_missing_output_binding_is_refused(self) -> None:
        text = CALLER.replace("  out: proof\n", "")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("sortie non liée" in p for p in found), found)

    def test_a_call_node_cannot_declare_its_own_gate(self) -> None:
        text = CALLER.replace(
            "  uses: micro@1\n",
            "  uses: micro@1\n  check: `pytest`\n  gate: auto\n",
        )
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("porte propre" in p for p in found), found)

    def test_a_callable_subgraph_needs_exactly_one_stop(self) -> None:
        text = MICRO.replace(
            "suspend blocked",
            "stop autre\n  event: `test-command` passe\n\nsuspend blocked",
        )
        _, found = graph_check.load_registry_text([text])
        self.assertTrue(any("exactement un arrêt" in p for p in found), found)

    def test_a_callable_subgraph_needs_an_executable_gate(self) -> None:
        text = MICRO.replace("  check: `test-command`\n  gate: auto", "  check: none\n  gate: human:dev\n  sees: le test", 2)
        _, found = graph_check.load_registry_text([text])
        self.assertTrue(any("au moins une porte exécutable" in p for p in found), found)

    def test_a_registry_cycle_is_refused(self) -> None:
        second = MICRO.replace("graph: micro", "graph: other").replace(
            "start: red", "start: call"
        )
        second = second.replace(
            "node red\n  does: écrire le test du scénario\n  check: `test-command`\n  gate: auto\n  max: 3\n  pass: green\n  fail: suspend:blocked",
            "node call\n  uses: micro@1\n  with: scenario=S1, test-command=`pytest`\n  out: proof\n  max: 2\n  pass: stop:done\n  fail: stop:done",
        )
        first = MICRO.replace(
            "node green\n  does: écrire le code qui fait passer le test\n  check: `test-command`\n  gate: auto\n  max: 5\n  pass: stop:done\n  fail: green",
            "node call\n  uses: other@1\n  with: scenario=S1, test-command=`pytest`\n  out: proof\n  max: 2\n  pass: stop:done\n  fail: stop:done",
        )
        _, found = graph_check.load_registry_text([first, second])
        self.assertTrue(any("cycle d'appels" in p for p in found), found)

    def test_max_depth_must_be_bounded(self) -> None:
        text = CALLER.replace("  out: proof\n", "  out: proof\n  max-depth: 0\n")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("max-depth" in p for p in found), found)

    def test_a_comma_inside_a_command_does_not_split_the_params(self) -> None:
        text = CALLER.replace(
            "test-command=`pytest -q`",
            'test-command=`pytest -k "a,b"`',
        )
        self.assertEqual([], graph_check.check_text(text, micro_registry()))

    def test_a_dot_graph_file_is_read_as_one_block(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "micro.graph"
            path.write_text(MICRO, encoding="utf-8")
            count, found = graph_check.check_file(path, micro_registry())
        self.assertEqual(1, count)
        self.assertEqual([], found)

    def test_the_delivered_microcycle_passes(self) -> None:
        count, found = graph_check.check_file(
            ROOT / "docs" / "agent-kit" / "graphs" / "tdd-microcycle.graph"
        )
        self.assertEqual(1, count)
        self.assertEqual([], found)

    def test_the_delivered_microcycle_locks_the_red_test(self) -> None:
        """red écrit l'empreinte du test ; green et refactor ne peuvent pas la changer."""
        path = ROOT / "docs" / "agent-kit" / "graphs" / "tdd-microcycle.graph"
        graph, syntax = graph_check.parse(path.read_text(encoding="utf-8"))
        self.assertEqual([], syntax)
        nodes = graph["nodes"]
        for phase in ("red", "green", "refactor"):
            self.assertEqual(
                "true",
                nodes[phase].get("agent"),
                f"la phase {phase} doit être exécutée par un agent",
            )
        lock = (
            ".agentkit/tdd/$(printf '%s' \"${scenario}\" | "
            "LC_ALL=C tr -c 'A-Za-z0-9_.-' '_').sha256"
        )
        src_lock = ".agentkit/tdd/src.sha256"
        self.assertIn(lock, nodes["red"]["check"])
        self.assertIn(src_lock, nodes["red"]["check"])
        self.assertIn("git hash-object", nodes["red"]["check"])
        self.assertIn(lock, nodes["red"]["check"])
        for phase in ("green", "refactor"):
            self.assertIn(lock, nodes[phase]["check"])
            self.assertIn(src_lock, nodes[phase]["check"])
            self.assertIn("git hash-object", nodes[phase]["check"])
            self.assertIn("git status --porcelain", nodes[phase]["check"])
            self.assertIn("${src-path}", nodes[phase]["check"])
            self.assertIn("${test-path}", nodes[phase]["check"])
        self.assertIn("git status --porcelain", nodes["red"]["check"])
        self.assertIn("${test-path}", nodes["red"]["check"])
        self.assertIn("${src-path}", nodes["red"]["check"])

    def test_the_delivered_microcycle_loads_phase_skills(self) -> None:
        path = ROOT / "docs" / "agent-kit" / "graphs" / "tdd-microcycle.graph"
        graph, syntax = graph_check.parse(path.read_text(encoding="utf-8"))
        self.assertEqual([], syntax)
        does = {name: graph["nodes"][name]["does"] for name in ("red", "green", "refactor")}
        self.assertIn("tdd-by-example", does["red"])
        self.assertIn("outside-in-tdd", does["red"])
        self.assertIn("clean-code", does["red"])
        self.assertIn("Given-When-Then", does["red"])
        self.assertIn("tdd-by-example", does["green"])
        self.assertIn("clean-code", does["green"])
        self.assertIn("clean-architecture", does["green"])
        self.assertIn("refactoring", does["refactor"])
        self.assertIn("clean-code", does["refactor"])
        self.assertIn("clean-architecture", does["refactor"])
        self.assertIn("ddd-tactical", does["refactor"])

    def test_scenario_lock_name_is_sanitized_for_slashes_and_commas(self) -> None:
        import subprocess

        command = (
            "printf '%s' \"F1 noeud/essai, test\" | "
            "LC_ALL=C tr -c 'A-Za-z0-9_.-' '_'"
        )
        result = subprocess.run(
            ["sh", "-c", command], capture_output=True, text=True, check=True
        )
        slug = result.stdout
        self.assertTrue(slug)
        self.assertNotIn("/", slug)
        self.assertNotIn(",", slug)
        self.assertNotIn(" ", slug)

    def test_a_call_node_in_a_cycle_counts_as_executable(self) -> None:
        text = CALLER.replace("  fail: stop:done", "  fail: call")
        self.assertEqual([], graph_check.check_text(text, micro_registry()))

    def test_a_registry_graph_without_version_is_refused(self) -> None:
        text = MICRO.replace("version: 1\n", "")
        _, found = graph_check.load_registry_text([text])
        self.assertTrue(any("version" in p for p in found), found)

    def test_an_unknown_node_field_is_refused(self) -> None:
        text = CALLER.replace("  max: 2\n", "  max: 2\n  maxdepth: 2\n")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("champ inconnu" in p for p in found), found)

    def test_a_call_node_without_fail_is_refused(self) -> None:
        text = CALLER.replace("  fail: stop:done\n", "")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("champ « fail » absent" in p for p in found), found)

    def test_a_call_node_cannot_declare_its_own_budget(self) -> None:
        text = CALLER.replace("  max: 2\n", "  max: 2\n  max_tokens: 1000\n")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("budget propre" in p for p in found), found)


def review_valid() -> str:
    return VALID.replace(
        "  does: relire le diff\n  check: none\n",
        "  does: relire le diff\n  review: code\n  grid: clean-code\n  check: none\n",
        1,
    )


class TestReviewNode(unittest.TestCase):
    """Le format de revue outillée : review + grid + gate humaine."""

    def test_a_review_node_with_code_grid_and_human_gate_is_accepted(self) -> None:
        self.assertEqual([], problems(review_valid()))

    def test_an_unknown_review_kind_is_refused(self) -> None:
        found = problems(review_valid().replace("  review: code\n", "  review: doc\n", 1))
        self.assertTrue(any("inconnu" in p.lower() for p in found), found)

    def test_review_without_grid_is_refused(self) -> None:
        found = problems(review_valid().replace("  grid: clean-code\n", "", 1))
        self.assertTrue(any("grid" in p for p in found), found)

    def test_grid_without_review_is_refused(self) -> None:
        found = problems(review_valid().replace("  review: code\n", "", 1))
        self.assertTrue(
            any("review" in p.lower() or "revue" in p.lower() for p in found), found
        )

    def test_grid_must_be_a_lowercase_slug(self) -> None:
        found = problems(review_valid().replace("  grid: clean-code\n", "  grid: Clean_Code\n", 1))
        self.assertTrue(found)
        self.assertTrue(any("grid" in p for p in found), found)

    def test_a_review_node_with_auto_gate_is_refused(self) -> None:
        text = review_valid().replace(
            "  check: none\n  gate: human:dev",
            "  check: `pytest`\n  gate: auto",
            1,
        )
        found = problems(text)
        self.assertTrue(found)
        self.assertTrue(
            any(
                ("revue" in p.lower() or "review" in p.lower())
                and ("gate" in p.lower() or "humaine" in p.lower())
                for p in found
            ),
            found,
        )

    def test_review_with_agent_true_is_refused(self) -> None:
        found = problems(
            review_valid().replace(
                "  review: code\n", "  review: code\n  agent: true\n", 1
            )
        )
        self.assertTrue(found)
        self.assertTrue(
            any(
                "agent" in p.lower()
                and ("review" in p.lower() or "revue" in p.lower())
                for p in found
            ),
            found,
        )

    def test_a_call_node_cannot_declare_review_or_grid(self) -> None:
        for extra in ("  review: code\n", "  grid: clean-code\n"):
            with self.subTest(extra=extra.strip()):
                text = CALLER.replace("  uses: micro@1\n", "  uses: micro@1\n" + extra, 1)
                found = graph_check.check_text(text, micro_registry())
                self.assertTrue(any("nœud d'appel" in p for p in found), found)


FOREACH_REVIEW = """\
```graph
graph: foreach-review
cap: rejouer une correction par finding issu d'une revue outillée
start: fix

node fix
  uses: micro@1
  foreach: review
  with: scenario=${finding.id}, test-command=`pytest -q`
  out: proof
  max: 3
  max-depth: 2
  pass: review
  fail: review

node review
  does: relire le diff et produire les findings structurés
  review: code
  grid: clean-code
  check: none
  gate: human:dev
  sees: le diff et les findings classés par sévérité
  pass: stop:done
  fail: stop:done

stop done
  event: `pytest -q` passe et human:dev a approuvé
```
"""


class TestForeach(unittest.TestCase):
    """Un nœud d'appel peut itérer sur les findings d'un nœud de revue."""

    def test_k1_foreach_call_on_review_node_is_accepted(self) -> None:
        found = graph_check.check_text(FOREACH_REVIEW, micro_registry())
        self.assertEqual([], found)

    def test_f3_finding_location_placeholder_is_accepted(self) -> None:
        text = FOREACH_REVIEW.replace(
            "scenario=${finding.id}", "scenario=${finding.location}", 1
        )
        self.assertNotEqual(FOREACH_REVIEW, text)
        found = graph_check.check_text(text, micro_registry())
        self.assertEqual([], found)

    def test_f3_every_documented_finding_placeholder_is_accepted(self) -> None:
        documented = (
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
            "location",
        )
        self.assertEqual(documented, graph_check.FINDING_PLACEHOLDERS)
        for field in documented:
            with self.subTest(field=field):
                placeholder = f"${{finding.{field}}}"
                text = FOREACH_REVIEW.replace(
                    "scenario=${finding.id}", f"scenario={placeholder}", 1
                )
                self.assertIn(f"scenario={placeholder}", text)
                found = graph_check.check_text(text, micro_registry())
                self.assertEqual([], found)

    def test_f4_unknown_field_message_lists_only_contract_fields(self) -> None:
        text = FOREACH_REVIEW.replace(
            "scenario=${finding.id}", "scenario=${finding.inconnu}", 1
        )
        found = graph_check.check_text(text, micro_registry())
        unknown = [problem for problem in found if "finding" in problem]
        self.assertEqual(1, len(unknown), found)
        declared = unknown[0].split("champs : ", 1)[1].rstrip(")")
        self.assertEqual(list(graph_check.FINDING_FIELDS), declared.split(", "))
        self.assertNotIn("location", graph_check.FINDING_FIELDS)

    def test_f2_empty_foreach_on_non_call_node_is_refused(self) -> None:
        text = VALID.replace(
            "  does: relire le diff\n",
            "  does: relire le diff\n  foreach:\n",
            1,
        )
        self.assertNotEqual(VALID, text)
        found = problems(text)
        self.assertTrue(
            any("foreach" in p.lower() and "appel" in p.lower() for p in found),
            found,
        )

    def test_k2_foreach_invalid_forms_are_refused(self) -> None:
        cases = (
            (
                "foreach sans uses",
                FOREACH_REVIEW.replace(
                    "  review: code\n", "  foreach: review\n  review: code\n", 1
                ),
                ("foreach", "appel"),
            ),
            (
                "foreach vers un nœud inexistant",
                FOREACH_REVIEW.replace("  foreach: review\n", "  foreach: ghost\n", 1),
                ("foreach", "ne désigne aucun nœud"),
            ),
            (
                "foreach vers un nœud sans review",
                FOREACH_REVIEW.replace("  foreach: review\n", "  foreach: fix\n", 1),
                ("foreach", "revue"),
            ),
            (
                "foreach sans max",
                FOREACH_REVIEW.replace("  max: 3\n", "", 1),
                ("foreach", "max", "positif"),
            ),
            (
                "foreach avec max zéro",
                FOREACH_REVIEW.replace("  max: 3\n", "  max: 0\n", 1),
                ("foreach", "max", "positif"),
            ),
            (
                "placeholder finding inconnu",
                FOREACH_REVIEW.replace(
                    "scenario=${finding.id}", "scenario=${finding.inconnu}", 1
                ),
                ("finding", "inconnu"),
            ),
        )
        for label, text, expected in cases:
            with self.subTest(case=label):
                self.assertNotEqual(FOREACH_REVIEW, text, label)
                found = graph_check.check_text(text, micro_registry())
                self.assertTrue(
                    any(all(word in p.lower() for word in expected) for p in found),
                    f"{label} : {found}",
                )


class TestGwtMethodContract(unittest.TestCase):
    """La méthode TDD grave le format Given-When-Then et le skill specification-by-example."""

    def test_k3_gwt_method_contract_is_declared(self) -> None:
        required_gwt = (
            "agents/tdd-worker.md",
            "skills/tdd-by-example/SKILL.md",
            "docs/agent-kit/graphs/tdd-microcycle.graph",
            "docs/agent-kit/graphs.md",
            "docs/agent-kit/review-findings.md",
            "agents/code-reviewer.md",
        )
        for rel in required_gwt:
            with self.subTest(file=rel):
                text = (ROOT / rel).read_text(encoding="utf-8")
                self.assertIn("Given-When-Then", text, rel)

        for rel in (
            "agents/tdd-worker.md",
            "agents/tdd-pair.md",
            "skills/tdd-by-example/SKILL.md",
        ):
            with self.subTest(file=rel, term="specification-by-example"):
                text = (ROOT / rel).read_text(encoding="utf-8")
                self.assertIn("specification-by-example", text, rel)

        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        row = next(
            (line for line in readme.splitlines() if line.startswith("| `tdd-worker` |")),
            "",
        )
        self.assertNotEqual("", row, "ligne tdd-worker absente de README.md")
        self.assertIn("specification-by-example", row)
