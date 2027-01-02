"""Tests for `scripts/graph_check.py` — the graph format is itself guarded.

A graph is conformant by its shape: executable gate on each node, stop on an
event, suspend on an open question, bounded loop. Each test degrades a valid
graph by one notch and requires the corresponding problem.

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
cap: deliver a slice end to end
start: build

node build
  does: build the slice
  check: `pytest`
  gate: auto
  max: 3
  pass: review
  fail: build

node review
  does: review the diff
  check: none
  gate: human:dev
  sees: the diff and the findings
  pass: done
  fail: build

stop done
  event: `pytest` passes and human:dev approves

suspend blocked
  asks: does the PO accept the slice ?
  owner: PO
  resume: review
```
"""


def problems(text: str) -> list[str]:
    return graph_check.check_text(text)


def variant(before: str, after: str) -> list[str]:
    text = VALID.replace(before, after, 1)
    assert text != VALID, f"ineffective variant: {before!r}"
    return problems(text)


class TestValidGraph(unittest.TestCase):
    def test_the_valid_fixture_passes(self) -> None:
        self.assertEqual([], problems(VALID))

    def test_an_unprefixed_stop_target_resolves(self) -> None:
        self.assertEqual([], problems(VALID))


class TestNodes(unittest.TestCase):
    def test_auto_gate_without_a_command_is_refused(self) -> None:
        found = variant("  check: `pytest`\n  gate: auto", "  check: none\n  gate: auto")
        self.assertTrue(any("auto gate without a backticked command" in p for p in found), found)

    def test_human_gate_without_sees_is_refused(self) -> None:
        found = variant("  sees: the diff and the findings\n", "")
        self.assertTrue(any("without a \"sees\" field" in p for p in found), found)

    def test_agent_true_is_accepted(self) -> None:
        found = variant("  check: `pytest`\n  gate: auto", "  check: `pytest`\n  agent: true\n  gate: auto")
        self.assertEqual([], found)

    def test_agent_value_must_be_true(self) -> None:
        found = variant("  check: `pytest`\n  gate: auto", "  check: `pytest`\n  agent: yes\n  gate: auto")
        self.assertTrue(any("must be \"true\"" in p for p in found), found)

    def test_budgets_on_a_node_are_accepted(self) -> None:
        found = variant(
            "  max: 3\n",
            "  max: 3\n  max_cost: 0.50\n  max_tokens: 10000\n  max_time: 120\n",
        )
        self.assertEqual([], found)

    def test_budgets_in_the_header_are_accepted(self) -> None:
        found = variant(
            "cap: deliver a slice end to end\n",
            "cap: deliver a slice end to end\n"
            "max_cost: 2\nmax_tokens: 50000\nmax_time: 900.5\n",
        )
        self.assertEqual([], found)

    def test_budget_values_must_be_strictly_positive_numbers(self) -> None:
        cases = (
            ("  max: 3\n", "  max: 3\n  max_tokens: lots\n", "max_tokens"),
            ("  max: 3\n", "  max: 3\n  max_tokens: 0\n", "max_tokens"),
            ("  max: 3\n", "  max: 3\n  max_cost: -1\n", "max_cost"),
            ("  max: 3\n", "  max: 3\n  max_cost: expensive\n", "max_cost"),
            ("  max: 3\n", "  max: 3\n  max_time: 0\n", "max_time"),
        )
        for before, after, field in cases:
            with self.subTest(field=field, after=after):
                found = variant(before, after)
                self.assertTrue(any(field in p and "positive" in p for p in found), found)

    def test_header_budget_values_must_be_strictly_positive_numbers(self) -> None:
        found = variant(
            "cap: deliver a slice end to end\n",
            "cap: deliver a slice end to end\nmax_tokens: -5\n",
        )
        self.assertTrue(any("max_tokens" in p and "positive" in p for p in found), found)

    def test_unknown_gate_is_refused(self) -> None:
        found = variant("  gate: human:dev", "  gate: model")
        self.assertTrue(any("unknown" in p for p in found), found)

    def test_missing_field_is_refused(self) -> None:
        found = variant("  does: review the diff\n", "")
        self.assertTrue(any("field \"does\" missing" in p for p in found), found)

    def test_edge_to_nowhere_is_refused(self) -> None:
        found = variant("  pass: done", "  pass: nowhere")
        self.assertTrue(any("designates nothing" in p for p in found), found)


