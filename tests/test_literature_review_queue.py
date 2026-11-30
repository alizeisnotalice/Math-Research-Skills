from pathlib import Path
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

    def test_any_routed_citation_is_actionable(self):
        item = SimpleNamespace(collection="historical",evidence="Citation only.")
        action = promotion_gate("citation",[item],["math-b03-generalized-moments"])
        self.assertEqual(action["action"],"audit-routed-citation-role")
        self.assertEqual(promotion_gate("citation",[item],[])["action"],"retain-citation-only")


if __name__ == "__main__":
    unittest.main()
