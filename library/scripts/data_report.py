"""Build and verify the bilingual tabular-report example with Python alone."""

import argparse
import csv
import io
import json
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from xml.sax.saxutils import quoteattr

from data_report_claims import normalize, report_errors


EXAMPLE = Path(__file__).resolve().parents[1] / "examples/data-report"
LANGUAGES = ("ko", "en")
SUMMARY_HEADER = ("region_code", "region", "inspections", "valid", "failed", "failure_pct")
FILES = ("summary.csv", "figure.svg", "report.md")
SVG = "http://www.w3.org/2000/svg"
ORIGIN, SPAN = 240, 450


@dataclass
class Counts:
    inspections: int = 0
    valid: int = 0
    failed: int = 0

    @property
    def rate(self):
        return Fraction(self.failed, self.valid) if self.valid else None


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.reader(stream, strict=True))


def unique_rows(path, header):
    rows = read_csv(path)
    if not rows or tuple(rows[0]) != header:
        raise ValueError(f"{path.name}: expected header {', '.join(header)}")
    by_key = {}
    for line, row in enumerate(rows[1:], 2):
        if len(row) != len(header) or not row[0].strip():
            raise ValueError(f"{path.name}: invalid row {line}")
        if header[-1] == "status" and row[-1] not in ("", "pass", "fail"):
            raise ValueError(f"{path.name}: invalid status at row {line}")
        key, *fields = row
        if by_key.setdefault(key, fields) != fields:
            raise ValueError(f"{path.name}: conflicting key at row {line}")
    return by_key


def aggregate(data, lang):
    regions = unique_rows(data / "regions.csv", ("region_code", "name_ko", "name_en"))
    records = unique_rows(data / "inspections.csv", ("inspection_id", "region_code", "status"))
    return aggregate_rows(regions, records.values(), lang)


def aggregate_rows(regions, records, lang):
    if not regions or any(not all(name.strip() for name in names) for names in regions.values()):
        raise ValueError("regions.csv: at least one region and both names are required")
    index = LANGUAGES.index(lang)
    if len({normalize(names[index]).casefold() for names in regions.values()}) != len(regions):
        raise ValueError(f"regions.csv: use distinct {lang} group names after Unicode, case and whitespace normalization")
    counts = {code: (names[index], Counts()) for code, names in regions.items()}
    total = Counts()
    for code, status in records:
        if code in counts:
            for entry in (counts[code][1], total):
                entry.inspections += 1
                entry.valid += bool(status)
                entry.failed += status == "fail"
    return counts, total


def percent(rate):
    if rate is None:
        return ""
    points = round(rate * 10_000)
    if rate > 0 and points == 0:
        return "<0.01"
    return f"{points // 100}.{points % 100:02d}"


def summary_csv(counts, total, lang):
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(SUMMARY_HEADER)
    groups = [*counts.items(), ("", ("전체" if lang == "ko" else "Overall", total))]
    for code, (name, count) in groups:
        writer.writerow((code, name, count.inspections, count.valid, count.failed, percent(count.rate)))
    return output.getvalue()


def join_names(names, lang):
    if lang == "ko":
        return "·".join(names)
    return " and ".join(filter(None, (", ".join(names[:-1]), names[-1]))) if names else ""


def report_sentences(counts, total, lang):
    ko = lang == "ko"
    if total.rate is None:
        lead = ("기준표에 속한 전체 지역에서 유효 판정이 없어 부적합률을 계산할 수 없다." if ko else
                "Across the listed regions, the overall failure rate is unavailable because no inspections had a valid result.")
    elif ko:
        lead = f"기준표에 속한 전체 지역의 부적합률은 유효 판정 {total.valid}건 중 {total.failed}건({percent(total.rate)}%)이다."
    else:
        lead = f"Across the listed regions, {total.failed} of {total.valid} valid inspections ({percent(total.rate)}%) failed."
    measured = [(name, c.rate) for name, c in counts.values() if c.rate is not None]
    highest = max((rate for _, rate in measured), default=None)
    leaders = join_names([name for name, rate in measured if rate == highest], lang)
    zeros = join_names([name for name, rate in measured if rate == 0], lang)
    missing = join_names([name for name, c in counts.values() if c.rate is None], lang)
    sentences = {"aggregate": lead}
    if leaders:
        sentences["highest"] = (f"관측 부적합률이 가장 높은 지역은 {leaders}({percent(highest)}%)이다." if ko else
                                f"{leaders} had the highest observed rate ({percent(highest)}%).")
    if zeros:
        sentences["zero"] = f"{zeros}의 부적합률은 0.00%이다." if ko else f"{zeros} recorded 0.00%."
    if missing:
        sentences["missing"] = (f"{missing}에서는 유효 판정이 없어 부적합률을 계산할 수 없다." if ko else
                                f"{missing} had no valid inspections, so their rates are unavailable.")
    return sentences


