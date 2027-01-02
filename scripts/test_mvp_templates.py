import re
import unittest
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs" / "agent-kit"
COMMANDS = Path(__file__).resolve().parent.parent / "commands"
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")


def _doc(name: str) -> str:
    return (DOCS / name).read_text(encoding="utf-8")


def _prose(name: str) -> str:
    text = LINK.sub(r"\1", _doc(name))
    text = re.sub(r"[`*]", "", text)
    return " ".join(text.split())


def _link_targets(name: str) -> set[str]:
    return {target for _label, target in LINK.findall(_doc(name))}


def _prose_file(path: Path) -> str:
    text = LINK.sub(r"\1", path.read_text(encoding="utf-8"))
    text = re.sub(r"[`*]", "", text)
    return " ".join(text.split())


class MvpTemplatesTest(unittest.TestCase):
    def test_s1_refine_us_owns_the_canonical_simple_ready_ticket(self):
        text = _prose_file(COMMANDS / "refine-us.md")

        for field in (
            "US : <id> — En tant que <rôle>, je veux <capacité>, afin de <bénéfice>.",
            "But : <one sentence>",
            "Exemples SBE validés",
            "Compatibilité",
            "Out of scope",
            "Validation PO",
        ):
            self.assertIn(field, text)
        for rule in ("Concrete values", "One scenario = one observable behavior"):
            self.assertIn(rule, text)
        self.assertNotIn("Cadre d'exécution :", text)
        for duplicate in ("ticket-ready.md", "standard-us.md"):
            self.assertFalse((DOCS / duplicate).exists(), duplicate)

    def test_s2_graph_owns_the_standard_us_graph_template(self):
        text = (COMMANDS / "graph.md").read_text(encoding="utf-8")

        self.assertIn("graph: us-standard", text)
        self.assertIn("graph: us-test-only", text)
        self.assertIn("refine-us", text)
        self.assertIn("refactor-hygiene.md", text)
        self.assertFalse((DOCS / "standard-us.md").exists())
        self.assertFalse((DOCS / "ticket-ready.md").exists())

    def test_s3_verify_us_contract_separates_machine_checks_and_limits(self):
        text = _prose("verify-us-contract.md")

        for check in (
            "Executable link exists",
            "Green on the final tree",
            "Red first on the base",
            "Acceptance tests unchanged since approval",
        ):
            self.assertIn(check, text)
        for verdict in ("COMPLIANT", "NON-COMPLIANT", "UNPROVEN"):
            self.assertIn(f"| {verdict} |", text)
        self.assertIn("## 2. Non-machine limits", text)
        for limit in ("Assertion of the concrete Then values", "Test sensitivity", "Out-of-scope intent", "PO arbitration"):
            self.assertIn(limit, text)

    def test_contract_mentions_command_without_dead_relative_link(self):
        text = _doc("verify-us-contract.md")

        self.assertIn("/verify-us", text)
        docs_root = DOCS.resolve()
        for target in _link_targets("verify-us-contract.md"):
            if "://" in target or target.startswith(("#", "mailto:")):
                continue
            path = target.split("#", 1)[0]
            resolved = (DOCS / path).resolve()
            self.assertTrue(
                resolved.is_relative_to(docs_root),
                f"relative link escapes docs/agent-kit/: {target}",
            )
            self.assertTrue(resolved.exists(), f"dead relative link: {target}")

    def test_contract_allows_named_test_and_feature_step_links(self):
        text = _prose("verify-us-contract.md")

        self.assertIn("feature + step", text)
        self.assertIn("outside the M2 deterministic subset", text)

    def test_acceptance_test_checksum_has_a_defined_provenance(self):
        contract = _prose("verify-us-contract.md")

        self.assertIn("acceptance-test checksum", contract)
        self.assertIn("recorded in the run alongside the ticket fingerprint", contract)
        self.assertIn("path\\0content\\0", contract)
        self.assertIn("sorted by their relative POSIX path", contract)
        self.assertIn("SHA-256", contract)
        self.assertIn("sha256:<64 lowercase hex>", contract)

    def test_contract_separates_machine_verdict_from_review_human_columns(self):
        text = _prose("verify-us-contract.md")

        self.assertIn("machine verdict on the §1 subset only", text)
        self.assertIn("UNPROVEN pending them", text)
        self.assertIn("review/human columns", text)


if __name__ == "__main__":
    unittest.main()
