"""Local regressions using synthetic records only. Run with python -B tools/test_integrity.py."""
import hashlib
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

    def pinned_check(self, *args):
        digests = [hashlib.sha256(p.read_bytes()).hexdigest() for p in (self.source, self.rules)]
        return self.check('--preview-sha256', *digests, *args)

    def test_empty_scope_requires_review_before_match(self):
        self.mapping['where'] = {'extra': ['Z']}
        self.save()
        marker = self.rules.with_name('after.txt')
        cmd = ('--on-match', sys.executable, '-c', f'open({str(marker)!r}, "w").close()')
        result = self.pinned_check(*cmd)
        self.assertEqual(result.returncode, 2)
        self.assertIn('All rows were excluded', result.stderr)
        self.assertFalse(marker.exists())
        unavailable = ("Across the listed regions, the overall failure rate is unavailable because no "
                       "inspections had a valid result. X and Y had no valid inspections, so their rates are unavailable.")
        original = self.report.read_bytes()
        self.report.write_text(unavailable, encoding="utf8")
        status = self.check("--format", "status")
        self.assertEqual(status.returncode, 2)
        self.assertEqual(json.loads(status.stdout), dict(scope="table", status="invalid_input",
                                                        exit_code=2, complete=False))
        self.report.write_bytes(original)
        self.source.write_text('id,group,status,extra\n', encoding='utf8')
        result = self.pinned_check('--format', 'summary')
        self.assertEqual(result.returncode, 1)  # Original report still claims five outcomes
        summary = json.loads(result.stdout)
        self.assertEqual(summary['rows']['input'], 0)
        self.assertIsNone(summary['facts']['rate'])
        self.source.write_bytes(b'')
        self.assertEqual(self.pinned_check('--format', 'status').returncode, 2)

    def test_pinned_inputs_and_legacy_command(self):
        digests = [hashlib.sha256(p.read_bytes()).hexdigest() for p in (self.source, self.rules)]
        self.assertEqual(self.pinned_check('--format', 'summary').returncode, 0)
        baseline = self.source.read_bytes()
        for i, path in enumerate((self.source, self.rules)):
            before = path.read_bytes()
            path.write_bytes(before + (b'6,X,P,z\n' if i == 0 else b' '))
            result = self.check('--preview-sha256', *digests, '--format', 'status')
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout), dict(scope='table', status='invalid_input',
                                                            complete=False, exit_code=2))
            self.assertEqual(result.stderr, '')
            path.write_bytes(before)
        self.assertEqual(self.check('--format', 'status').returncode, 0)
        self.assertEqual(self.source.read_bytes(), baseline)

    def test_grouped_counts_in_bilingual_reports(self):
        del self.mapping["regions"]["Y"]
        self.save()
        rows = "id,group,status\n" + "".join(f"{i},X,{'F' if i % 2 else 'P'}\n" for i in range(2000))
        self.source.write_text(rows + "0,X,P\n", encoding="utf8")  # Repeated ID counts once.
        for lang, phrase in (
            ("en", "1,000 of 2,000 valid inspections (50%) failed. X had the highest observed rate (50%)."),
            ("ko", "전체 부적합률은 유효 판정 2,000건 중 1,000건(50%)이다. 관측 부적합률이 가장 높은 지역은 X(50%)이다."),
        ):
            for text, expected in ((phrase, 0), (phrase.replace("1,000", "1,001"), 1),
                                   (phrase.replace("2,000", "20,00"), 2)):
                with self.subTest(lang=lang, expected=expected):
                    self.report.write_text(text, encoding="utf8")
                    result = self.pinned_check("--lang", lang, "--format", "summary")
                    self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                    summary = json.loads(result.stdout)
                    self.assertEqual(summary["facts"]["valid"], 2000)
                    self.assertEqual(summary["facts"]["failed"], 1000)
                    self.assertEqual(summary["rows"]["selected"], 2001)

    def test_public_examples_two_batches(self):
        for lang, example, group_column, statuses, scope, groups, wrong, right in (
            ('en', 'researcher', 'site', ('accepted','rejected','pending'), ('cohort','holdout'),
             ('Cedar','Maple','Pine','Birch'), '3 of 12 valid inspections (25.00%)', '3 of 10 valid inspections (30.00%)'),
            ('ko', 'admin', '업무관', ('적합','부적합','심사대기'), ('사업구분','본사업'),
             ('동관','서관','남관','대기관'), '16건 중 4건(25.00%)', '14건 중 4건(28.57%)'),
        ):
            with self.subTest(lang=lang):
                base = LIB / 'examples/csv-reuse' / example
                self.mapping = {
                    'columns': dict(id='specimen_key' if lang == 'en' else '접수키',
                                    region=group_column, status='qc_outcome' if lang == 'en' else '심사상태'),
                    'regions': {g: dict(ko=g, en=g) for g in groups},
                    'statuses': dict(zip(statuses, ('pass','fail',''))), 'where': {scope[0]: [scope[1]]}}
                self.save()
                for batch in (1, 2):
                    self.source.write_bytes((base / f'source-{batch}.csv').read_bytes())
                    original = (base / f'report-{batch}.md').read_bytes()
                    self.report.write_bytes(original)
                    result = self.pinned_check('--lang', lang, '--format', 'summary')
                    if batch == 1:
                        self.assertEqual(result.returncode, 1)
                        issue, = json.loads(result.stdout)['aggregate_clauses']
                        self.assertEqual(issue['clause'], 1)
                        self.assertIn(wrong, issue['text'])
                        self.assertEqual((issue['failed'], issue['valid']), (3, 10) if lang == 'en' else (4, 14))
                        self.report.write_bytes(original.replace(wrong.encode(), right.encode(), 1))
                    self.assertEqual(self.pinned_check('--lang', lang, '--format', 'summary').returncode, 0)
                    if batch == 2:
                        self.assertEqual(self.report.read_bytes(), original)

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
