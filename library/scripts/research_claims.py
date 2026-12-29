"""Check Korean and English report sentences against a native research JSON file."""

import argparse
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

from data_report_numbers import COUNT, EN_WORD, integer
from research_sources import COHORTS, audio_facts, ledger_facts, normalize, print_status, read_source
from research_tables import AudioTables, STANDARD_COHORTS, TRANSITIONS, title_key


# Match whole claims. An unparsed qualifier can change the meaning of a number.
SAMPLE = (r"(?:검수\s*표본의?\s*|표본(?:의|에서의)?\s*)?(?:유지\s*[·/+및]\s*수정(?:\s*문서)?\s*(?:비율|률)|유지하거나 수정한 (?:문서의 )?비율)"
          r"|표본 검수율|(?:the )?(?:reviewed )?sample (?:retention(?: and revision)?|retention/revision|keep-or-revise) rate")
PROGRESS = (r"(?:전체|전역)(?:\s*(?:코퍼스|프로젝트|훈련|학습|데이터)){0,2}\s*(?:진척률|진행률|편입률|승인률)"
            r"|(?:the )?(?:overall|global)(?: (?:training|corpus|project)){0,2} (?:progress(?: rate)?|admission rate)")
RECOVERY = (r"(?:(?:기존|초기) )?(?:오답(?:[·/]| 및 | 또는 )유보(?:의)? )?(?:정답 )?복구(?:율|률)"
            r"|(?:the )?recovery rate")
ACCURACY = r"(?:수정 후 |전체 |최종 )*(?:정답률|정확도)|(?:the )?(?:overall |final |post-change )?(?:accuracy(?: rate)?|correctness rate)"
DAMAGE = r"(?:(?:기존|초기) )?(?:정답 )?손상(?:율|률)|(?:the )?(?:damage|regression) rate"
METRICS = {"sample": SAMPLE, "progress": PROGRESS, "recovery": RECOVERY, "accuracy": ACCURACY, "damage": DAMAGE}
UNAVAILABLE = (r"(?:(?:이 )?원장(?:만)?으로(?:는)? )?(?:아직 )?(?:산출|계산|확인|판단|확정)할 수 없(?:다|습니다)"
               r"|(?:계산|산출) 불가(?:이다|다)?|미확정(?:이다|입니다)?|알 수 없(?:다|습니다)"
               r"|(?:is |was )?(?:unavailable|unknown|undefined|not available|not calculable)"
               r"|cannot be (?:calculated|determined|established|inferred|computed)(?: from (?:this|the) ledger)?")
CONNECTOR = r"\s*(?:(?:은|는|이|가|도|을|를)|(?:is|was|equals)\b|[:=])?\s*"
INTEGER = r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)"
PCT = rf"(?P<pct>{INTEGER}(?:\.[0-9]+)?)\s*(?:%|percent|퍼센트)"
RATIO = rf"(?P<num>{INTEGER})\s*(?:/| out of | of )\s*(?P<den>{INTEGER})"
KO_COUNTS = rf"(?P<den>{INTEGER})\s*(?:건|개|편|문서)?\s*(?:중|가운데)\s*(?P<num>{INTEGER})\s*(?:건|개|편|문서)"
EN_COUNT = rf"(?:{INTEGER}|{EN_WORD})"
EN_COUNTS = rf"(?P<num>{EN_COUNT}) (?:out of|of) (?:the )?(?P<den>{EN_COUNT})"


def parse_amount(text):
    text = re.sub(r"(?:이었다|였습니다|입니다|이다|였다|다)$", "", text.strip()).strip()
    exact = bool(re.match(r"(?:exactly |정확히\s*)", text))
    text = re.sub(r"^(?:exactly |approximately |about |정확히\s*|약\s*)", "", text)
    for counts in (RATIO, KO_COUNTS):
        for pattern in (rf"{counts}\s*\(\s*{PCT}\s*\)", rf"{PCT}\s*\(\s*{counts}\s*\)",
                        rf"{counts}\s*(?:=|,|즉)\s*{PCT}", counts):
            if match := re.fullmatch(pattern, text):
                values = match.groupdict()
                return (int(values["num"].replace(",", "")), int(values["den"].replace(",", "")),
                        (values.get("pct") or "").replace(",", "") or None, exact)
    match = re.fullmatch(PCT, text)
    if match:
        return None, None, match["pct"].replace(",", ""), exact
    return None


