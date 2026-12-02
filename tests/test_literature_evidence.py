from pathlib import Path
import sys
import unittest
from datetime import datetime, timezone
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_literature_evidence import evidence_flags, preferred_state


class LiteratureEvidenceTests(unittest.TestCase):
    def test_installed_adoption_is_not_an_independent_proof_requirement(self):
        item = SimpleNamespace(
            collection="openai", classification="installed", reviewed_at=None,
            review_disposition=None, dependency_rechecked=False, adoption_recorded=True,
            evidence="- method installed\n", reviewed_routes=(),
        )
        self.assertEqual(preferred_state([item]), "installed")
        flags = evidence_flags(Path("/definitely/missing"), "installed", [item], lambda _: "unused")
        self.assertTrue(flags["openai_installed_adoption"])
        self.assertFalse(flags["independent_proof_review_required"])
        self.assertFalse(flags["dated_scope_review"])

    def test_active_review_is_separate_from_classification(self):
        item = SimpleNamespace(
            collection="historical", classification="existing", reviewed_at=None,
            review_disposition=None, dependency_rechecked=False, adoption_recorded=False,
            evidence="No installed route.\n", reviewed_routes=(),
        )
        flags = evidence_flags(Path("/definitely/missing"), "existing", [item], lambda _: "unused")
        self.assertFalse(flags["dated_scope_review"])
        self.assertFalse(flags["explicit_disposition"])
        self.assertFalse(flags["current_route_bound_disposition"])

    def test_legacy_scope_receipt_is_not_a_current_route_binding(self):
        reviewed_at = datetime(2026, 12, 2, tzinfo=timezone.utc)
        marker = f"- 复核记录。{reviewed_at.isoformat()}。citation。citation。"
        item = SimpleNamespace(
            collection="historical", classification="citation", reviewed_at=reviewed_at,
            review_scope="citation", review_disposition=None, dependency_rechecked=False,
            adoption_recorded=False,
            evidence=f"{marker}\n- 引用核对。{'x' * 41}\n", reviewed_routes=(),
        )
        flags = evidence_flags(Path("/definitely/missing"), "citation", [item], lambda _: "unused")
        self.assertFalse(flags["current_route_bound_disposition"])
        self.assertTrue(flags["current_legacy_scope_review"])
        self.assertEqual(flags["disposition_evidence_kind"], "existing-reviewed-scope")


if __name__ == "__main__":
    unittest.main()
