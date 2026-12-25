import re
import unittest
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs" / "agent-kit"
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")


def _doc(name: str) -> str:
    return (DOCS / name).read_text(encoding="utf-8")


def _prose(name: str) -> str:
    text = LINK.sub(r"\1", _doc(name))
    text = re.sub(r"[`*]", "", text)
    return " ".join(text.split())


def _link_targets(name: str) -> set[str]:
    return {target for _label, target in LINK.findall(_doc(name))}


class MvpTemplatesTest(unittest.TestCase):
    def test_s1_ready_ticket_template_lists_mandatory_fields_and_freeze_rule(self):
        text = _prose("ticket-ready.md")

        for field in (
            "US : <id> — <title>",
            "But : <one sentence>",
            "Exemples SBE validés",
            "Cadre d'exécution",
            "test-command:",
            "test-path:",
            "src-path:",
            "Compatibilité",
            "Out of scope",
            "Validation PO",
            "Empreinte",
        ):
            self.assertIn(field, text)
        self.assertIn("Out of scope : <what this slice does not do>", text)
        self.assertIn("- Out of scope — what the slice explicitly excludes", text)
        for rule in (
            "Concrete values",
            "Exact Then",
            "Limits included",
            "Named test carries S<n>",
            "One scenario, one behavior",
        ):
            self.assertIn(rule, text)
        for freeze in ("READY = frozen", "Checksum recorded in the run", "Local copy is a snapshot"):
            self.assertIn(freeze, text)

        targets = _link_targets("ticket-ready.md")
        self.assertIn("standard-us.md", targets)
        self.assertIn("scenarios-executables.md", targets)

    def test_s2_standard_us_points_to_canonical_ticket_template(self):
        text = _doc("standard-us.md")

        self.assertIn("ticket-ready.md", _link_targets("standard-us.md"))
        self.assertIn("graph: us-standard", text)
        self.assertIn("graph: us-test-only", text)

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

    def test_standard_us_reminder_matches_canonical_ticket_fields(self):
        text = _prose("standard-us.md")

        self.assertIn("Out of scope : <what this slice does not do>", text)
        self.assertIn("Empreinte : sha256:<checksum of this block without this line>", text)

    def test_acceptance_test_checksum_has_a_defined_provenance(self):
        ticket = _prose("ticket-ready.md")
        contract = _prose("verify-us-contract.md")

        self.assertIn("acceptance-test checksum", ticket)
        self.assertIn("recorded in the run alongside the ticket fingerprint", ticket)
        self.assertIn("path\\0content\\0", ticket)
        self.assertIn("sorted by their relative POSIX path", ticket)
        self.assertIn("SHA-256", ticket)
        self.assertIn("sha256:<64 lowercase hex>", ticket)
        self.assertIn("acceptance-test checksum", contract)
        self.assertIn("defined in ticket-ready.md §3", contract)
        self.assertIn("path\\0content\\0", contract)
        self.assertIn("sorted relative POSIX paths", contract)
        self.assertIn("SHA-256", contract)
        self.assertIn("sha256:", contract)

    def test_contract_separates_machine_verdict_from_review_human_columns(self):
        text = _prose("verify-us-contract.md")

        self.assertIn("machine verdict on the §1 subset only", text)
        self.assertIn("UNPROVEN pending them", text)
        self.assertIn("review/human columns", text)


if __name__ == "__main__":
    unittest.main()