def check_amount(metric, value, facts):
    fact = facts[metric]
    n, d = fact["numerator"], fact["denominator"]
    detail = {"metric": metric, **fact}
    if re.fullmatch(UNAVAILABLE, value):
        if d == 0 or fact.get("known_unavailable"):
            return {**detail, "status": "supported", "reason": "no_denominator"}
        if d is None:
            return {**detail, "status": "unverified", "reason": "no_population_measure"}
        return {**detail, "status": "contradicted", "reason": "denominator_available"}
    parsed = parse_amount(value)
    if parsed is None:
        return {**detail, "status": "unverified", "reason": "unparsed_claim"}
    num, den, pct, exact = parsed
    if d is None:
        return {**detail, "status": "unverified", "reason": "no_population_measure"}
    if d == 0:
        return {**detail, "status": "contradicted", "reason": "zero_denominator"}
    if num is not None and (num, den) != (n, d):
        return {**detail, "status": "contradicted", "reason": "count_mismatch"}
    if pct is not None:
        actual, asserted = Fraction(100 * n, d), Fraction(pct)
        digits = pct.partition(".")[2]
        # Additional zeros may pad the report's standard two-decimal display.
        places = 2 if len(digits) > 2 and not digits[2:].strip("0") else len(digits)
        rounded = Fraction(round(actual * 10**places), 10**places)
        if (actual if exact else rounded) != asserted or (asserted in (0, 100) and asserted != actual):
            return {**detail, "status": "contradicted", "reason": "percent_mismatch"}
    return {**detail, "status": "supported", "reason": "matches_source"}


def narrative(text, facts):
    """Read count-first sentences only when the action names the metric."""
    patterns = {
        "sample": (
            rf"(?:검수(?:한)? 표본|표본 문서|검수(?:한)? 문서|검수한|표본)\s*{KO_COUNTS}(?:을|를|이|가)?\s*(?:유지하거나 수정|유지[·/]수정)(?:했다|했습니다|됐다|되었다)",
            rf"of (?:the )?(?P<den>{EN_COUNT}) (?:reviewed (?:documents|items)|(?:documents|items) reviewed),? (?P<num>{EN_COUNT}) were (?:retained|kept) or (?:revised|repaired)",
            rf"{RATIO} (?:reviewed|sampled) (?:documents|items) were (?:retained|kept) or (?:revised|repaired)",
        ),
        "recovery": (
            rf"(?:기존|초기) (?:오답[·/]유보|오답 또는 유보|오답 및 유보)\s*{KO_COUNTS}(?:을|를|이|가)?\s*복구(?:했다|했습니다|됐다|되었다)",
            rf"{RATIO} (?:initially|previously) (?:wrong or held|incorrect or deferred|incorrect or held) (?:cases|answers) were recovered",
            rf"{EN_COUNTS} (?:initially|previously) (?:wrong or held|incorrect or deferred|incorrect or held) (?:cases|answers) were recovered",
        ),
    }
    for metric, options in patterns.items():
        if metric not in facts:
            continue
        for option in options:
            match = re.fullmatch(rf"(?:{option})(?:\s*\(\s*{PCT}\s*\))?", text)
            if match:
                values = match.groupdict()
                n, d = (integer(values[key].replace(",", "")) for key in ("num", "den"))
                amount = f"{n}/{d}"
                if values.get("pct"):
                    amount += f" ({values['pct']}%)"
                return check_amount(metric, amount, facts)
    return None