class TestStops(unittest.TestCase):
    def test_a_graph_without_a_stop_is_refused(self) -> None:
        text = VALID.replace("stop done", "node done").replace(
            "  event: `pytest` passes and human:dev approves", "  does: finish"
        )
        self.assertTrue(any("no stop" in p for p in problems(text)))

    def test_an_event_that_is_a_judgement_is_refused(self) -> None:
        found = variant(
            "  event: `pytest` passes and human:dev approves",
            "  event: the model considers it is done",
        )
        self.assertTrue(any("backticked command" in p for p in found), found)

    def test_f1_unreachable_stop_is_refused(self) -> None:
        text = VALID.replace(
            "stop done\n",
            "stop orphan\n  event: `pytest` passes\n\nstop done\n",
            1,
        )
        self.assertNotEqual(VALID, text)
        found = problems(text)
        self.assertTrue(
            any(
                "unreachable" in p and "stop" in p and "orphan" in p
                for p in found
            ),
            found,
        )


class TestSuspends(unittest.TestCase):
    def test_asks_must_be_a_question(self) -> None:
        found = variant("  asks: does the PO accept the slice ?", "  asks: the PO accepts the slice")
        self.assertTrue(any("open question" in p for p in found), found)

    def test_resume_must_point_to_a_node(self) -> None:
        found = variant("  resume: review", "  resume: nowhere")
        self.assertTrue(any("designates no node" in p for p in found), found)


class TestLoops(unittest.TestCase):
    def test_a_loop_without_an_executable_gate_is_refused(self) -> None:
        text = VALID.replace("  check: `pytest`\n  gate: auto", "  check: none\n  gate: human:dev")
        text = text.replace("  sees: the diff and the findings\n  pass: done", "  sees: the diff\n  pass: done")
        found = problems(text)
        self.assertTrue(any("no executable gate" in p for p in found), found)

    def test_a_loop_without_a_bound_is_refused(self) -> None:
        text = VALID.replace("  max: 3\n", "")
        found = problems(text)
        self.assertTrue(any("no \"max\" bound" in p for p in found), found)


class TestStructure(unittest.TestCase):
    def test_an_unreachable_node_is_refused(self) -> None:
        text = VALID.replace(
            "stop done",
            "node orphan\n  does: nothing\n  check: none\n  gate: human:dev\n"
            "  sees: nothing\n  pass: stop:done\n  fail: stop:done\n\nstop done",
        )
        found = problems(text)
        self.assertTrue(any("unreachable" in p for p in found), found)

    def test_a_duplicate_identifier_is_refused(self) -> None:
        text = VALID.replace("suspend blocked", "suspend review")
        found = problems(text)
        self.assertTrue(any("several nodes" in p for p in found), found)

    def test_a_missing_cap_is_refused(self) -> None:
        found = variant("cap: deliver a slice end to end\n", "")
        self.assertTrue(any("\"cap\" missing" in p for p in found), found)


class TestKitGraphs(unittest.TestCase):
    """The graphs delivered in the kit remain conformant."""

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


class TestStandardUsTemplate(unittest.TestCase):
    """K-067: the delivered standard US graphs pass and keep their contracts."""

    def _blocks(self) -> list[dict]:
        text = (ROOT / "commands" / "graph.md").read_text(encoding="utf-8")
        blocks = [graph_check.parse(block)[0] for block in graph_check.blocks(text)]
        self.assertEqual(2, len(blocks))
        return blocks

    def test_the_documented_standard_us_graphs_pass(self) -> None:
        count, found = graph_check.check_file(
            ROOT / "commands" / "graph.md"
        )
        self.assertEqual(2, count)
        self.assertEqual([], found)

    def test_the_behavior_variant_calls_one_tdd_cycle_per_scenario(self) -> None:
        behavior = self._blocks()[0]
        calls = [
            node
            for node in behavior["nodes"].values()
            if node.get("uses") == "tdd-cycle@1"
        ]
        self.assertEqual(3, len(calls))
        self.assertEqual(["s1", "s2"], [name for name in behavior["nodes"]][:2])
        for node in ("verify-us", "review", "fix-findings"):
            self.assertIn(node, behavior["nodes"])
        fix = behavior["nodes"]["fix-findings"]
        self.assertEqual("tdd-cycle@1", fix.get("uses"))
        self.assertEqual("review", fix.get("foreach"))
        self.assertEqual("stop:done", behavior["nodes"]["review"]["pass"])

    def test_the_test_only_variant_uses_no_tdd_subgraph(self) -> None:
        test_only = self._blocks()[1]
        used = [node.get("uses", "") for node in test_only["nodes"].values()]
        self.assertFalse(any(value.startswith("tdd-") for value in used))
        self.assertTrue(
            any(node.get("agent") == "true" for node in test_only["nodes"].values())
        )


