from hashlib import sha256
import json
from pathlib import Path
import subprocess
from types import SimpleNamespace
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_literature_review_queue import promotion_gate, recorded_outcome, skill_fingerprint


class ReviewQueueTests(unittest.TestCase):
    def test_route_fingerprint_invalidates_closed_review(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp)
            route = "probability-spectral-perturbation-certificates"
            skill = repo / "skills" / route
            skill.mkdir(parents=True)
            entry = skill / "SKILL.md"
            entry.write_text("Citation role: fixed original.\n")
            fingerprint = lambda name: skill_fingerprint(repo, name)
            item = SimpleNamespace(review_disposition="citation-only", classification="citation",
                                   reviewed_routes=((route, fingerprint(route)),))
            self.assertEqual(recorded_outcome("citation",[item],[route],fingerprint)[:2],
                             ("citation-only","route-bound-review"))
            self.assertIsNone(recorded_outcome("citation",[item],[route,"probability-nonlinear-law-dynamics"],fingerprint))
            entry.write_text("Changed use: depends on the theorem.\n")
            self.assertIsNone(recorded_outcome("citation",[item],[route],fingerprint))

    def test_role_ledger_updates_leave_the_gamma_route_fingerprint_stable(self):
        with tempfile.TemporaryDirectory() as temp:
            repository = Path(temp)
            name = "math-euler-constant-irrationality"
            skill = repository / "skills" / name
            reference = skill / "references"
            reference.mkdir(parents=True)
            entry = skill / "SKILL.md"
            entry.write_text("Method.\n")
            ledger = reference / "source-scope-gamma.md"
            ledger.write_text("Review.\n")
            before = skill_fingerprint(repository, name)
            ledger.write_text("Reviewed more papers.\n")
            self.assertEqual(skill_fingerprint(repository, name), before)
            entry.write_text("Modified method.\n")
            self.assertNotEqual(skill_fingerprint(repository, name), before)

    def test_research_route_digest_ignores_a_self_routing_review(self):
        with tempfile.TemporaryDirectory() as temp:
            repository = Path(temp)
            name = "math-research"
            ledger = repository / "skills" / name / "references/supplemental-sources/collection-08.md"
            ledger.parent.mkdir(parents=True)
            original = "# Periods\n- 引用与范围。文献仅用于定义。\n"
            ledger.write_text(original)
            fingerprint = skill_fingerprint(repository, name)
            receipt = (
                "\n- 复核记录。2026-12-01T11:03:00+08:00。citation。citation。\n"
                f"- 复核处置。2026-12-01T11:03:00+08:00。citation-only。{name}@{fingerprint}。\n"
                "- 处置依据。核对原文。\n"
            )
            ledger.write_text(original + receipt)
            self.assertEqual(skill_fingerprint(repository, name), fingerprint)
            ledger.write_text(original.replace("定义", "定理") + receipt)
            self.assertNotEqual(skill_fingerprint(repository, name), fingerprint)

    def test_existing_review_keeps_existing_status_and_reopens_changed_use(self):
        route = "probability-prophet-online-selection"
        other = "math-e04-snell-envelope-optimal-stopping"
        old = SimpleNamespace(review_disposition=None, classification="existing")
        self.assertIsNone(recorded_outcome("existing", [old], [route], lambda _: "new"))
        for outcome in ("existing-method-rechecked", "existing-context-reviewed"):
            item = SimpleNamespace(review_disposition=outcome, classification="existing",
                                   reviewed_routes=((route, "old"),))
            self.assertEqual(recorded_outcome("existing", [item], [route], lambda _: "old")[:2],
                             (outcome, "route-bound-review"))
            self.assertIsNone(recorded_outcome("existing", [item], [route, other], lambda _: "old"))
            self.assertIsNone(recorded_outcome("existing", [item], [route], lambda _: "new"))
            self.assertIsNone(recorded_outcome("scoped-reference", [item], [route], lambda _: "old"))

    def test_any_routed_citation_is_actionable(self):
        item = SimpleNamespace(collection="historical",evidence="Citation only.")
        action = promotion_gate("citation",[item],["math-b03-generalized-moments"])
        self.assertEqual(action["action"],"audit-routed-citation-role")
        self.assertEqual(promotion_gate("citation",[item],[])["action"],"retain-citation-only")


    def test_unindexed_archive_identity_is_a_single_actionable_item(self):
        repository = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            archive = directory / "library"
            (archive / "duplicate").mkdir(parents=True)
            contents = b"%PDF-1.7\x20new-unindexed-source\n"
            (archive / "new-paper.PDF").write_bytes(contents)
            (archive / "duplicate/copy.pdf").write_bytes(contents)
            (archive / "ignore.txt").write_text("unrelated text")
            inventory = directory / "inventory.json"
            output = directory / "result.json"
            subprocess.run([sys.executable, "-B",
                            repository / "scripts/build_literature_archive_inventory.py",
                            archive, inventory, "--workers", "2"],
                           check=True, capture_output=True, text=True)
            subprocess.run([sys.executable, "-B",
                            repository / "scripts/build_literature_review_queue.py",
                            repository, output, "--inventory", inventory],
                           check=True, capture_output=True, text=True)
            scans = json.loads(inventory.read_text())
            for row in scans:
                self.assertEqual(row["bytes"], len(contents))
                self.assertEqual(row["sha256"], sha256(contents).hexdigest())
            report = json.loads(output.read_text())
            self.assertEqual(report["archive_distinct"], 1)
            self.assertEqual(report["indexed_archive_identities"], 0)
            self.assertEqual(report["classified_archive_identities"], 0)
            self.assertEqual(report["follow_up_counts"], {"identify-unindexed-source": 1})
            item, = report["follow_up_items"]
            self.assertEqual(item["sha256"], sha256(contents).hexdigest())
            self.assertEqual(item["archive_paths"], ["duplicate/copy.pdf", "new-paper.PDF"])
            self.assertEqual(item["current_state"], "unmatched")
            self.assertEqual(item["index_records"], [])


if __name__ == "__main__":
    unittest.main()