def read_claim(text, facts):
    if "sample" in facts:
        # Rendered Markdown emphasis does not change the three disposition counts.
        disposition = rf"(?P<unchanged>{INTEGER})건 유지\s*[·,]\s*(?P<repaired>{INTEGER})건 수정\s*[·,]\s*(?P<held>{INTEGER})건 보류"
        panel = re.fullmatch(rf"(?:학습 준비용 |검수 대상 )?(?:본문|문서|표본) (?P<d>{INTEGER})건을 "
                             rf"(?:끝까지 읽어|검수해|검토해) (?P<bold>\*\*)?{disposition}(?(bold)\*\*)"
                             rf"(?:했다|했습니다)", text)
        if panel:
            fact = facts["sample"]
            correct = int(panel["d"].replace(",", "")) == fact["denominator"] and all(
                int(panel[key].replace(",", "")) == expected for key, expected in fact["components"].items())
            return {"metric": "sample", **fact, "status": "supported" if correct else "contradicted",
                    "reason": "matches_source" if correct else "count_mismatch"}
        sample = re.fullmatch(rf"검수 표본의 {PCT}(?:를|을) 유지하거나 수정했다", text)
        if sample:
            return check_amount("sample", sample["pct"] + "%", facts)
        # The inability to infer population progress from this sample is itself checkable.
        unavailable = re.fullmatch(rf"(?:(?:이 )?(?:원장(?:만)?으로(?:는)?|표본에서(?:는)?) )"
                                   rf"(?:{PROGRESS})(?:을|를|은|는) (?P<v>{UNAVAILABLE})", text)
        if unavailable:
            return check_amount("progress", unavailable["v"], facts)
        if text.startswith("from the ledger, "):
            text = text.removeprefix("from the ledger, ")
    if "recovery" in facts:
        breakdown = re.fullmatch(rf"복구 (?P<total>{COUNT})개 중 (?P<other>{COUNT})개는 (?:비서의 )?"
                                 rf"오답을 정답으로 바꿨고, (?P<hold>{COUNT})(?:개)?는 유보를 정답으로 바꿨다", text)
        if not breakdown:
            breakdown = re.fullmatch(rf"of (?P<total>{EN_COUNT}) recoveries, (?P<other>{EN_COUNT}) (?:was|were) "
                                     rf"previously wrong and (?P<hold>{EN_COUNT}) (?:(?:was|were) )?previously held", text)
        if breakdown:
            fact = facts["recovery"]
            counts = tuple(integer(breakdown[k].replace(",", "")) for k in ("total", "other", "hold"))
            correct = counts == (fact["numerator"], fact["components"]["from_other"], fact["components"]["from_hold"])
            return {"metric": "recovery", **fact, "status": "supported" if correct else "contradicted",
                    "reason": "matches_source" if correct else "count_mismatch"}
    for metric, names in METRICS.items():
        if metric in facts:
            match = re.fullmatch(rf"(?:{names}){CONNECTOR}(?P<value>.+)", text)
            if match:
                return check_amount(metric, match["value"], facts)
    return narrative(text, facts)


def assess(original, facts, before, after, cohort):
    if original.rstrip().endswith(("?", "？")):
        return {"status": "unverified", "reason": "unparsed_claim"}
    text = normalize(original).rstrip(".!?。").strip()
    if cohort:
        if "비서의 오답" in text and before != "context":
            return {"status": "unverified", "reason": "different_baseline"}
        for name, prefix in {
            "accepted": r"(?:적격(?: 사례| 집단)(?:만|에서|의|에서는)?|accepted(?:-only)? (?:cohort|cases)|in the accepted(?:-only)? cohort)",
            "with_uncertain": r"(?:불확실 사례(?:를)? 포함(?:한 집단에서)?|including uncertain cases|in the full cohort)",
        }.items():
            if m := re.match(prefix + r"(?:\s*[:,]\s*|\s+)", text):
                if name != cohort:
                    return {"status": "unverified", "reason": "different_cohort"}
                text = text[m.end():]
                break
        if after:
            arm = re.escape(normalize(after))
            text = re.sub(rf"^(?:{arm}(?:의\s*|['’]s\s+|\s+)|" +
                          (r"기존 조합의\s*" if after == "combined" else r"(?!)") + ")", "", text)
    result = read_claim(text, facts)
    if result and result["reason"] != "unparsed_claim":
        return result
    # Parse two separately named claims. Neither half may borrow the other's numbers.
    for join in re.finditer(r",\s*(?:while|but|and)\s+|;\s+|했지만\s+|였으며\s+", text):
        ending = {"했지만": "했다", "였으며": "였다"}.get(join[0].strip(), "")
        parts = [read_claim(text[:join.start()] + ending, facts), read_claim(text[join.end():], facts)]
        if all(part and part["reason"] != "unparsed_claim" for part in parts):
            statuses = {part["status"] for part in parts}
            verdict = next(s for s in ("contradicted", "unverified", "supported") if s in statuses)
            return {"status": verdict, "reason": "multiple_claims", "checks": parts}
    if "sample" in facts and re.search(PROGRESS, text) and re.search(SAMPLE, text):
        return {"status": "unverified", "reason": "check_sample_and_population_separately",
                "evidence": facts["sample"]["evidence"]}
    return result or {"status": "unverified", "reason": "unparsed_claim"}


