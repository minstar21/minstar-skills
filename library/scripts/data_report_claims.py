"""Extract supported Korean and English claims from one inspection report."""

import re
from collections import Counter
from decimal import Decimal
from unicodedata import normalize as unicode_normalize

from data_report_numbers import COUNT, PERCENT_VALUE, decimal, integer

FAILED = rf"(?P<failed>{COUNT})"
VALID = rf"(?P<valid>{COUNT})"
PERCENT_UNIT = r"(?:\s*(?:%|퍼센트)| percent|(?:(?<=th)|(?<=ths)) of a percent)"
REPORT_THRESHOLD_PCT = Decimal("0.01")


def rate_slot(name):
    return (rf"(?P<{name}_prefix><\s*|less than )?(?P<{name}>{PERCENT_VALUE})"
            rf"{PERCENT_UNIT}(?P<{name}_suffix>\s*미만)?")


RATE = rate_slot("rate")
AFTER_RATE = rate_slot("after")
# Counts and sentence structure identify an aggregate even when its rate is
# unreadable. Isolate that field so the diagnostic points to the right claim.
AGG_RATE = r"(?P<rate>[^()]+?)"
AGG_AFTER = r"(?P<after>[^()]+?)"
PARSE_RATE = re.compile(RATE, re.IGNORECASE)
NAMES = r"(?P<names>.+?)"
KO_BASIS = r"(?P<basis>유효 판정|전체 점검)"
EN_BASIS = r"(?P<basis>valid |all )?"
KO_PAIR = rf"{KO_BASIS}\s*{VALID}\s*건\s*(?:중|가운데)\s*(?:부적합(?:은|이)?\s*)?{FAILED}\s*건"
EN_INSPECTIONS = r"inspections?"
EN_PAIR = rf"{FAILED}\s+(?:of|out of)\s+(?:the )?{VALID}\s+{EN_BASIS}{EN_INSPECTIONS}"
KO_RATE = r"(?:관측\s*)?부적합률"
KO_COPULA = r"(?:이다|였다|이었다|입니다|이었습니다)"
EN_RATE = r"(?:observed (?:failure )?|failure )?rate"
KO_LACK = r"유효 판정(?:이 없(?:어서|어|으므로|었기 때문에)| 부족으로)"
KO_UNAVAILABLE = r"(?:부적합률(?:은|이|을) )?(?:산출 불가(?:다|였다|이다)|(?:계산|산출)(?:할 수 없(?:다|었다)|하지 못했다|되지 않았(?:다|습니다)))"
EN_LACK = r"(?:no valid (?:inspections|results) were available|there were no valid (?:inspections|results))"
EN_UNAVAILABLE = r"(?:could not be calculated|(?:were|are) unavailable)"