if __name__ == "__main__":
    unittest.main()


MICRO = """\
graph: micro
version: 1
cap: a bounded cycle for one scenario
inputs: scenario, test-command
outputs: proof
start: red

node red
  does: write the test for the scenario
  check: `test-command`
  gate: auto
  max: 3
  pass: green
  fail: suspend:blocked

node green
  does: write the code that makes the test pass
  check: `test-command`
  gate: auto
  max: 5
  pass: stop:done
  fail: green

stop done
  event: `test-command` passes

suspend blocked
  asks: is the scenario clear ?
  owner: dev
  resume: red
"""

CALLER = """\
```graph
graph: caller
cap: call a bounded subgraph
start: call

node call
  uses: micro@1
  with: scenario=S1, test-command=`pytest -q`
  out: proof
  max: 2
  pass: stop:done
  fail: stop:done

stop done
  event: `pytest -q` passes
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
        self.assertTrue(any("name@version" in p for p in found), found)

    def test_an_unknown_subgraph_is_refused(self) -> None:
        text = CALLER.replace("uses: micro@1", "uses: micro@2")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("not found" in p for p in found), found)

    def test_a_missing_input_is_refused(self) -> None:
        text = CALLER.replace(", test-command=`pytest -q`", "")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("missing input(s)" in p for p in found), found)

    def test_an_unknown_input_is_refused(self) -> None:
        text = CALLER.replace("scenario=S1", "scenario=S1, other=x")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("unknown input(s)" in p for p in found), found)

    def test_a_missing_output_binding_is_refused(self) -> None:
        text = CALLER.replace("  out: proof\n", "")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("output not bound" in p for p in found), found)

    def test_a_call_node_cannot_declare_its_own_gate(self) -> None:
        text = CALLER.replace(
            "  uses: micro@1\n",
            "  uses: micro@1\n  check: `pytest`\n  gate: auto\n",
        )
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("gate of its own" in p for p in found), found)

    def test_a_callable_subgraph_needs_exactly_one_stop(self) -> None:
        text = MICRO.replace(
            "suspend blocked",
            "stop other\n  event: `test-command` passes\n\nsuspend blocked",
        )
        _, found = graph_check.load_registry_text([text])
        self.assertTrue(any("exactly one stop" in p for p in found), found)

    def test_a_callable_subgraph_needs_an_executable_gate(self) -> None:
        text = MICRO.replace("  check: `test-command`\n  gate: auto", "  check: none\n  gate: human:dev\n  sees: the test", 2)
        _, found = graph_check.load_registry_text([text])
        self.assertTrue(any("at least one executable gate" in p for p in found), found)

    def test_a_registry_cycle_is_refused(self) -> None:
        second = MICRO.replace("graph: micro", "graph: other").replace(
            "start: red", "start: call"
        )
        second = second.replace(
            "node red\n  does: write the test for the scenario\n  check: `test-command`\n  gate: auto\n  max: 3\n  pass: green\n  fail: suspend:blocked",
            "node call\n  uses: micro@1\n  with: scenario=S1, test-command=`pytest`\n  out: proof\n  max: 2\n  pass: stop:done\n  fail: stop:done",
        )
        first = MICRO.replace(
            "node green\n  does: write the code that makes the test pass\n  check: `test-command`\n  gate: auto\n  max: 5\n  pass: stop:done\n  fail: green",
            "node call\n  uses: other@1\n  with: scenario=S1, test-command=`pytest`\n  out: proof\n  max: 2\n  pass: stop:done\n  fail: stop:done",
        )
        _, found = graph_check.load_registry_text([first, second])
        self.assertTrue(any("call cycle" in p for p in found), found)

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

    def test_the_delivered_microcycle_delegates_locks_to_the_host(self) -> None:
        """The graph host owns the cycle lock; the delivered graph carries only test checks."""
        path = ROOT / "docs" / "agent-kit" / "graphs" / "tdd-microcycle.graph"
        graph, syntax = graph_check.parse(path.read_text(encoding="utf-8"))
        self.assertEqual([], syntax)
        nodes = graph["nodes"]
        for phase in ("red", "green", "refactor"):
            self.assertEqual(
                "true",
                nodes[phase].get("agent"),
                f"phase {phase} must be executed by an agent",
            )
            check = nodes[phase]["check"]
            for forbidden in ("git ", "sha256", "hash-object"):
                self.assertNotIn(
                    forbidden,
                    check,
                    f"phase {phase} check must not contain {forbidden!r}",
                )
        self.assertEqual(
            ["${test-command} 2>&1 | grep -q AssertionError"],
            graph_check.COMMAND.findall(nodes["red"]["check"]),
        )
        for phase in ("green", "refactor"):
            self.assertEqual(
                ["${test-command}"],
                graph_check.COMMAND.findall(nodes[phase]["check"]),
            )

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

    def test_the_delivered_tdd_cycle_passes(self) -> None:
        count, found = graph_check.check_file(
            ROOT / "docs" / "agent-kit" / "graphs" / "tdd-cycle.graph"
        )
        self.assertEqual(1, count)
        self.assertEqual([], found)

    def test_the_delivered_tdd_cycle_is_a_single_agent_call_contract(self) -> None:
        path = ROOT / "docs" / "agent-kit" / "graphs" / "tdd-cycle.graph"
        graph, syntax = graph_check.parse(path.read_text(encoding="utf-8"))
        self.assertEqual([], syntax)
        header, nodes = graph["header"], graph["nodes"]
        self.assertEqual("1", header["version"])
        self.assertEqual(
            ["scenario", "test-command", "test-path", "src-path"],
            graph_check._parse_list(header["inputs"]),
        )
        self.assertEqual(
            ["proof", "files"], graph_check._parse_list(header["outputs"])
        )
        self.assertEqual(["cycle"], list(nodes))
        node = nodes["cycle"]
        self.assertEqual("true", node["agent"])
        self.assertEqual(
            ["${test-command}"], graph_check.COMMAND.findall(node["check"])
        )
        self.assertEqual("auto", node["gate"])
        for skill in ("tdd-by-example", "outside-in-tdd", "clean-code", "refactoring"):
            self.assertIn(skill, node["does"])
        self.assertIn("Given-When-Then", node["does"])
        self.assertEqual("stop:done", node["pass"])
        self.assertEqual("suspend:cycle-refused", node["fail"])
        self.assertIn("cycle-refused", graph["suspends"])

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
        self.assertTrue(any("unknown field" in p for p in found), found)

    def test_a_call_node_without_fail_is_refused(self) -> None:
        text = CALLER.replace("  fail: stop:done\n", "")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("field \"fail\" missing" in p for p in found), found)

    def test_a_call_node_cannot_declare_its_own_budget(self) -> None:
        text = CALLER.replace("  max: 2\n", "  max: 2\n  max_tokens: 1000\n")
        found = graph_check.check_text(text, micro_registry())
        self.assertTrue(any("budget of its own" in p for p in found), found)


def review_valid() -> str:
    return VALID.replace(
        "  does: review the diff\n  check: none\n",
        "  does: review the diff\n  review: code\n  grid: clean-code\n  check: none\n",
        1,
    )


class TestReviewNode(unittest.TestCase):
    """The tooled review format: review + grid + human gate."""

    def test_a_review_node_with_code_grid_and_human_gate_is_accepted(self) -> None:
        self.assertEqual([], problems(review_valid()))

    def test_an_unknown_review_kind_is_refused(self) -> None:
        found = problems(review_valid().replace("  review: code\n", "  review: doc\n", 1))
        self.assertTrue(any("unknown" in p.lower() for p in found), found)

    def test_review_without_grid_is_refused(self) -> None:
        found = problems(review_valid().replace("  grid: clean-code\n", "", 1))
        self.assertTrue(any("grid" in p for p in found), found)

    def test_grid_without_review_is_refused(self) -> None:
        found = problems(review_valid().replace("  review: code\n", "", 1))
        self.assertTrue(
            any("review" in p.lower() for p in found), found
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
                "review" in p.lower()
                and ("gate" in p.lower() or "human" in p.lower())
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
                and "review" in p.lower()
                for p in found
            ),
            found,
        )

    def test_a_call_node_cannot_declare_review_or_grid(self) -> None:
        for extra in ("  review: code\n", "  grid: clean-code\n"):
            with self.subTest(extra=extra.strip()):
                text = CALLER.replace("  uses: micro@1\n", "  uses: micro@1\n" + extra, 1)
                found = graph_check.check_text(text, micro_registry())
                self.assertTrue(any("call node" in p for p in found), found)


FOREACH_REVIEW = """\
```graph
graph: foreach-review
cap: replay a fix per finding from a tooled review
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
  does: review the diff and produce structured findings
  review: code
  grid: clean-code
  check: none
  gate: human:dev
  sees: the diff and the findings sorted by severity
  pass: stop:done
  fail: stop:done

stop done
  event: `pytest -q` passes and human:dev has approved
```
"""


class TestForeach(unittest.TestCase):
    """A call node can iterate over the findings of a review node."""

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
            "scenario=${finding.id}", "scenario=${finding.unknown}", 1
        )
        found = graph_check.check_text(text, micro_registry())
        unknown = [problem for problem in found if "finding" in problem]
        self.assertEqual(1, len(unknown), found)
        declared = unknown[0].split("fields: ", 1)[1].rstrip(")")
        self.assertEqual(list(graph_check.FINDING_FIELDS), declared.split(", "))
        self.assertNotIn("location", graph_check.FINDING_FIELDS)

    def test_f2_empty_foreach_on_non_call_node_is_refused(self) -> None:
        text = VALID.replace(
            "  does: review the diff\n",
            "  does: review the diff\n  foreach:\n",
            1,
        )
        self.assertNotEqual(VALID, text)
        found = problems(text)
        self.assertTrue(
            any("foreach" in p.lower() and "call" in p.lower() for p in found),
            found,
        )

    def test_k2_foreach_invalid_forms_are_refused(self) -> None:
        cases = (
            (
                "foreach without uses",
                FOREACH_REVIEW.replace(
                    "  review: code\n", "  foreach: review\n  review: code\n", 1
                ),
                ("foreach", "call"),
            ),
            (
                "foreach to a nonexistent node",
                FOREACH_REVIEW.replace("  foreach: review\n", "  foreach: ghost\n", 1),
                ("foreach", "designates no node"),
            ),
            (
                "foreach to a node without review",
                FOREACH_REVIEW.replace("  foreach: review\n", "  foreach: fix\n", 1),
                ("foreach", "review"),
            ),
            (
                "foreach without max",
                FOREACH_REVIEW.replace("  max: 3\n", "", 1),
                ("foreach", "max", "positive"),
            ),
            (
                "foreach with zero max",
                FOREACH_REVIEW.replace("  max: 3\n", "  max: 0\n", 1),
                ("foreach", "max", "positive"),
            ),
            (
                "unknown finding placeholder",
                FOREACH_REVIEW.replace(
                    "scenario=${finding.id}", "scenario=${finding.unknown}", 1
                ),
                ("finding", "unknown"),
            ),
        )
        for label, text, expected in cases:
            with self.subTest(case=label):
                self.assertNotEqual(FOREACH_REVIEW, text, label)
                found = graph_check.check_text(text, micro_registry())
                self.assertTrue(
                    any(all(word in p.lower() for word in expected) for p in found),
                    f"{label}: {found}",
                )


class TestGwtMethodContract(unittest.TestCase):
    """The TDD method pins the Given-When-Then format and the specification-by-example skill."""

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
        self.assertNotEqual("", row, "tdd-worker row missing from README.md")
        self.assertIn("specification-by-example", row)


class TestRefactorHygieneTemplate(unittest.TestCase):
    """Refactor/hygiene template: behaviour-invariant graph, no TDD subgraph, human gate."""

    def _text(self) -> str:
        return (ROOT / "docs" / "agent-kit" / "refactor-hygiene.md").read_text(encoding="utf-8")

    def test_the_documented_refactor_hygiene_graph_passes(self) -> None:
        count, found = graph_check.check_file(
            ROOT / "docs" / "agent-kit" / "refactor-hygiene.md"
        )
        self.assertEqual(1, count)
        self.assertEqual([], found)

    def test_the_graph_uses_no_tdd_subgraph_and_keeps_a_human_review_gate(self) -> None:
        block = graph_check.blocks(self._text())[0]
        graph = graph_check.parse(block)[0]
        used = [node.get("uses", "") for node in graph["nodes"].values()]
        self.assertFalse(any(value.startswith("tdd-") for value in used))
        self.assertEqual("human:dev", graph["nodes"]["review"]["gate"])
        self.assertIn("fix-findings", graph["nodes"])
        self.assertIn("verify-us", graph["nodes"])
        self.assertTrue(
            any(node.get("agent") == "true" for node in graph["nodes"].values())
        )

    def test_routing_points_standard_us_and_bugs_to_the_standard_flow(self) -> None:
        text = self._text()
        for expected in (
            "standard US graph",
            "red on the base",
            "test-only",
            "behaviour is unchanged",
        ):
            self.assertIn(expected, text)
        standard = (ROOT / "commands" / "graph.md").read_text(encoding="utf-8")
        self.assertIn("refactor-hygiene.md", standard)