def check_report(report, facts, before=None, after=None, cohort=None, tables=None):
    claims = []
    lines = tables.lines(report) if tables else ((i, s, None) for i, s in enumerate(report.splitlines(), 1))
    for number, line, verdict in lines:
        if verdict is not None:
            claims.append({"line": number, "text": line, **verdict})
            continue
        for piece in re.split(r"(?<=[.!?。])\s+", line):
            if piece.strip():
                claims.append({"line": number, "text": piece, **assess(piece, facts, before, after, cohort)})
    if not claims:
        raise ValueError("The report contains no sentences")
    return claims


LABELS_KO = {"supported": "일치", "contradicted": "수정 필요", "unverified": "확인 필요"}
LABELS_EN = {"supported": "Supported", "contradicted": "Needs correction", "unverified": "Needs review"}


def english_reason(part):
    """Explain canonical checks without changing their machine-readable results."""
    reason = part["reason"]
    if reason in ("count_mismatch", "percent_mismatch", "denominator_available", "table_ratio"):
        return f"Source numerator/denominator {part['numerator']}/{part['denominator']} · {part['evidence']}"
    if reason == "table_count":
        return f"Source count {part['expected']}"
    return {
        "zero_denominator": "The selected cohort has a zero denominator; the rate is not calculated.",
        "no_population_measure": "Sample counts do not establish overall progress; matched completed and eligible population counts are needed.",
        "check_sample_and_population_separately": "Check the reviewed sample and overall population separately.",
        "different_baseline": "The claim uses a different baseline from the selected study comparison.",
        "different_cohort": "The claim uses a different cohort from the selected study population.",
        "table_cohort": "Check the table population against the selected cohort and the study's --cohort-definitions.",
        "table_cohort_conflict": "The table cohort conflicts with its standard or study definition. Check the study plan, --table-context and --cohort-definitions.",
        "table_methods": "Check native method keys, duplicate columns and inclusion of the selected comparison method.",
        "table_width": "The number of cells differs from the table header.",
        "table_metric": "Check the row's metric name and baseline method.",
        "table_baseline": "The row's baseline differs from the selected study baseline.",
        "table_value": "Use an integer count, numerator/denominator or an unavailable-rate marker as required by this row.",
        "table_self_comparison": "Use a dash when comparing the baseline method with itself.",
        "table_empty": "Add result rows after the table header.",
    }.get(reason, f"Check the source population, comparison and claim wording ({reason}).")


