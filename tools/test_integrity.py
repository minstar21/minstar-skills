"""Local regressions using synthetic records only. Run with python -B tools/test_integrity.py."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

LIB = Path(__file__).resolve().parents[1] / "library"
STUDY = LIB / "examples/first-report/research"


def cli(tool, *args):
    return subprocess.run([sys.executable, "-B", "-X", "utf8", LIB / f"scripts/{tool}.py", *args],
                          capture_output=True, encoding="utf8")


class Integrity(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.source, self.report, self.rules = (root / n for n in ("rows.csv", "copy.md", "rules.json"))
        self.source.write_text("id,group,status,extra\n1,X,F,PRIVATE\n2,X,P,hidden\n"
                               "3,Y,F,a\n4,Y,P,b\n5,Y,P,c\n", encoding="utf8")
        self.report.write_text("2 of 5 valid inspections (40%) failed. X had the highest observed rate (50%).",
                               encoding="utf8")
        self.mapping = {"columns": {"id": "id", "region": "group", "status": "status"},
                        "statuses": {"F": "fail", "P": "pass"},
                        "regions": {key: {"ko": key, "en": key} for key in "XY"}}
        self.save()

    def save(self):
        self.rules.write_text(json.dumps(self.mapping), encoding="utf8")

    def check(self, *args):
        return cli("report_check", "table", self.source, self.report, "--lang", "en", "--mapping", self.rules, *args)

    def test_inspection(self):
        default = cli("csv_setup", "inspect", self.source)
        self.assertEqual(json.loads(default.stdout)["row_count"], 5)
        self.assertNotIn("PRIVATE", default.stdout)
        self.assertIn("PRIVATE", cli("csv_setup", "inspect", self.source, "--max-values", "1").stdout)

    def test_duplicate_key(self):
        self.rules.write_text('{"statuses": {},' + json.dumps(self.mapping)[1:], encoding="utf8")
        for result in (cli("csv_setup", "inspect", self.source, "--mapping", self.rules), self.check()):
            self.assertEqual(result.returncode, 2)
            self.assertIn("Duplicate JSON key", result.stderr)

    def test_mapping_comparison(self):
        previous = self.rules.with_name("previous.json")
        previous.write_text(self.rules.read_text(encoding="utf8"), encoding="utf8")

        def compare(status, changes, rows=None):
            result = cli("csv_setup", "inspect", self.source, "--mapping", self.rules,
                         "--previous-mapping", previous)
            self.assertEqual(result.returncode, 0 if status == "same_rules" else 2)
            expected = {"status": status, "changes": changes}
            if rows is not None:
                expected["rows"] = dict(zip(("input", "selected", "excluded"), rows))
            self.assertEqual(json.loads(result.stdout), expected)
            self.assertEqual(result.stderr, "")

        self.mapping["regions"] = {key: {"ko": key, "en": key, "code": code}
                                   for key, code in (("Y", "r2"), ("X", "r1"))}
        self.mapping.update(encoding="utf-8-sig", delimiter=",", where={})
        self.save()
        compare("same_rules", [], (5, 5, 0))

        for names in self.mapping["regions"].values():
            del names["code"]
        self.save()
        compare("changed", ["regions"], (5, 5, 0))

        self.mapping = json.loads(previous.read_text(encoding="utf8"))
        self.mapping["where"] = {"extra": ["PRIVATE", "hidden"]}
        self.save()
        compare("changed", ["where"], (5, 2, 3))
        previous.write_text(self.rules.read_text(encoding="utf8"), encoding="utf8")
        self.mapping["where"]["extra"].reverse()
        self.save()
        compare("same_rules", [], (5, 2, 3))

        self.source.write_text("id,group,status,extra\n1,X,F,outside\n", encoding="utf8")
        compare("no_selected_rows", [], (1, 0, 1))
        self.source.write_text("id,group,status,extra\n", encoding="utf8")
        compare("same_rules", [], (0, 0, 0))

        self.mapping["statuses"]["F"] = "pass"
        self.save()
        self.source.write_text("id,group,status,extra\n1,X,F,outside\n", encoding="utf8")
        compare("changed", ["statuses"], (1, 0, 1))
        self.source.write_text("id,group,status,extra\n1,X,UNKNOWN,PRIVATE\n", encoding="utf8")
        compare("invalid_source", ["statuses"])
        self.rules.write_text("null", encoding="utf8")
        compare("invalid_current_mapping", [])

        result = cli("csv_setup", "inspect", self.source, "--previous-mapping", previous)
        self.assertEqual(result.returncode, 2)
        self.assertIn("requires --mapping", result.stderr)

    def test_checked_scope_action(self):
        for format_name in ("json", "summary"):
            result = self.check("--format", format_name)
            self.assertEqual(result.returncode, 0)
            receipt = json.loads(result.stdout)
            self.assertEqual(receipt["scope"], "report-text")
            self.assertEqual(receipt["next_action"], "review_checked_scope")
            self.assertFalse(receipt["charts_checked"])
            self.assertFalse(receipt["summary_checked"])

    def test_group_identity(self):
        self.mapping["regions"]["Y"]["en"] = "ｘ"
        self.save()
        self.assertEqual(self.check().returncode, 2)
        result = cli("report_check", "table", self.source, self.report, "--lang", "ko",
                     "--mapping", self.rules, "--format", "status")
        self.assertEqual(json.loads(result.stdout)["status"], "unsupported")

    def test_group_correction(self):
        self.assertEqual(self.check().returncode, 0)
        original = self.report.read_text(encoding="utf8")
        for clause, code in [("Y recorded 33.33%.", 0), ("Y recorded 45%.", 1), ("Y and Y recorded 33.33%.", 1)]:
            self.report.write_text(original + " " + clause, encoding="utf8")
            result = self.check()
            self.assertEqual(result.returncode, code)
            if code:
                self.assertIn("33.33%", result.stdout)
                self.assertNotIn("Remove the zero-rate", result.stdout)

    def test_methods(self):
        plan = json.loads((STUDY / "plan.json").read_text(encoding="utf8"))
        plan.update(before="A", after="ａ", report_id="trial")
        self.rules.write_text(json.dumps(plan), encoding="utf8")
        result = cli("check_input", STUDY / "raw.json", "--plan", self.rules)
        self.assertIn("distinct", result.stdout)
        for flags in (["--before", "A", "--after", "a"], ["--before", "B", "--before", "A", "--after", "C"]):
            result = cli("research_claims", "audio", STUDY / "raw.json", self.report, *flags, "--cohort", "accepted")
            self.assertEqual(result.returncode, 2)
            self.assertRegex(result.stderr, "distinct|once")

    def test_third_method(self):
        row = {"id": "1", "alignment": "accepted", "labels": {"base": "other", "A": "other", "a": "target"}}
        self.source.write_text(json.dumps({"rows": [row]}), encoding="utf8")
        self.report.write_text("A accuracy is 100%.", encoding="utf8")
        result = cli("research_claims", "audio", self.source, self.report, "--before", "base",
                     "--after", "a", "--cohort", "accepted")
        self.assertEqual(result.returncode, 2)
        self.assertIn("distinct", result.stderr)

    def test_handoff(self):
        for expected, text in [(0, None), (1, "1 of 5 valid inspections (20%) failed."), (2, "PRIVATE details.")]:
            if text:
                self.report.write_text(text, encoding="utf8")
            result = self.check("--format", "status")
            self.assertEqual(result.returncode, expected)
            self.assertEqual(set(json.loads(result.stdout)), {"scope", "status", "exit_code", "complete"})
            self.assertNotIn("PRIVATE", result.stdout + result.stderr)
        self.source.unlink()
        result = self.check("--format", "status")
        self.assertEqual(json.loads(result.stdout)["status"], "invalid_input")
        self.assertFalse(result.stderr)

    def test_research_handoff(self):
        draft = (STUDY / "en/draft.md").read_text(encoding="utf8")
        for report, expected, complete in [(draft, 1, True), (draft.replace("5/8", "3/6"), 0, True),
                                           (draft.replace("3/6", "PRIVATE"), 1, False)]:
            self.report.write_text(report, encoding="utf8")
            result = cli("report_check", "research", STUDY / "raw.json", self.report,
                         "--plan", STUDY / "plan.json", "--format", "status")
            self.assertEqual(result.returncode, expected)
            self.assertEqual(json.loads(result.stdout)["scope"], "research")
            self.assertEqual(json.loads(result.stdout)["complete"], complete)
            self.assertNotRegex(result.stdout, "baseline|PRIVATE")

    def test_fail_closed(self):
        marker = self.report.with_suffix(".done")
        command = ["--on-match", sys.executable, "-c", "import pathlib,sys; pathlib.Path(sys.argv[1]).touch()", marker]
        self.assertEqual(self.check("--format", "status", *command).returncode, 2)
        for claim, code in [("unrecognized", 2), ("0 of 5 valid inspections (0%) failed.", 1)]:
            self.report.write_text(claim, encoding="utf8")
            self.assertEqual(self.check(*command).returncode, code)
        self.assertFalse(marker.exists())

    def test_after_check(self):
        result = self.check("--on-match", sys.executable, "-c", "raise SystemExit(7)", "PRIVATE")
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("PRIVATE", result.stderr)
        self.assertIn("7", result.stderr)


if __name__ == "__main__":
    unittest.main()