def report_paragraph(counts, total, lang):
    return " ".join(report_sentences(counts, total, lang).values()) + "\n"


def svg_element(parent, tag, label=None, **attrs):
    node = ET.SubElement(parent, tag, {key: str(value) for key, value in attrs.items()})
    node.text = label
    return node


def chart_svg(counts, lang):
    height = 84 + len(counts) * 42
    heading = "지역별 부적합률 (%)" if lang == "ko" else "Failure rate by region (%)"
    root = ET.Element("svg", {"xmlns": SVG, "viewBox": f"0 0 920 {height}", "role": "img",
                              "aria-label": heading, "font-family": "Malgun Gothic, Noto Sans CJK KR, sans-serif",
                              "fill": "#17283d"})
    svg_element(root, "rect", width=920, height=height, fill="#ffffff")
    svg_element(root, "text", heading, x=20, y=28, **{"font-size": 21})
    for tick in (0, 25, 50, 75, 100):
        x = ORIGIN + SPAN * tick / 100
        svg_element(root, "line", x1=x, x2=x, y1=60, y2=height - 12, stroke="#cbd5e1")
        svg_element(root, "text", str(tick), x=x, y=53, **{"text-anchor": "middle"})
    for i, (code, (name, count)) in enumerate(counts.items()):
        y = 82 + i * 42
        group = svg_element(root, "g", **{"data-code": code})
        svg_element(group, "text", name, x=20, y=y + 5)
        rate = count.rate
        if rate is None:
            label = "산출 불가" if lang == "ko" else "Unavailable"
        else:
            label = f"{percent(rate)}%"
            if rate:
                width = f"{float(rate * SPAN):.3f}"
                svg_element(group, "rect", x=ORIGIN, y=y - 9, width=width,
                            height=18, fill="#21698c")
            else:
                svg_element(group, "circle", cx=ORIGIN, cy=y, r=5, fill="#21698c")
        svg_element(group, "text", label, x=716, y=y + 5)
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="unicode") + "\n"


def artifacts(counts, total, lang):
    return dict(zip(FILES, (summary_csv(counts, total, lang), chart_svg(counts, lang),
                            report_paragraph(counts, total, lang))))


def signature(node):
    return node.tag, node.attrib, (node.text or "").strip(), tuple(map(signature, node))


def chart_errors(expected, observed, mark_details=None):
    if re.search(r"<!\s*(DOCTYPE|ENTITY)", observed, re.I):
        return ["chart.format"]
    try:
        want, got = ET.fromstring(expected), ET.fromstring(observed)
    except ET.ParseError:
        return ["chart.format"]
    group_tag = f"{{{SVG}}}g"
    want_groups, got_groups = want.findall(group_tag), got.findall(group_tag)
    if [g.get("data-code") for g in want_groups] != [g.get("data-code") for g in got_groups]:
        return ["chart.regions"]
    for parent in (want, got):
        parent[:] = [ET.Element(group_tag) if node.tag == group_tag else node for node in parent]
    errors = ["chart.axes"] if signature(want) != signature(got) else []
    text_tag = f"{{{SVG}}}text"
    for target, actual in zip(want_groups, got_groups):
        code = target.get("data-code")
        if tuple(map(signature, target.findall(text_tag))) != tuple(map(signature, actual.findall(text_tag))):
            errors.append(f"chart.labels.{code}")
        for group in (target, actual):
            group[:] = [node for node in group if node.tag != text_tag]
        if signature(target) != signature(actual):
            errors.append(f"chart.geometry.{code}")
            if mark_details is not None:
                mark_details[code] = {
                    label: [{**node.attrib, "shape": node.tag.rsplit("}", 1)[-1]} for node in group]
                    for label, group in (("reported", actual), ("expected", target))}
    return errors


def validate_assets(expected, observed, mark_details=None):
    errors = []
    if list(csv.reader(io.StringIO(expected["summary.csv"]), strict=True)) != list(
            csv.reader(io.StringIO(observed["summary.csv"]), strict=True)):
        errors.append("summary")
    errors.extend(chart_errors(expected["figure.svg"], observed["figure.svg"], mark_details))
    return errors


def validate(expected, observed, counts, total, lang, mark_details=None, conclusion_issues=None):
    errors = validate_assets(expected, observed, mark_details)
    # Keep generated reports valid even when a region name looks like a list.
    if normalize(observed["report.md"]) != normalize(expected["report.md"]):
        errors.extend(report_errors(observed["report.md"], counts, total, lang, percent, conclusion_issues))
    return errors