def print_review(claims, lang="ko", tables=None):
    labels = LABELS_EN if lang == "en" else LABELS_KO
    previous_header = None
    for claim in claims:
        if "header" in claim and claim["header_line"] != previous_header:
            previous_header = claim["header_line"]
            title = "Table header" if lang == "en" else "표 제목"
            print(f"{previous_header}  [{title}] " + " | ".join(claim["header"]))
        print(f"{claim['line']}  [{labels[claim['status']]}] {claim['text']}")
        for part in claim.get("checks", [claim]):
            if part["status"] == "supported":
                continue
            if lang == "en":
                title = f"[{part['column']}] " if "column" in part else ""
                print(f"   {title}{english_reason(part)}")
                if tables and part["reason"] in ("table_cohort", "table_cohort_conflict"):
                    key = title_key(claim["header"][0])
                    scopes = {"selected": tables.cohort, "standard title": STANDARD_COHORTS.get(key),
                              "table context": tables.scopes.get(key), "study definition": tables.definitions.get(key)}
                    print("   Cohorts: " + ", ".join(f"{name}={value}" for name, value in scopes.items() if value is not None))
                continue
            if "message" in part:
                title = f"[{part['column']}] " if "column" in part else ""
                print(f"   {title}{part['message']}")
            elif part["reason"] == "zero_denominator":
                print("   선택한 집단에서 분모가 0이므로 비율은 미산출입니다.")
            elif part["reason"] in ("no_population_measure", "check_sample_and_population_separately"):
                print("   검수 표본의 유지·수정 건수를 확인할 수 있습니다. 전체 진척률에는 같은 단위의 완료량과 전체 대상량이 필요합니다.")
            elif part["reason"] in ("count_mismatch", "percent_mismatch", "denominator_available"):
                print(f"   원자료 분자/분모 {part['numerator']}/{part['denominator']} · {part['evidence']}")
                if part.get("components"):
                    print("   " + ", ".join(f"{key}={n}" for key, n in part["components"].items()))
            else:
                print("   원문에 적힌 집단·비교 방법·문장 구조를 확인하세요.")


def print_brief_audio(issues, tables, lang="ko"):
    labels = LABELS_EN if lang == "en" else LABELS_KO
    other = []
    for claim in issues:
        if claim["reason"] != "table_cells":
            other.append(claim)
            continue
        for cell in claim["checks"]:
            if cell["status"] == "supported":
                continue
            location = f"{claim['line']}  [{labels[cell['status']]}] {claim['row_label']} / {cell['column']}"
            if cell["reason"] == "table_ratio":
                expected = f"{cell['numerator']}/{cell['denominator']}" if cell["denominator"] else "—"
                if not cell["denominator"] and claim["metric"] in ("recovery", "damage"):
                    expected = "— (not calculated)" if lang == "en" else "— (미산출)"
            elif cell["reason"] == "table_count":
                expected = cell["expected"]
            elif cell["reason"] == "table_self_comparison":
                print(f"{location} · {cell['value']} → —")
                continue
            else:
                print(f"{location} · {english_reason(cell) if lang == 'en' else cell['message']}")
                continue
            print(f"{location} · {cell['value']} → {expected}")
            for evidence in tables.case_evidence(claim["metric"], cell, lang):
                print(f"   {evidence}")
    print_review(other, lang, tables)


def english_evidence_error(message):
    if message.startswith("원자료 판정 "):
        return message.replace("원자료 판정 ", "Source labels: ", 1)
    if " 분모 밖의 기준 판정 " in message:
        return message.replace(" 분모 밖의 기준 판정 ", " baseline label outside the denominator: ", 1)
    return {"원자료에 없는 ID": "ID absent from source",
            "승인된 적격 집단 밖의 사례": "Case outside the accepted cohort",
            "원자료 녹음 참조값과 불일치": "recording_ref differs from the source"}.get(
                message, "Check the case ID, selected cohort, labels and recording_ref against the source.")


PLAN_FIELDS = ("before", "after", "cohort")
REPORT_ID = r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}"
MARKER_TEMPLATE = "<!-- minstar-report-id: {} -->"
REPORT_MARKER = re.compile(MARKER_TEMPLATE.format(f"({REPORT_ID})"))
# Recognize a malformed directive as well, so explicit flags cannot bypass it.
MARKER_NAME = re.compile(r"(?:<![-\s]*|^[ \t]*)minstar[-_\s]*report[-_\s]*id\b",
                         re.IGNORECASE | re.ASCII | re.MULTILINE)


