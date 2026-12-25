import unittest
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs" / "agent-kit"


class MvpTemplatesTest(unittest.TestCase):
    def test_s1_ready_ticket_template_lists_mandatory_fields_and_freeze_rule(self):
        text = (DOCS / "ticket-ready.md").read_text(encoding="utf-8")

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
        for rule in (
            "Concrete values",
            "Exact `Then`",
            "Limits included",
            "Named test carries `S<n>`",
            "One scenario, one behavior",
        ):
            self.assertIn(rule, text)
        for freeze in ("READY = frozen", "Checksum recorded in the run", "Local copy is a snapshot"):
            self.assertIn(freeze, text)

        self.assertIn("](standard-us.md)", text)
        self.assertIn("](scenarios-executables.md)", text)

    def test_s2_standard_us_points_to_canonical_ticket_template(self):
        text = (DOCS / "standard-us.md").read_text(encoding="utf-8")

        self.assertIn("[`ticket-ready.md`](ticket-ready.md)", text)
        self.assertIn("graph: us-standard", text)
        self.assertIn("graph: us-test-only", text)

    def test_s3_verify_us_contract_separates_machine_checks_and_limits(self):
        text = (DOCS / "verify-us-contract.md").read_text(encoding="utf-8")

        for check in (
            "Executable link exists",
            "Green on the final tree",
            "Red first on the base",
            "Acceptance tests unchanged since approval",
        ):
            self.assertIn(check, text)
        for verdict in ("`COMPLIANT`", "`NON-COMPLIANT`", "`UNPROVEN`"):
            self.assertIn(verdict, text)
        self.assertIn("## 2. Non-machine limits", text)
        for limit in ("Assertion of the concrete Then values", "Test sensitivity", "Out-of-scope intent", "PO arbitration"):
            self.assertIn(limit, text)

    def test_contract_mentions_command_without_dead_relative_link(self):
        text = (DOCS / "verify-us-contract.md").read_text(encoding="utf-8")

        self.assertIn("`/verify-us`", text)
        self.assertNotIn("](../../commands/", text)

    def test_contract_allows_named_test_and_feature_step_links(self):
        text = (DOCS / "verify-us-contract.md").read_text(encoding="utf-8")

        self.assertIn("`feature + step`", text)
        self.assertIn("outside the M2 deterministic subset", text)

    def test_standard_us_reminder_matches_canonical_ticket_fields(self):
        text = (DOCS / "standard-us.md").read_text(encoding="utf-8")

        self.assertIn("Out of scope : <what this slice does not do>", text)
        self.assertIn("Empreinte : sha256:<checksum of this block without this line>", text)

    def test_acceptance_test_checksum_has_a_defined_provenance(self):
        ticket = (DOCS / "ticket-ready.md").read_text(encoding="utf-8")
        contract = (DOCS / "verify-us-contract.md").read_text(encoding="utf-8")

        self.assertIn("acceptance-test checksum", ticket)
        self.assertIn("recorded in the run alongside the ticket fingerprint", ticket)
        self.assertIn("acceptance-test checksum", contract)
        self.assertIn("[ticket-ready.md](ticket-ready.md) §3", contract)

    def test_contract_separates_machine_verdict_from_non_machine_columns(self):
        text = (DOCS / "verify-us-contract.md").read_text(encoding="utf-8")

        self.assertIn("**machine verdict** on the §1 subset only", text)
        self.assertIn("`UNPROVEN` pending them", text)

    def test_ticket_ready_lists_out_of_scope_field(self):
        text = (DOCS / "ticket-ready.md").read_text(encoding="utf-8")

        self.assertIn("Out of scope : <what this slice does not do>", text)
        self.assertIn("- `Out of scope` — what the slice explicitly excludes", text)


if __name__ == "__main__":
    unittest.main()
