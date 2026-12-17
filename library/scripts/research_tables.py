"""Verify pipe-delimited audio result tables using their declared methods and population."""

import json
import re
import unicodedata

from research_sources import COHORTS, LABELS, audio_facts, distinct_keys, indexed_labels, mapping


OUTCOMES = {"정답": "accuracy", "correct": "accuracy", "틀린 이름": "other", "오답": "other",
            "wrong": "other", "유보": "hold", "held": "hold", "누락": "missing", "missing": "missing"}
CHANGES = {"오답·유보 복구": "recovery", "정답 손상": "damage"}
DASH = {"—", "–", "-"}
CASE_ID_LIMIT = 4
# For each transition rate, qualifying baseline labels and final labels that count in its numerator.
TRANSITIONS = {"recovery": (("other", "hold"), ("target",)),
               "damage": (("target",), ("other", "hold", "missing"))}
EVIDENCE_FIELDS = {"id", "recording_ref", "before_label", "after_label"}

# Display names for the two row-selection rules, independent of the report's configuration.
COHORT_TITLES = {
    "accepted": ("accepted", "accepted cases", "accepted cohort", "accepted only", "accepted-only cases",
                 "eligible cases", "eligible cases only", "eligible cohort", "eligible only",
                 "적격", "적격 사례", "적격 사례만", "적격 집단", "적격 사례 전체", "적격 사례만 포함"),
    "with_uncertain": ("with_uncertain", "all cases", "all rows", "full cohort", "including uncertain cases",
                       "accepted and uncertain cases", "eligible and uncertain cases", "전체", "전체 사례",
                       "전체 집단", "검토 대상 전체", "불확실 사례 포함", "불확실 사례를 포함한 전체",
                       "적격 및 불확실 사례", "적격 사례와 불확실 사례"),
}


def title_key(title):
    label = " ".join(unicodedata.normalize("NFKC", title).casefold().split())
    for marker in ("**", "__", chr(96)):
        if label.startswith(marker) and label.endswith(marker) and len(label) > 2 * len(marker):
            return label[len(marker):-len(marker)].strip()
    return label


STANDARD_COHORTS = {title_key(title): cohort for cohort, titles in COHORT_TITLES.items() for title in titles}


def cohort_bindings(raw, name):
    lookup = {}
    for title, key in mapping(raw, name).items():
        label = title_key(title)
        if not label or key not in COHORTS or (label in lookup and lookup[label] != key):
            raise ValueError(f"{name}: invalid or conflicting population binding {title!r} -> {key!r}")
        lookup[label] = key
    return lookup


def split_row(line):
    line = line.strip()
    if not (line.startswith("|") and line.endswith("|")):
        return None
    return [value.strip() for value in line[1:-1].split("|")]


def is_header(lines, i):
    if i + 1 >= len(lines):
        return False
    header, divider = split_row(lines[i]), split_row(lines[i + 1])
    return bool(header and divider and len(header) == len(divider) >= 2
                and all(re.fullmatch(r":?-{3,}:?", part) for part in divider))


def aliases(raw, allowed, name):
    lookup = {key: key for key in allowed}
    for label, key in mapping(raw, name).items():
        if not label.strip() or label.strip() != label or not isinstance(key, str) or key not in allowed:
            raise ValueError(f"{name}: invalid header binding {label!r} -> {key!r}")
        if label in lookup and lookup[label] != key:
            raise ValueError(f"{name}: conflicting native identifier {label!r}")
        lookup[label] = key
    return lookup


def table_row_metric(label, methods):
    if label.lower() in OUTCOMES:
        return OUTCOMES[label.lower()], None
    # The row supplies the baseline; its location in the column order is irrelevant.
    method, sep, suffix = label.rpartition("의 ")
    if sep and method in methods and suffix in CHANGES:
        return CHANGES[suffix], methods[method]
    match = re.fullmatch(r"(?i:(recovery|damage) vs) (.+)", label)
    if match and match[2] in methods:
        return match[1].lower(), methods[match[2]]
    return None, None


