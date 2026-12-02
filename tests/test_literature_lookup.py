import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


path = Path(__file__).resolve().parents[1] / "skills/math-research/scripts/find_literature_source.py"
spec = importlib.util.spec_from_file_location("literature_lookup", path)
lookup = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lookup
spec.loader.exec_module(lookup)

SHA = "a" * 64
FIRST = "2026-11-26T18:00:00+08:00"
SECOND = "2026-11-27T09:00:00+08:00"


def source(name, *lines, collection="historical"):
    header = ["## Example study", "- 原件。SHA-256 " + SHA + "。"]
    return next(lookup.section_occurrences(Path(name), header + list(lines), collection, "- 原件"))


class ReviewRecordsTests(unittest.TestCase):
    def test_adopted_component_review_preserves_prior_adoption(self):
        review = f"- 复核记录。{SECOND}。adopted-local。component。"
        route = "math-gamma-multiple-laguerre-approximants"
        disposition = f"- 复核处置。{SECOND}。adopted-component-rechecked。{route}@{SHA}。"
        adopted = source("accepted.md", "- 已采用构件。精确算术。", review, disposition,
                         collection="supplemental")
        self.assertEqual(adopted.review_disposition, "adopted-component-rechecked")
        self.assertTrue(adopted.adoption_recorded)
        self.assertFalse(adopted.dependency_rechecked)
        with self.assertRaisesRegex(ValueError, "prior recorded adoption"):
            source("unadopted.md", review, disposition, collection="supplemental")
        with self.assertRaisesRegex(ValueError, "requires an installed skill route"):
            source("unrouted.md", "- 已采用构件。精确算术。", review,
                   f"- 复核处置。{SECOND}。adopted-component-rechecked。-。",
                   collection="supplemental")

    def test_adopted_citation_keeps_adoption_separate_from_dependency_review(self):
        review = f"- 复核记录。{SECOND}。adopted-local。citation。"
        route = f"probability-variational-limits@{SHA}"
        disposition = f"- 复核处置。{SECOND}。adopted-citation-rechecked。{route}。"
        row = source("version.md", "- 已采用构件。已登记使用范围。", review, disposition,
                     collection="supplemental")
        self.assertEqual(row.review_scope, "citation")
        self.assertEqual(row.review_disposition, "adopted-citation-rechecked")
        self.assertTrue(row.adoption_recorded)
        self.assertFalse(row.dependency_rechecked)
        with self.assertRaisesRegex(ValueError, "prior recorded adoption"):
            source("only-citation.md", review, disposition, collection="supplemental")

    def test_latest_dated_review_controls_filter_and_keeps_old_location(self):
        old = source("old.md", "- 待核。依赖待提供。", "- 依赖复核。旧范围。")
        interim = source("interim.md", f"- 复核记录。{FIRST}。candidate。dependency。")
        current = source("current.md", f"- 复核记录。{SECOND}。existing。statement。")
        occurrences = [current, old, interim]
        result = lookup.search_occurrences(occurrences, "", [], None, "existing")
        self.assertEqual(result[SHA][0], current)
        self.assertCountEqual(result[SHA], occurrences)
        self.assertEqual(lookup.summarize(result, occurrences)["historical"]["statuses"], {"existing": 1})
        self.assertEqual(lookup.location_fields(old, current)["current"], False)
        self.assertEqual(lookup.location_fields(current, current)["review_scope"], "statement")

    def test_explicit_adoption_is_separate_from_current_label(self):
        review = f"- 复核记录。{FIRST}。adopted-local。component。"
        unsupported = source("only-label.md", review, collection="recent")
        callable_record = source("explicit-link.md", review, "- 已采用构件。见方法。", collection="recent")
        self.assertFalse(lookup.search_occurrences([unsupported], "", [], None, "adopted"))
        self.assertIn(SHA, lookup.search_occurrences([callable_record], "", [], None, "adopted"))

    def test_multiple_status_filters_combine_current_dispositions_and_adoptions(self):
        candidate = source("candidate.md", f"- 复核记录。{FIRST}。candidate。dependency。")
        held = source("held.md", f"- 复核记录。{FIRST}。held。dependency。", collection="recent")
        usable = source("usable.md", f"- 复核记录。{FIRST}。scoped-reference。statement。",
                        "- 已采用构件。见方法。", collection="supplemental")
        occurrences = [candidate, held, usable]
        result = lookup.search_occurrences(occurrences, "", [], None, ["candidate", "held"])
        self.assertCountEqual(result[SHA], [candidate, held])
        self.assertCountEqual(
            lookup.search_occurrences(occurrences, "", [], None, ["held", "adopted"])[SHA],
            [held, usable],
        )
        self.assertEqual(lookup.search_occurrences(occurrences, "", [], None, "existing")[SHA], [usable])

    def test_equal_timestamp_with_conflicting_dispositions_is_rejected(self):
        old = source("one.md", f"- 复核记录。{FIRST}。hold。dependency。")
        new = source("two.md", f"- 复核记录。{FIRST}。existing。statement。")
        with self.assertRaisesRegex(ValueError, "conflicting review records"):
            lookup.current_records([old, new])

    def test_review_disposition_present_only_at_its_dated_scope(self):
        route = f"probability-martingale-stopping@{'e' * 64}"
        entries = [f"- 复核记录。{FIRST}。citation。citation。",
                   f"- 复核处置。{FIRST}。citation-only。{route}。"]
        old = source("old.md", *entries, collection="active")
        self.assertEqual(old.review_disposition, "citation-only")
        self.assertEqual(lookup.location_fields(old, old)["reviewed_routes"],
                         {"probability-martingale-stopping": "e" * 64})
        refreshed = source("updated.md", *entries, f"- 复核记录。{SECOND}。citation。citation。",
                           collection="active")
        self.assertIsNone(refreshed.review_disposition)

    def test_invalid_scope_and_duplicate_reviewed_route_reject(self):
        route = f"math-research@{'c' * 64}"
        review = f"- 复核记录。{FIRST}。citation。citation。"
        with self.assertRaisesRegex(ValueError, "does not match its status and scope"):
            source("bad-scope.md", review, f"- 复核处置。{FIRST}。dependency-rechecked。{route}。")
        with self.assertRaisesRegex(ValueError, "duplicate reviewed route"):
            source("duplicated.md", review, f"- 复核处置。{FIRST}。citation-only。{route},{route}。")

    def test_existing_methods_keep_dependency_and_context_distinct(self):
        route = f"math-c01-semidefinite-lifting@{'b' * 64}"
        dependency = source("used.md", f"- 复核记录。{FIRST}。existing。dependency。",
                            f"- 复核处置。{FIRST}。existing-method-rechecked。{route}。")
        context = source("background.md", "- 依赖复核。历史结论。",
                         f"- 复核记录。{FIRST}。existing。context。",
                         f"- 复核处置。{FIRST}。existing-context-reviewed。{route}。")
        self.assertEqual(dependency.classification, "existing")
        self.assertEqual(dependency.review_disposition, "existing-method-rechecked")
        self.assertTrue(dependency.dependency_rechecked)
        self.assertFalse(dependency.adoption_recorded)
        self.assertEqual(context.classification, "existing")
        self.assertEqual(context.review_disposition, "existing-context-reviewed")
        self.assertFalse(context.dependency_rechecked)

    def test_existing_method_review_cannot_have_an_empty_route(self):
        with self.assertRaisesRegex(ValueError, "requires an installed skill route"):
            source("unrouted.md", f"- 复核记录。{FIRST}。existing。dependency。",
                   f"- 复核处置。{FIRST}。existing-method-rechecked。-。")

    def test_scoped_context_keeps_scoped_status_without_actual_dependency(self):
        route = f"math-euler-constant-irrationality@{'9' * 64}"
        entry = source("context.md", "- 依赖复核。旧条目。",
                       f"- 复核记录。{FIRST}。scoped-reference。context。",
                       f"- 复核处置。{FIRST}。scoped-context-reviewed。{route}。")
        self.assertEqual(entry.classification, "scoped-reference")
        self.assertEqual(entry.review_disposition, "scoped-context-reviewed")
        self.assertFalse(entry.dependency_rechecked)
        self.assertFalse(entry.adoption_recorded)

    def test_openai_role_is_bound_to_the_current_table_classification(self):
        route = f"math-n03-oscillation-and-geometric-remainder@{'8' * 64}"
        with tempfile.TemporaryDirectory() as temp:
            skills = Path(temp)
            directory = skills / "math-research/references/openai-sources"
            directory.mkdir(parents=True)
            rows = f"| 1 | Example | {SHA} | math-n03-oscillation-and-geometric-remainder |\n"
            table = directory / "scoped-reference.md"
            table.write_text(rows)
            companion = directory / "review-dispositions.md"
            companion.write_text(
                f"## Example\n- 原件。SHA-256 {SHA}。\n"
                f"- 复核记录。{FIRST}。scoped-reference。context。\n"
                f"- 复核处置。{FIRST}。scoped-context-reviewed。{route}。\n"
            )
            with patch.object(lookup, "SKILLS", skills):
                result = lookup.search(["openai"], SHA, [], None)[SHA]
                self.assertEqual(len(result), 2)
                self.assertEqual(result[0].path, companion)
                self.assertIn("math-n03-oscillation-and-geometric-remainder |", result[0].evidence)
                self.assertEqual(result[0].review_disposition, "scoped-context-reviewed")
                table.rename(directory / "installed.md")
                result = lookup.search(["openai"], SHA, [], None)[SHA]
                self.assertEqual(len(result), 1)
                self.assertEqual(result[0].classification, "installed")
                self.assertTrue(result[0].adoption_recorded)

    def test_cogentic_review_requires_a_matching_table_row_and_keeps_adoption(self):
        skill = "math-logrank-rectangle-rank-halving"
        route = f"{skill}@{'8' * 64}"
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp) / "math-research/references"
            directory.mkdir(parents=True)
            book = directory / "google-cogentic-2026-11-25.md"
            review = (
                f"## Example\n- 原件。SHA-256 {SHA}。\n"
                f"- 复核记录。{FIRST}。existing。dependency。\n"
                f"- 复核处置。{FIRST}。existing-method-rechecked。{route}。\n"
            )
            row = f"| file.pdf | 3 | {SHA} | Example | {skill} | 已采用构件 |\n\n"
            book.write_text(row + review)
            with patch.object(lookup, "SKILLS", Path(temp)):
                result = lookup.search(["cogentic"], SHA, [], None)[SHA]
                self.assertEqual(len(result), 2)
                table_row = next(item for item in result if item.reviewed_at is None)
                self.assertEqual(table_row.classification, "existing")
                self.assertEqual(result[0].review_disposition, "existing-method-rechecked")
                self.assertEqual(result[0].classification, "existing")
                self.assertTrue(result[0].adoption_recorded)
                self.assertTrue(result[0].dependency_rechecked)
                self.assertIn(row.strip(), result[0].evidence)
                self.assertIn(SHA, lookup.search(["cogentic"], SHA, [], None, "adopted-local"))
                book.write_text(review)
                self.assertFalse(lookup.search(["cogentic"], SHA, [], None))

    def test_cogentic_version_only_original_is_searchable_without_adoption(self):
        original = "c" * 64
        current = "d" * 64
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp) / "math-research/references"
            directory.mkdir(parents=True)
            book = directory / "google-cogentic-2026-11-25.md"
            book.write_text(
                "| 版本 | 页数 | SHA-256 | 论文 | 相关技能 | 处理状态 |\n"
                "| --- | ---: | --- | --- | --- | --- |\n"
                f"| first release | 36 | {original} | Prophet | probability-prophet-online-selection | 版本与引用 |\n"
                f"| revision | 36 | {current} | Prophet | probability-prophet-online-selection | 已采用构件 |\n"
            )
            with patch.object(lookup, "SKILLS", Path(temp)):
                records = lookup.search(["cogentic"], original, [], None)[original]
                self.assertEqual(len(records), 1)
                self.assertEqual(records[0].classification, "citation")
                self.assertFalse(records[0].adoption_recorded)
                self.assertFalse(lookup.search(["cogentic"], original, [], None, "adopted-local"))
                self.assertIn(current, lookup.search(["cogentic"], current, [], None, "adopted-local"))

    def test_cogentic_book_keeps_eight_callable_identities_and_one_original_version(self):
        occurrences = list(lookup.source_occurrences(["cogentic"]))
        all_records = lookup.search_occurrences(occurrences, "", [], None)
        callable_records = lookup.search_occurrences(occurrences, "", [], None, "adopted-local")
        first_release = "ccaae3a13b5307bd9999f57b5abe9840f36b96533bd72de2de44e4ff15fb3e8f"
        self.assertEqual(lookup.summarize(all_records, occurrences)["cogentic"], {
            "originals": 9,
            "statuses": {"citation": 1, "existing": 8},
            "recorded_adoptions": 8,
        })
        self.assertEqual(len(callable_records), 8)
        self.assertNotIn(first_release, callable_records)
        self.assertEqual(all_records[first_release][0].classification, "citation")
        self.assertFalse(all_records[first_release][0].adoption_recorded)

    def test_version_relation_retains_version_class_and_no_adoption(self):
        reviewed = source("archive-version.md",
                          f"- 复核记录。{FIRST}。version-only。citation。",
                          f"- 复核处置。{FIRST}。version-relation-reviewed。-。",
                          collection="gamma")
        self.assertEqual(reviewed.classification, "version-only")
        self.assertEqual(reviewed.review_disposition, "version-relation-reviewed")
        self.assertFalse(reviewed.adoption_recorded)
        self.assertFalse(reviewed.dependency_rechecked)

    def test_review_requires_time_zone(self):
        with self.assertRaisesRegex(ValueError, "requires a time zone"):
            source("invalid.md", "- 复核记录。2026-11-26T12:00:00。citation。citation。")


if __name__ == "__main__":
    unittest.main()