def summary_cell_differences(expected_text, observed_text):
    """Locate value changes only when both tables identify the same rows and columns."""
    expected, observed = (list(csv.reader(io.StringIO(text), strict=True))
                          for text in (expected_text, observed_text))
    if not observed or observed[0] != expected[0] or len(expected) != len(observed):
        return []
    if any(len(row) != len(SUMMARY_HEADER) or row[0] != ref[0]
           for ref, row in zip(expected[1:], observed[1:])):
        return []
    return [{"row": number, "region": ref[1], "column": field, "reported": value, "expected": want}
            for number, (ref, row) in enumerate(zip(expected[1:], observed[1:]), 2)
            for field, want, value in zip(SUMMARY_HEADER, ref, row) if want != value]


def explain_errors(errors, counts, lang, expected=None, observed=None, mark_details=None):
    """Turn stable machine codes into next steps in the report language."""
    messages = {
        "summary": ("summary.csv", "집계표의 열 제목, 지역 코드와 행 순서를 기준표와 대조한 뒤 지역별 건수를 확인하세요.",
                    "Check column headers, region codes and row order against the source, then recount each group."),
        "report.aggregate": ("report.md", "부적합 건수의 합을 유효 판정 건수의 합으로 나누어 본문의 분모와 비율을 확인하세요.",
                             "Divide total failures by total valid results. Check the denominator and rate in the paragraph."),
        "report.conclusion": ("report.md", "지역별 비율을 대조해 공동 최고 지역을 모두 확인하고, 0%와 미산출을 구분하세요.",
                              "Compare group rates, include every joint leader, and distinguish zero from unavailable."),
        "chart.geometry": ("figure.svg", "{group} 행의 막대 길이와 점을 확인하세요. 실제 0은 점, 유효 판정이 없는 행은 빈칸입니다.",
                           "Check the bar or point for {group}. Use a point for zero and leave the mark empty when there are no valid results."),
        "chart.labels": ("figure.svg", "{group} 행의 이름과 비율을 집계표와 대조하세요.",
                         "Compare the name and rate for {group} with the summary table."),
        "chart.axes": ("figure.svg", "차트의 눈금·축·배치를 기본 그림과 대조하세요.", "Compare the scale, axes and layout with the original chart."),
        "chart.regions": ("figure.svg", "지역 코드와 행 순서를 기준표와 대조하세요.", "Check the group codes and row order against the source table."),
        "chart.format": ("figure.svg", "기본 SVG 파일에서 시작해 그림을 다시 저장하세요.", "Start from the generated SVG and save the chart again."),
    }
    issues = []
    for code in errors:
        kind = code
        group = ""
        for key in ("chart.geometry", "chart.labels"):
            if code.startswith(key + "."):
                kind = key
                group = counts[code[len(key) + 1:]][0]
                break
        filename, ko, en = messages[kind]
        issues.append({"code": code, "file": filename, "message": (ko if lang == "ko" else en).format(group=group)})
        if code == "summary" and expected is not None and observed is not None:
            cells = summary_cell_differences(expected["summary.csv"], observed["summary.csv"])
            if cells:
                issues[-1]["cells"] = cells
                issues[-1]["message"] = ("각 셀의 보고값(reported)과 원자료 기대값(expected)을 대조하세요."
                                         if lang == "ko" else "Compare the reported and expected values for each cell.")
        if kind == "chart.geometry" and mark_details is not None:
            issues[-1]["marks"] = mark_details[code.removeprefix("chart.geometry.")]
        if kind in ("report.aggregate", "report.conclusion") and expected is not None:
            issues[-1]["source_paragraph"] = expected["report.md"].strip()
    return issues


def load_bundle(path):
    return {name: (path / name).read_text(encoding="utf-8") for name in FILES}