# Match whole clauses so unsupported modifiers and contradictory additions cannot
# be skipped while extracting the numbers.
PATTERNS = {
    "ko": {
        "aggregate": (
            rf"(?:(?:기준표|이번 보고 범위)에 속한 전체 지역의 |전체 |기준 지역의 )?부적합률은 {KO_PAIR}\s*\({AGG_RATE}\){KO_COPULA}",
            rf"{KO_PAIR}(?:으로|이고|이었다),?\s*(?:전체 )?부적합률은 {AGG_RATE}{KO_COPULA}",
            rf"(?:전체 )?부적합률은 {AGG_RATE}\s*\({KO_PAIR}\){KO_COPULA}",
            rf"{KO_PAIR}(?:이|은) 부적합(?:이었다|이다|입니다)\s*\({AGG_RATE}\)",
            rf"(?:전체 )?{KO_BASIS}(?:은|이) {VALID}\s*건(?:이고|이며),? 그중 {FAILED}\s*건(?:이|은) 부적합(?:해|이어서),? (?:전체 )?부적합률은 {AGG_RATE}{KO_COPULA}",
            rf"(?:전체 )?{KO_BASIS}(?:은|이) {VALID}\s*건(?:이고|이며),? 부적합 {FAILED}\s*건을 기록해 (?:전체 )?부적합률은 {AGG_RATE}{KO_COPULA}",
        ),
        "no-total": (
            r"기준표에 속한 전체 지역에서 유효 판정이 없어 부적합률을 계산할 수 없다",
            r"전체 유효 판정이 없(?:어|으므로) 부적합률은 (?:산출 불가다|산출할 수 없다)",
            rf"전체 {KO_LACK},? {KO_UNAVAILABLE}",
        ),
        "highest": (
            rf"{KO_RATE}이 가장 높은 (?:지역은|곳은) {NAMES}(?:였다|이다)?\s*\((?P<each>각 )?{RATE}\){KO_COPULA}?",
            rf"{KO_RATE}이 가장 높은 (?:지역은|곳은) {NAMES}(?:이며|이고),? (?P<pair>두 지역 모두) {RATE}{KO_COPULA}",
            rf"{NAMES}(?:이|가|은|는) (?:{KO_RATE}이 |(?:{KO_RATE} )?{RATE}(?:로|으로) )(?P<tie>공동으로 )?가장 높(?:다|았다)(?:\s*\({AFTER_RATE}\))?",
        ),
        "zero": (
            rf"{NAMES}의 부적합률은 {RATE}{KO_COPULA}",
            rf"{NAMES}(?:은|는) 부적합률이 {RATE}{KO_COPULA}",
        ),
        "missing": (
            rf"{NAMES}에서는 유효 판정이 없어 부적합률을 (?:계산|산출)할 수 없다",
            rf"{NAMES}(?:은|는) 유효 판정이 없(?:다|었다)",
            rf"{NAMES}(?:은|는) 유효 판정이 없어 부적합률(?:은|이) 산출 불가(?:다|였다|이다)",
            rf"{NAMES}의 부적합률은 유효 판정이 없어 산출되지 않았(?:다|습니다)",
            rf"유효 판정이 없어 부적합률을 (?:계산|산출)할 수 없는 지역은 {NAMES}(?:이다|였다|입니다)",
            rf"{NAMES}의 부적합률은 {KO_LACK} {KO_UNAVAILABLE}",
            rf"{KO_LACK},? {NAMES}(?:의 |에서는 |은 |는 ){KO_UNAVAILABLE}",
            rf"{NAMES}의 부적합률은 {KO_UNAVAILABLE}[, ]+유효 판정이 없었기 때문이다",
        ),
    },
    "en": {
        "aggregate": (
            rf"(?:Across (?:(?:the )?listed|the selected report) regions, )?{EN_PAIR}(?:\s*\({AGG_RATE}\) failed| failed\s*\({AGG_AFTER}\))",
            rf"(?:Of|Out of) (?:the )?{VALID} {EN_BASIS}{EN_INSPECTIONS}, {FAILED} failed\s*\({AGG_RATE}\)",
            rf"(?:The )?overall failure rate (?:is|was) {AGG_RATE}\s*\({EN_PAIR}(?: failed)?\)",
            rf"(?:The )?overall failure rate (?:is|was) {AGG_RATE}\s*\({FAILED} failures? (?:among|in) {VALID} {EN_BASIS}{EN_INSPECTIONS}\)",
            rf"{VALID} {EN_BASIS}{EN_INSPECTIONS} yielded {FAILED} failures?\s*\({AGG_RATE}\)",
            rf"There (?:were|was) {FAILED} failures? among {VALID} {EN_BASIS}{EN_INSPECTIONS}, (?:giving|for) (?:an? )?(?:overall )?failure rate of {AGG_RATE}",
            rf"{EN_PAIR} failed, (?:putting|bringing) the overall failure rate (?:at|to) {AGG_RATE}",
        ),
        "no-total": (
            r"Across the listed regions, the overall failure rate is unavailable because no inspections had a valid result",
            r"No inspections had valid results across the listed regions(?:, so the overall failure rate (?:is|was) unavailable)?",
            rf"(?:Because|Since) {EN_LACK} across the listed regions, the overall failure rate (?:was|is) unavailable",
        ),
        "highest": (
            rf"{NAMES} (?:had|recorded|posted) the (?P<tie>joint[- ]?)?highest {EN_RATE}(?: at {RATE}|\s*\({AFTER_RATE}\))",
            rf"{NAMES} (?:led|topped the list) (?:with|at) {RATE}",
            rf"The highest {EN_RATE} (?:is|was) (?:in|recorded in) {NAMES}\s*\({RATE}\)",
            rf"{NAMES} (?P<tie>tied for) the highest {EN_RATE}(?: at {RATE}|\s*\({AFTER_RATE}\))",
        ),
        "zero": (
            rf"{NAMES} recorded {RATE}",
            rf"{NAMES}(?:'s|') failure rate (?:was|is) {RATE}",
            rf"{NAMES} had a {RATE} failure rate",
        ),
        "missing": (
            rf"(?:The )?(?:failure )?rates? for {NAMES} (?:{EN_UNAVAILABLE}|was unavailable) because "
            rf"(?:{EN_LACK}|(?:they|(?P<single>it)) had no valid (?:inspections|results)|(?P<pair>neither) had a valid result)",
            rf"(?:Because|Since) {NAMES} had no valid (?:inspections|results), their (?:failure )?rates {EN_UNAVAILABLE}",
            rf"(?:Because|Since) {EN_LACK} for {NAMES}, their (?:failure )?rates {EN_UNAVAILABLE}",
            rf"No valid (?:inspections|results) were available for {NAMES}",
            rf"{NAMES} had no valid (?:inspections|results)(?:, so their rates (?:are|were) unavailable)?",
            rf"{NAMES} lacked valid (?:inspections|results)",
        ),
    },
}