def validate_methods(before, after):
    if any(not isinstance(arm, str) or not arm or arm.strip() != arm or not arm.isprintable()
           for arm in (before, after)) or normalize(before) == normalize(after):
        raise ValueError("Use distinct method names after Unicode, case and whitespace normalization.")


def plan_selection(plan):
    """Validate the issued plan shared by the study exporter and reviewer."""
    if not isinstance(plan, dict) or plan.keys() != {"report_id", *PLAN_FIELDS}:
        raise ValueError("review_plan must be an object with exactly report_id, before, after and cohort.")
    if not isinstance(plan["report_id"], str) or not re.fullmatch(REPORT_ID, plan["report_id"]):
        raise ValueError(f"review_plan.report_id must match {REPORT_ID}.")
    validate_methods(plan["before"], plan["after"])
    if plan["cohort"] not in COHORTS:
        raise ValueError("review_plan.cohort must be accepted or with_uncertain.")
    return {field: plan[field] for field in PLAN_FIELDS}


def audio_selection(payload, report, args):
    """Resolve the author's per-report plan before reading labels or computing any rates."""
    supplied = {field: getattr(args, field) for field in PLAN_FIELDS if getattr(args, field)}
    if any(len(values) != 1 for values in supplied.values()):
        raise ValueError("Specify each of --before, --after and --cohort only once.")
    explicit = {field: values[0] for field, values in supplied.items()}
    if "review_plan" not in payload:
        if MARKER_NAME.search(report):
            raise ValueError("Report ID present. Supply the matching results file with its study-issued review_plan.")
        if len(explicit) != len(PLAN_FIELDS):
            raise ValueError("Untagged report: supply --before, --after and --cohort from the study plan.")
        validate_methods(explicit["before"], explicit["after"])
        return explicit, report

    plan = payload["review_plan"]
    selected = plan_selection(plan)
    lines = report.splitlines()
    marker = REPORT_MARKER.fullmatch(lines[0]) if lines else None
    if not marker or MARKER_NAME.search("\n".join(lines[1:])):
        raise ValueError("Expected exactly one first-line marker: <!-- minstar-report-id: ID -->")
    if marker[1] != plan["report_id"]:
        raise ValueError(f"Report ID {marker[1]!r} differs from review_plan.report_id {plan['report_id']!r}. "
                         "Select the matching report and results files.")
    if supplied and explicit != selected:
        raise ValueError("Explicit --before, --after and --cohort must each occur once and match this review_plan.")
    lines[0] = ""  # The marker is metadata. Preserve all report line and table-header coordinates.
    return selected, "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="kind", required=True)
    for kind in ("ledger", "audio"):
        sub = commands.add_parser(kind)
        sub.add_argument("source", help="native JSON file, or - for standard input")
        sub.add_argument("report", type=Path, help="UTF-8 report text")
        sub.add_argument("--format", choices=("json", "text", "brief", "status"), default="json",
                         help="JSON, full text, rows needing attention, or status without report details")
        sub.add_argument("--lang", choices=("ko", "en"), default="ko", help="language for human-readable output")
        if kind == "audio":
            sub.add_argument("--evidence", type=Path, help="verify two chosen native rows from the issued report")
            sub.add_argument("--metric", choices=TRANSITIONS, help="transition row to verify with --evidence")
            sub.add_argument("--before", action="append", help="study baseline key in rows[].labels")
            sub.add_argument("--after", action="append", help="study comparison key in rows[].labels")
            sub.add_argument("--cohort", action="append", choices=COHORTS)
            sub.add_argument("--table-context", type=Path, help="JSON mapping report headers to source methods and cohorts")
            sub.add_argument("--cohort-definitions", type=Path,
                             help="study-defined JSON object mapping custom population titles to cohort keys")
    args = parser.parse_args(argv)
    try:
        payload = read_source(args.source)
        report = args.report.read_text(encoding="utf-8-sig")
        selection = {}
        tables = None
        if args.kind == "audio":
            selection, report = audio_selection(payload, report, args)
            facts = audio_facts(payload, **selection)
            bindings = read_source(args.table_context) if args.table_context else {}
            definitions = read_source(args.cohort_definitions) if args.cohort_definitions else None
            tables = AudioTables(payload, selection, bindings, facts, definitions)
        else:
            facts = ledger_facts(payload)
        claims = check_report(report, facts, tables=tables, **selection)
        evidence = None
        if tables and (args.evidence or args.metric):
            if not args.evidence or not args.metric:
                raise ValueError("Supply --evidence and --metric recovery or damage together." if args.lang == "en"
                                 else "--evidence와 --metric recovery 또는 damage를 함께 지정하세요.")
            evidence = tables.check_evidence(args.evidence, args.metric, claims, args.lang)
        code = int(any(item["status"] != "supported" for item in claims) or bool(evidence and not evidence["matched"]))
        if args.format == "status":
            complete = all(part["status"] != "unverified" for claim in claims
                           for part in claim.get("checks", [claim]))
            print_status("research" if tables else "ledger", "review_required" if code else "match", code, complete)
            return code
        if args.format == "brief":
            if tables:
                if args.lang == "en":
                    print(f"[Run conditions] baseline {selection['before']} → comparison {selection['after']} · "
                          f"cohort {selection['cohort']} · {facts['accuracy']['denominator']} cases")
                else:
                    print(f"[실행 조건] 기준 {selection['before']} → 비교 {selection['after']} · 집단 {selection['cohort']} "
                          f"· {facts['accuracy']['denominator']}건")
            issues = [claim for claim in claims if claim["status"] != "supported"]
            if issues:
                if tables:
                    print_brief_audio(issues, tables, args.lang)
                    if "review_plan" in payload and not evidence:
                        for metric in TRANSITIONS:
                            if any(c.get("metric") == metric and c.get("baseline") == tables.before for c in issues):
                                if args.lang == "en":
                                    print(f"[Evidence selection] You may choose other cases from the same cohort. "
                                          f"Check native rows, then use --evidence evidence.json --metric {metric}.")
                                else:
                                    print(f"[근거 선택] 같은 집단에서 다른 사례도 고를 수 있습니다. 원자료와 대조한 뒤 "
                                          f"--evidence evidence.json --metric {metric} 옵션으로 확인하세요.")
                else:
                    print_review(issues, args.lang)
            else:
                print(f"[Supported] {len(claims)} items" if args.lang == "en" else f"[일치] {len(claims)}개 항목")
        elif args.format == "text":
            print_review(claims, args.lang, tables)
        else:
            result = {"source_type": args.kind, **selection, "claims": claims}
            if evidence:
                result["evidence"] = evidence
            print(json.dumps(result, ensure_ascii=False, indent=2))
        if evidence and args.format != "json":
            for row in evidence["rows"]:
                position = f"rows[{row['position']}] · " if "position" in row else ""
                roles = ({"numerator": "numerator", "denominator_only": "denominator-only"} if args.lang == "en"
                         else {"numerator": "분자", "denominator_only": "분모에만 포함"})
                role = roles.get(row.get("role"))
                detail = role or (english_evidence_error(row["error"]) if args.lang == "en" else row["error"])
                title = "Evidence" if args.lang == "en" else "근거"
                print(f"[{title}] {position}ID {json.dumps(row['id'], ensure_ascii=False)} · {detail}")
            if evidence["matched"]:
                print(f"[Evidence matched] Verified one numerator case and one denominator-only case for {args.metric}."
                      if args.lang == "en" else f"[근거 일치] {args.metric}의 분자 1건과 분모에만 든 사례 1건을 대조했습니다.")
            else:
                print(f"[Evidence needs correction] Submit one distinct case from each evidence role for {args.metric}."
                      if args.lang == "en" else f"[근거 수정 필요] {args.metric}에 속하는 서로 다른 두 범주의 사례를 한 건씩 제출하세요.")
        return code
    except (OSError, ValueError) as exc:
        if args.format == "status":
            print_status("research" if args.kind == "audio" else "ledger", "invalid_input", 2, False)
        else:
            print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