def print_brief(issues, lang=None, sentences=None, conclusion_issues=None):
    ko = lang == "ko"
    if not issues:
        print("[]")
    for issue in issues:
        if "cells" in issue:
            for cell in issue["cells"]:
                print("{file} [{row}] {region} / {column}: {reported} -> {expected}".format(file=issue["file"], **cell))
            continue
        print(f"{issue['file']} [{issue['code']}] {issue['message']}")
        if lang is None:
            if "marks" in issue:
                print("  " + " -> ".join(json.dumps(issue["marks"][key], ensure_ascii=False)
                                        for key in ("reported", "expected")))
            if "source_paragraph" in issue:
                print("  " + issue["source_paragraph"])
            continue
        if "marks" in issue:
            code = issue["code"].removeprefix("chart.geometry.")
            group = f"<g data-code={quoteattr(code)}>"
            marks = issue["marks"]["expected"]
            if marks:
                print(f"  {group} 안의 데이터 도형을 아래 요소로 맞추세요. 글자 요소는 유지하세요." if ko else
                      f"  In {group}, set the data mark to the element below. Keep the text labels.")
                for mark in marks:
                    attrs = {key: value for key, value in mark.items() if key != "shape"}
                    node = ET.Element(mark["shape"], {**attrs, "xmlns": SVG})
                    print("  " + ET.tostring(node, encoding="unicode"))
            else:
                print(f"  {group} 안의 데이터 도형을 삭제하고 글자 요소는 유지하세요." if ko else
                      f"  Remove the data marks inside {group} and keep the text labels.")
        if issue["code"] == "report.aggregate" and sentences:
            print("  " + sentences["aggregate"])
        if issue["code"] == "report.conclusion" and conclusion_issues:
            for kind, label in (("highest", "최고 부적합률" if ko else "highest-rate"),
                                ("zero", "0%" if ko else "zero-rate"),
                                ("missing", "미산출" if ko else "unavailable-rate")):
                if kind in conclusion_issues:
                    if kind in sentences:
                        print("  " + sentences[kind])
                    else:
                        print(f"  원자료에 해당 지역이 없으므로 {label} 문장을 삭제하세요." if ko else
                              f"  Remove the {label} claim. No source region fits it.")
            for name, value in conclusion_issues.get("group_rates", {}).items():
                rate = value + "%" if value else ("미산출" if ko else "unavailable")
                print(f"  {name} 원자료 비율 {rate} · 집단명과 중복 표기를 확인하세요." if ko else
                      f"  {name} source rate {rate}. Check the label and repeated names.")
            for clause in conclusion_issues.get("unrecognized", []):
                print(f"  인식할 수 없는 구절을 확인하세요: {clause}" if ko else
                      f"  Review the unrecognized clause: {clause}")


def write_bundle(path, contents):
    path.mkdir(parents=True, exist_ok=False)
    for name, contents_text in contents.items():
        (path / name).write_bytes(contents_text.encode("utf-8"))


def replay(output):
    matrix = {}
    cases = json.loads((EXAMPLE / "failures.json").read_text(encoding="utf-8"))
    passed = True
    for lang in LANGUAGES:
        counts, total = aggregate(EXAMPLE, lang)
        expected = artifacts(counts, total, lang)
        reference = load_bundle(EXAMPLE / lang)
        matrix[lang] = {"reference": validate(expected, reference, counts, total, lang)}
        passed &= not matrix[lang]["reference"]
        for alternate_name in ("paraphrase", "number-words", "fraction-words"):
            report = (EXAMPLE / lang / f"{alternate_name}.md").read_text(encoding="utf-8")
            alternate = {**reference, "report.md": report}
            matrix[lang][alternate_name] = validate(expected, alternate, counts, total, lang)
            passed &= not matrix[lang][alternate_name]
        for name, case in cases.items():
            changed = reference.copy()
            for filename, before, after in case[lang]:
                if changed[filename].count(before) != 1:
                    raise ValueError(f"{lang}/{name}: expected one match in {filename}")
                changed[filename] = changed[filename].replace(before, after, 1)
            actual = validate(expected, changed, counts, total, lang)
            matrix[lang][name] = actual
            passed &= actual == case["errors"]
            if output:
                write_bundle(output / lang / name, changed)
    print(json.dumps(matrix, ensure_ascii=False, indent=2))
    return 0 if passed else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    demo = commands.add_parser("demo", help="replay the checked-in examples and failures")
    demo.add_argument("--output", type=Path, help="new directory for materialized failures")
    for name in ("build", "check"):
        command = commands.add_parser(name)
        command.add_argument("data", type=Path)
        command.add_argument("output", type=Path)
        command.add_argument("--lang", choices=LANGUAGES, required=True)
        if name == "check":
            command.add_argument("--explain", action="store_true", help="include the file and a localized correction prompt for each issue")
            command.add_argument("--format", choices=("json", "brief"), default="json")
    args = parser.parse_args(argv)
    try:
        if args.command == "demo":
            if args.output:
                args.output.mkdir(parents=True, exist_ok=False)
            return replay(args.output)
        counts, total = aggregate(args.data, args.lang)
        expected = artifacts(counts, total, args.lang)
        if args.command == "build":
            write_bundle(args.output, expected)
            return 0
        observed = load_bundle(args.output)
        explain = args.explain or args.format == "brief"
        marks = {} if explain else None
        conclusion_issues = {} if args.format == "brief" else None
        errors = validate(expected, observed, counts, total, args.lang, marks, conclusion_issues)
        result = (explain_errors(errors, counts, args.lang, expected, observed, marks)
                  if explain else errors)
        if args.format == "brief":
            sentences = report_sentences(counts, total, args.lang) if any(
                code in ("report.aggregate", "report.conclusion") for code in errors) else {}
            print_brief(result, args.lang, sentences, conclusion_issues)
        else:
            print(json.dumps(result, ensure_ascii=False, indent=2 if explain else None))
        return 1 if errors else 0
    except (OSError, ValueError, csv.Error) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