def normalize(text):
    return " ".join(unicode_normalize("NFKC", text).replace("’", "'").split())


def report_clauses(text, names):
    # Skip punctuation within names and periods within decimal values.
    punctuated = [re.escape(name) for name in sorted(names, key=len, reverse=True) if "." in name or ";" in name]
    boundaries = re.compile("|".join([*punctuated, r"(?P<stop>\.(?=\s|$))", r"(?P<separator>;)"]),
                            re.IGNORECASE)
    start = 0
    for match in boundaries.finditer(text):
        if match.lastgroup is not None:
            yield text[start:match.start()].strip()
            start = match.end()
    if text[start:].strip():
        yield text[start:].strip()


def parse_regions(value, names, lang):
    value = value.casefold()
    names = {name.casefold() for name in names}
    separators = (r"\s*(?:,|·|와|과|및)\s*",) if lang == "ko" else (
        r"\s*,\s*", r"\s*,\s*and\s+", r"\s+and\s+",
    )
    delimiters = [re.compile(pattern) for pattern in separators]
    # Retain up to two complete readings at each offset to detect ambiguity.
    paths: dict[int, list[tuple[str, ...]]] = {0: [()]}
    for start in range(len(value)):
        if start not in paths:
            continue
        for name in names:
            if not value.startswith(name, start):
                continue
            end = start + len(name)
            if end == len(value):
                next_starts = {end}
            else:
                next_starts = {m.end() for sep in delimiters
                               if (m := sep.match(value, end)) and m.end() < len(value)}
            for next_start in next_starts:
                readings = paths.setdefault(next_start, [])
                for earlier in paths[start]:
                    reading = (*earlier, name)
                    if len(readings) < 2 and reading not in readings:
                        readings.append(reading)
    result = paths.get(len(value), [])
    return Counter(result[0]) if len(result) == 1 else None


def rates_match(fields, raw_rate, percent):
    """Check every asserted rate, including both slots in a Korean comparison."""
    slots = [slot for slot in ("rate", "after") if fields.get(slot) is not None]
    if raw_rate is None or not slots:
        return False
    displayed = percent(raw_rate)
    for slot in slots:
        amount = decimal(fields[slot])
        prefix, suffix = fields[slot + "_prefix"], fields[slot + "_suffix"]
        if prefix or suffix:
            # A strict bound checks the unrounded proportion. Report true zeros separately.
            if (prefix and suffix) or amount != REPORT_THRESHOLD_PCT or not 0 < raw_rate * 100 < amount:
                return False
        elif displayed.startswith("<") or amount != Decimal(displayed):
            return False
    return True