def issue(reason, message, status="unverified"):
    return {"status": status, "reason": reason, "message": message}


class AudioTables:
    def __init__(self, data, selection, bindings, selected_facts, definitions=None):
        self.data = data
        self.before = selection["before"]
        self.after = selection["after"]
        self.cohort = selection["cohort"]
        self.facts = {self.after: selected_facts}
        self.case_samples = {}
        native = (set(data["rows"][0]["labels"]) if data["rows"]
                  else set(data[self.cohort]["arms"]))
        if bindings.keys() - {"methods", "cohorts"}:
            raise ValueError("Table context accepts methods and cohorts")
        self.methods = aliases(bindings.get("methods", {}), native, "methods")
        self.scopes = cohort_bindings(bindings.get("cohorts", {}), "cohorts")
        self.definitions = cohort_bindings(definitions or {}, "cohort definitions")

    def case_evidence(self, metric, check, lang="ko"):
        """Yield evidence lines for one contradicted numeric cell in the brief review."""
        method = check["method"]
        if method not in self.case_samples:
            samples = {}
            for case in indexed_labels(self.data["rows"], self.before, method, self.cohort):
                _, _, left, right = case
                bucket = samples.setdefault((left, right), [])
                if len(bucket) < CASE_ID_LIMIT:
                    bucket.append(case)
            self.case_samples[method] = samples

        def matches(left_labels, right_labels):
            # Keeping the first four per transition preserves the first four of any union.
            return sorted(case for (left, right), cases in self.case_samples[method].items()
                          if left in left_labels and right in right_labels for case in cases)

        if metric in ("recovery", "damage"):
            initial, final = TRANSITIONS[metric]
            positive, remaining = ("복구", "미복구") if metric == "recovery" else ("손상", "정답 유지")
            if lang == "en":
                positive, remaining = ("recovered", "not recovered") if metric == "recovery" else ("damaged", "still correct")
            numerator = f"Numerator case ({positive})" if lang == "en" else f"분자 사례 ({positive})"
            denominator = (f"Denominator-only case ({remaining})" if lang == "en"
                           else f"분모만 해당하는 사례 ({remaining})")
            alternatives = []
            for title, outcomes in ((numerator, final), (denominator, set(LABELS) - set(final))):
                cases = matches(initial, outcomes)
                if cases:
                    position, key, left, right = cases[0]
                    yield (f"{title} · rows[{position}] · ID {json.dumps(key, ensure_ascii=False)}"
                           f" · {self.before}={left} → {method}={right}")
                    if "review_plan" in self.data and len(cases) > 1:
                        positions = ", ".join(f"rows[{case[0]}]" for case in cases[1:3])
                        alternatives.append(f"{title} {positions}")
                else:
                    yield f"{title} · 0 cases" if lang == "en" else f"{title} · 0건"
            if alternatives:
                yield ("Other evidence positions · " if lang == "en" else "다른 근거 위치 · ") + " / ".join(alternatives)
            return

        def display(right_labels, total):
            ids = [case[1] for case in matches(LABELS, right_labels)[:CASE_ID_LIMIT]]
            rest = total - len(ids)
            suffix = (f" and {rest} more" if lang == "en" else f" 외 {rest}건") if rest else ""
            return json.dumps(ids, ensure_ascii=False) + suffix

        if check["reason"] == "table_count":
            title = f"Source method {method} · count IDs " if lang == "en" else f"원자료 방법 {method} · 건수 ID "
            yield title + display((metric,), check["expected"])
        else:
            numerator = display(("target",), check["numerator"])
            denominator = display(LABELS, check["denominator"])
            yield (f"Source method {method} · numerator IDs {numerator} · denominator IDs {denominator}" if lang == "en"
                   else f"원자료 방법 {method} · 분자 ID {numerator} · 분모 ID {denominator}")

    def check_evidence(self, path, metric, claims, lang="ko"):
        """Check reviewer-selected native rows in either order against the bound report comparison."""
        if "review_plan" not in self.data:
            raise ValueError("Evidence requires a report issued with its ID and review_plan." if lang == "en"
                             else "근거 파일은 보고서 ID와 비교 계획을 함께 발급한 연구표에 사용하세요.")
        if not any(c.get("metric") == metric and c.get("baseline") == self.before
                   and c.get("cohort") == self.cohort and any(k["method"] == self.after for k in c.get("checks", []))
                   for c in claims):
            raise ValueError(f"No {metric} table row matches the issued methods and cohort." if lang == "en"
                             else f"발급 계획의 방법·집단과 연결된 {metric} 표 행을 찾을 수 없습니다.")
        submitted = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=distinct_keys)
        if not isinstance(submitted, list) or len(submitted) != 2:
            raise ValueError("Supply one numerator case and one denominator-only case in a two-row evidence array."
                             if lang == "en" else "근거 파일에는 분자 사례와 분모에만 해당하는 사례를 한 행씩 넣으세요.")
        for item in submitted:
            if (not isinstance(item, dict) or item.keys() != EVIDENCE_FIELDS
                    or not all(isinstance(v, str) and v.strip() for v in item.values())):
                raise ValueError("Each evidence row requires nonempty id, recording_ref, before_label and after_label strings."
                                 if lang == "en" else "각 근거 행에 id, recording_ref, before_label, after_label 문자열이 필요합니다.")
        ids = {item["id"] for item in submitted}
        rows = {row["id"]: (i, row) for i, row in enumerate(self.data["rows"]) if row["id"] in ids}
        initial, final = TRANSITIONS[metric]
        checks = []
        for item in submitted:
            key = item["id"]
            check = {"id": key}
            checks.append(check)
            if key not in rows:
                check["error"] = "원자료에 없는 ID"
                continue
            position, row = rows[key]
            check["position"] = position
            left, right = row["labels"][self.before], row["labels"][self.after]
            if self.cohort == "accepted" and row["alignment"] != "accepted":
                check["error"] = "승인된 적격 집단 밖의 사례"
            elif (left, right) != (item["before_label"], item["after_label"]):
                check["error"] = f"원자료 판정 {self.before}={left} → {self.after}={right}"
            elif row.get("recording_ref") != item["recording_ref"]:
                check["error"] = "원자료 녹음 참조값과 불일치"
            elif left not in initial:
                check["error"] = f"{metric} 분모 밖의 기준 판정 {left}"
            else:
                check["role"] = "numerator" if right in final else "denominator_only"
        roles = {check.get("role") for check in checks}
        return {"metric": metric, "matched": len(ids) == 2 and roles == {"numerator", "denominator_only"},
                "rows": checks}

    def check_row(self, header, cells):
        title = title_key(header[0])
        standard = STANDARD_COHORTS.get(title)
        defined, declared = self.definitions.get(title), self.scopes.get(title)
        scope = standard or defined
        if scope is None:
            return issue("table_cohort", f"표 제목 {header[0]!r}의 독립 집단 정의가 필요합니다. "
                         "연구계획에서 확인한 제목 대응을 --cohort-definitions로 지정하세요.")
        if any(key is not None and key != scope for key in (defined, declared)):
            choices = [f"실행 선택 {self.cohort!r}"]
            if declared is not None:
                choices.append(f"제목 대응 {declared!r}")
            if defined is not None:
                choices.append(f"연구 정의 {defined!r}")
            return issue("table_cohort_conflict", f"표 제목 {header[0]!r}의 집단은 {scope!r}입니다. "
                         + ", ".join(choices) + ". 연구계획과 다른 설정을 고치세요.",
                         "contradicted")
        arms = [self.methods.get(title) for title in header[1:]]
        if scope != self.cohort:
            return issue("table_cohort", f"표 집단 {header[0]!r}과 선택 집단 {self.cohort!r}의 연결을 확인하세요.")
        if None in arms or len(set(arms)) != len(arms) or self.after not in arms:
            return issue("table_methods", "열 제목의 원본 방법 키, 중복 열, 선택한 비교 방법의 포함 여부를 확인하세요.")
        if len(cells) != len(header):
            return issue("table_width", f"열 제목은 {len(header)}칸, 이 행은 {len(cells)}칸입니다.")
        metric, baseline = table_row_metric(cells[0], self.methods)
        if metric is None:
            return issue("table_metric", f"행 이름 {cells[0]!r}의 지표와 비교 기준을 확인하세요.")
        if baseline and baseline != self.before:
            return issue("table_baseline", f"행의 기준 방법 {baseline!r}과 선택한 기준 방법 {self.before!r}이 다릅니다.",
                         "contradicted")
        checks = []
        for title, arm, cell in zip(header[1:], arms, cells[1:]):
            if arm not in self.facts:
                self.facts[arm] = audio_facts(self.data, self.before, arm, self.cohort)
            result = self.check_cell(metric, arm, cell)
            checks.append({"column": title, "method": arm, "value": cell, **result})
        statuses = {item["status"] for item in checks}
        status = next(s for s in ("contradicted", "unverified", "supported") if s in statuses)
        return {"status": status, "reason": "table_cells", "cohort": scope,
                "cohort_evidence": "standard_title" if standard else "study_definition", "metric": metric,
                "baseline": baseline, "checks": checks}

    def check_cell(self, metric, arm, cell):
        facts = self.facts[arm]
        if metric in ("other", "hold", "missing"):
            expected = facts["accuracy"]["label_counts"][metric]
            if not re.fullmatch(r"[0-9]+", cell):
                return issue("table_value", "이 행에는 선택한 방법의 사례 수를 정수로 적습니다.")
            correct = int(cell) == expected
            return {"status": "supported" if correct else "contradicted", "reason": "table_count",
                    "expected": expected, "message": f"원자료 건수 {expected}"}
        if metric in ("recovery", "damage") and arm == self.before:
            return {"status": "supported" if cell in DASH else "contradicted", "reason": "table_self_comparison",
                    "message": "기준 방법 자신과의 비교 칸은 대시로 표시합니다."}
        n, d = (facts[metric][k] for k in ("numerator", "denominator"))
        ratio = re.fullmatch(r"([0-9]+)\s*/\s*([0-9]+)", cell)
        if ratio:
            correct = d > 0 and (int(ratio[1]), int(ratio[2])) == (n, d)
        elif cell in DASH or cell.lower() in ("미산출", "n/a"):
            correct = d == 0
        else:
            return issue("table_value", "분자/분모 또는 미산출 표기를 확인하세요.")
        return {"status": "supported" if correct else "contradicted", "reason": "table_ratio",
                "numerator": n, "denominator": d, "evidence": facts[metric]["evidence"],
                "message": f"원자료 분자/분모 {n}/{d}" if d else "선택한 집단의 분모가 0이므로 미산출입니다."}

    def lines(self, report):
        """Yield ordinary lines or audited data rows, keeping source text and line numbers."""
        lines = report.splitlines()
        i = 0
        fence = None
        while i < len(lines):
            marker = re.match(r"^ {0,3}(\x60{3,}|~{3,})(.*)$", lines[i])
            if marker and not fence:
                fence = marker[1]
            elif marker and fence and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
            if not fence and is_header(lines, i):
                header = split_row(lines[i])
                header_line = i + 1
                i += 2
                if i == len(lines) or not split_row(lines[i]) or is_header(lines, i):
                    yield header_line, lines[header_line - 1], issue("table_empty", "열 제목 뒤에 결과 행이 필요합니다.")
                while i < len(lines) and (cells := split_row(lines[i])) and not is_header(lines, i):
                    yield i + 1, lines[i], {"header_line": header_line, "header": header, "row_label": cells[0],
                                            **self.check_row(header, cells)}
                    i += 1
            else:
                yield i + 1, lines[i], None
                i += 1
