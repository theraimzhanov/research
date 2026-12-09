"""Synthetic parser fixtures, never benchmark observations."""
import json
import unittest

from mobiledev_dataset_audit import audit


class DatasetAuditTests(unittest.TestCase):
    def fixture(self):
        row = {"instance_id": "example__app-1", "org": "example", "repo": "app",
               "lang": "dart", "base": {"sha": "a" * 40}, "resolved_issues": [],
               "issue_urls": [], "f2p_tests": {"test": {"test": "FAIL", "fix": "PASS"}},
               "n2p_tests": {}, "p2p_tests": {}, "s2p_tests": {},
               "test_command": "example command; not executed", "fix_patch": "diff", "test_patch": "diff"}
        paper = [{"repository": "example/app", "framework": "Flutter", "tasks": "1"}]
        return row, paper

    def test_native_and_string_encoded_nested_fields(self):
        row, paper = self.fixture()
        first = audit([json.dumps(row)], paper)
        row["base"] = json.dumps(row["base"])
        row["f2p_tests"] = json.dumps(row["f2p_tests"])
        second = audit([json.dumps(row)], paper)
        for result in (first, second):
            self.assertEqual(result["nested_decode_errors"], [])
            self.assertEqual(result["invalid_base_sha_instance_ids"], [])
            self.assertEqual(result["no_recorded_f2p_or_n2p_instance_ids"], [])

    def test_nan_is_diagnosed_without_becoming_an_executable_command(self):
        row, paper = self.fixture()
        row["test_command"] = float("nan")
        result = audit([json.dumps(row)], paper)
        self.assertEqual(result["strict_json_invalid_records"], 1)
        self.assertEqual(result["unusable_test_command_instance_ids"], [row["instance_id"]])
        self.assertEqual(result["nonfinite_top_level_values_by_field"], {"test_command": 1})
        json.dumps(result, allow_nan=False)

    def test_duplicates_and_missing_tests_are_findings(self):
        row, paper = self.fixture()
        row["f2p_tests"] = {}
        result = audit([json.dumps(row)] * 2, paper)
        self.assertEqual(result["duplicate_instance_ids"], [row["instance_id"]])
        self.assertFalse(result["repository_count_comparisons"][0]["matches"])
        self.assertEqual(len(result["no_recorded_f2p_or_n2p_instance_ids"]), 2)

    def test_bad_nested_json_and_blank_command_are_reported(self):
        row, paper = self.fixture()
        row["base"] = "not JSON"
        row["test_command"] = "   "
        result = audit([json.dumps(row)], paper)
        self.assertEqual(result["nested_decode_errors"][0]["field"], "base")
        self.assertEqual(result["invalid_base_sha_instance_ids"], [row["instance_id"]])
        self.assertEqual(result["unusable_test_command_count"], 1)

    def test_unknown_repository_is_not_silently_classified(self):
        row, paper = self.fixture()
        row["repo"] = "unmapped"
        with self.assertRaisesRegex(ValueError, "Unmapped repositories"):
            audit([json.dumps(row)], paper)


if __name__ == "__main__":
    unittest.main()
