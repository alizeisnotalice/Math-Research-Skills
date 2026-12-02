import json
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class LocalLiteratureWorklistTests(unittest.TestCase):
    def run_worklist(self, evidence, output, root, inventory):
        repository = Path(__file__).resolve().parents[1]
        subprocess.run(
            [sys.executable, "-B", repository / "scripts/build_local_literature_worklist.py",
             evidence, output, "--local-inventory", root, inventory, "--workers", "2"],
            check=True, capture_output=True, text=True,
        )
        return json.loads(output.read_text())

    @staticmethod
    def evidence_for(digest, classification="existing"):
        return {
            "identities": [{
                "sha256": digest,
                "kind": "indexed",
                "classification": classification,
                "evidence": {"routes": ["math-euler-constant-irrationality"],
                             "current_route_bound_disposition": False},
                "index_records": [{"collection": "historical", "line": 7}],
            }],
        }

    def test_wrong_digest_candidate_falls_back_to_verified_duplicate(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "papers"
            root.mkdir()
            wanted = b"%PDF-1.7 verified original"
            digest = sha256(wanted).hexdigest()
            (root / "wrong.pdf").write_bytes(b"%PDF-1.7 wrong file")
            right = root / "right.pdf"
            right.write_bytes(wanted)
            evidence = Path(temporary) / "evidence.json"
            inventory = Path(temporary) / "inventory.json"
            output = Path(temporary) / "worklist.json"
            evidence.write_text(json.dumps(self.evidence_for(digest)))
            inventory.write_text(json.dumps([
                {"path": "wrong.pdf", "sha256": digest},
                {"path": "right.pdf", "sha256": digest, "bytes": len(wanted)},
            ]))
            report = self.run_worklist(evidence, output, root, inventory)
            item, = report["identities"]
            self.assertEqual(item["verified_path"], str(right.resolve()))
            self.assertEqual(item["local_evidence_status"], "verified_local_original")
            self.assertEqual([attempt["status"] for attempt in item["candidate_attempts"]],
                             ["sha256_mismatch", "verified"])

    def test_missing_local_candidate_has_no_invented_disposition(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "papers"
            root.mkdir()
            wanted = sha256(b"missing").hexdigest()
            evidence = Path(temporary) / "evidence.json"
            inventory = Path(temporary) / "inventory.json"
            output = Path(temporary) / "worklist.json"
            evidence.write_text(json.dumps(self.evidence_for(wanted, "citation")))
            inventory.write_text("[]")
            report = self.run_worklist(evidence, output, root, inventory)
            item, = report["identities"]
            self.assertIsNone(item["verified_path"])
            self.assertEqual(item["local_evidence_status"], "no_recorded_local_candidate")
            self.assertEqual(item["classification"], "citation")
            self.assertEqual(item["routes"], ["math-euler-constant-irrationality"])
            self.assertNotIn("disposition", item)

    def test_parent_escape_is_rejected_without_reading_outside_root(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            root = base / "papers"
            root.mkdir()
            outside = base / "outside.pdf"
            contents = b"%PDF-1.7 outside"
            outside.write_bytes(contents)
            digest = sha256(contents).hexdigest()
            evidence = base / "evidence.json"
            inventory = base / "inventory.json"
            output = base / "worklist.json"
            evidence.write_text(json.dumps(self.evidence_for(digest)))
            inventory.write_text(json.dumps([{"path": "../outside.pdf", "sha256": digest}]))
            report = self.run_worklist(evidence, output, root, inventory)
            item, = report["identities"]
            self.assertIsNone(item["verified_path"])
            self.assertEqual(item["local_evidence_status"], "path_or_root_unavailable")
            self.assertEqual(item["candidate_attempts"][0]["status"], "unsafe_inventory_path")

    def test_output_symlink_to_source_pdf_is_refused_without_overwrite(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            root = base / "papers"
            root.mkdir()
            source = root / "source.pdf"
            contents = b"%PDF-1.7 preserved source"
            source.write_bytes(contents)
            digest = sha256(contents).hexdigest()
            evidence = base / "evidence.json"
            inventory = base / "inventory.json"
            output = base / "worklist.json"
            evidence.write_text(json.dumps(self.evidence_for(digest)))
            inventory.write_text(json.dumps([{"path": "source.pdf", "sha256": digest}]))
            output.symlink_to(source)
            repository = Path(__file__).resolve().parents[1]
            completed = subprocess.run(
                [sys.executable, "-B", repository / "scripts/build_local_literature_worklist.py",
                 evidence, output, "--local-inventory", root, inventory],
                capture_output=True, text=True,
            )
            self.assertNotEqual(completed.returncode, 0)
            self.assertIn("symbolic-link output", completed.stderr)
            self.assertEqual(source.read_bytes(), contents)


if __name__ == "__main__":
    unittest.main()