def report_diagnostics(text, counts, total, lang, percent, conclusion_issues=None):
    """Separate false supported claims from claims this bounded grammar cannot verify.

    Clause numbers are one-based, after whitespace normalization. Required claims
    omitted from the report are incomplete coverage, not evidence of bad arithmetic.
    """
    errors = []
    names = {normalize(name) for name, _ in counts.values()}
    named_rates = [(normalize(name).casefold(), count.rate) for name, count in counts.values()]
    actual_rates = dict(named_rates)
    highest = max((rate for _, rate in named_rates if rate is not None), default=None)
    expected = {
        "highest": Counter(name for name, rate in named_rates if highest is not None and rate == highest),
        "zero": Counter(name for name, rate in named_rates if rate == 0),
        "missing": Counter(name for name, rate in named_rates if rate is None),
    }
    observed = {kind: Counter() for kind in expected}
    totals = []
    aggregate_issues = []
    unreadable_aggregate = False
    invalid_claims = set()
    unrecognized = []
    unsupported = []
    seen = set()
    for number, clause in enumerate(report_clauses(normalize(text), names), 1):
        for kind, options in PATTERNS[lang].items():
            match = next((m for pattern in options if (m := re.fullmatch(pattern, clause, re.IGNORECASE))), None)
            if match is None:
                continue
            fields = match.groupdict()
            if kind != 'zero':
                seen.add('aggregate' if kind == 'no-total' else kind)
            if kind == "aggregate":
                basis = (fields["basis"] or "").strip().casefold()
                rate = PARSE_RATE.fullmatch(fields.get("rate") or fields["after"])
                counts_agree = (total.rate is not None and basis in ("valid", "유효 판정")
                              and integer(fields["failed"]) == total.failed and integer(fields["valid"]) == total.valid
                              )
                if rate is None:
                    unsupported.append({'clause': number, 'text': clause, 'field': 'rate'})
                    unreadable_aggregate = True
                totals.append(counts_agree and (rate is None or rates_match(rate.groupdict(), total.rate, percent)))
            elif kind == "no-total":
                totals.append(total.rate is None)
            else:
                regions = parse_regions(fields["names"], names, lang)
                wanted_rate = highest if kind == "highest" else 0
                rates_agree = kind == "missing" or rates_match(fields, wanted_rate, percent)
                if kind == 'zero':
                    # These surface forms also express a nonzero per-group rate.
                    # Verify each named group against its own source proportion.
                    rates_agree = regions is not None and all(
                        rates_match(fields, actual_rates[name], percent) for name in regions)
                    if regions and any(actual_rates[name] == 0 for name in regions):
                        seen.add('zero')
                tie_agrees = not fields.get("tie") or sum(expected["highest"].values()) > 1
                region_count = sum(regions.values()) if regions else 0
                pronouns_agree = (not fields.get("pair") or region_count == 2) and (
                    not fields.get("single") or region_count == 1
                )
                if fields.get("each") and region_count < 2:
                    pronouns_agree = False
                if not regions or region_count != len(regions) or not rates_agree or not tie_agrees or not pronouns_agree:
                    if kind == "zero":
                        invalid_claims.add("group_rate")
                        if regions and conclusion_issues is not None:
                            conclusion_issues.setdefault("group_rates", {}).update({
                                name: percent(row.rate) for name, row in counts.values()
                                if normalize(name).casefold() in regions})
                    else:
                        invalid_claims.add(kind)
                else:
                    # Repeating a true sentence adds no new claim.
                    observed[kind] |= Counter({name: amount for name, amount in regions.items()
                                              if kind != 'zero' or actual_rates[name] == 0})
            if kind in ('aggregate', 'no-total') and not totals[-1]:
                aggregate_issues.append({'clause': number, 'text': clause, 'failed': total.failed,
                                         'valid': total.valid, 'rate': percent(total.rate) if total.valid else None})
            break
        else:
            unrecognized.append(clause)
            unsupported.append({'clause': number, 'text': clause})
    if not totals or not all(totals) or unreadable_aggregate:
        errors.append("report.aggregate")
    missing = [kind for kind in expected if expected[kind] and kind not in seen]
    if 'aggregate' not in seen:
        missing.insert(0, 'aggregate')
    unsupported.extend({'missing': kind} for kind in missing)
    calculation_errors = ['report.aggregate'] if totals and not all(totals) else []
    if invalid_claims or any(observed[kind] != expected[kind] for kind in expected if kind in seen):
        calculation_errors.append('report.conclusion')
    invalid_claims.update(kind for kind in expected if observed[kind] != expected[kind])
    if invalid_claims or unrecognized:
        errors.append("report.conclusion")
        if conclusion_issues is not None:
            conclusion_issues.update({kind: [] for kind in invalid_claims})
            if unrecognized:
                conclusion_issues["unrecognized"] = unrecognized
    if conclusion_issues is not None and aggregate_issues:
        conclusion_issues['aggregate_clauses'] = aggregate_issues
    return diagnostic_result(errors, calculation_errors, unsupported)


def diagnostic_result(errors, calculation_errors, unsupported):
    code = 1 if calculation_errors else 2 if unsupported else 0
    return {'status': ('match', 'calculation_error', 'unsupported')[code],
            'exit_code': code, 'complete': not unsupported,
            'errors': errors, 'calculation_errors': calculation_errors,
            'unsupported': unsupported}


def report_errors(text, counts, total, lang, percent, conclusion_issues=None):
    """Legacy error-code list; use report_diagnostics for supported/unknown separation."""
    return report_diagnostics(text, counts, total, lang, percent, conclusion_issues)['errors']
