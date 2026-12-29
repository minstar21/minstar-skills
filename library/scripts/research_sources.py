"""Read native research JSON and compute claim denominators from its own records."""

from collections import Counter
import json
import math
from pathlib import Path
import sys
import unicodedata


LABELS = ("target", "other", "hold", "missing")
COHORTS = ("accepted", "with_uncertain")


def mapping(value, field):
    if not isinstance(value, dict):
        raise ValueError(f"{field}: expected a JSON object")
    return value


def count(value, field):
    if type(value) is not int or value < 0:
        raise ValueError(f"{field}: expected a nonnegative integer")
    return value


def distinct_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def finite_float(token):
    value = float(token)
    if not math.isfinite(value):
        raise ValueError("JSON number is outside the finite range")
    return value


def parse_source(text, *, parse_int=int, parse_float=finite_float):
    return mapping(json.loads(text.removeprefix("\ufeff"), object_pairs_hook=distinct_keys,
                              parse_constant=finite_float, parse_int=parse_int, parse_float=parse_float), "source")


def read_source(path):
    """Read a UTF-8 JSON file, or stdin when the path is '-'."""
    text = (sys.stdin.buffer.read().decode("utf-8") if str(path) == "-"
            else Path(path).read_text(encoding="utf-8"))
    return parse_source(text)


def print_status(scope, status, code, complete):
    """Only fixed labels, a process code and coverage. No source or diagnostic fields."""
    print(json.dumps({"scope": scope, "status": status, "exit_code": code, "complete": complete}))


def fact(numerator, denominator, evidence):
    return {"numerator": numerator, "denominator": denominator, "evidence": evidence}


def ledger_facts(data):
    panel = mapping(mapping(data, "source").get("direct_full_text_panel"), "direct_full_text_panel")
    inspected, unchanged, repaired, held = (
        count(panel.get(key), f"direct_full_text_panel.{key}")
        for key in ("inspected", "unchanged_units", "repaired_units", "held_units")
    )
    if unchanged + repaired + held != inspected:
        raise ValueError("direct_full_text_panel: unchanged + repaired + held must equal inspected")
    if "existing_train" in panel and "new_news" in panel:
        if count(panel["existing_train"], "existing_train") + count(panel["new_news"], "new_news") != inspected:
            raise ValueError("direct_full_text_panel: existing_train + new_news must equal inspected")
    # The panel counts documents; a target, a candidate inventory or a start flag
    # cannot supply the completed and eligible population counts for training.
    progress = fact(None, None, "public_eligible_unique (no matched completed / eligible training counts)")
    progress["known_unavailable"] = "public_eligible_unique" in data and data["public_eligible_unique"] is None
    sample = fact(unchanged + repaired, inspected, "direct_full_text_panel.(unchanged_units + repaired_units) / inspected")
    sample["components"] = {"unchanged": unchanged, "repaired": repaired, "held": held}
    return {"sample": sample, "progress": progress}


def normalize(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


def check_method_names(names, selected):
    for name in names:
        if name not in selected and normalize(name) in selected.values():
            raise ValueError("Use distinct method names. Another method matches a selected label.")


def indexed_labels(rows, before, after, cohort):
    """Yield native row positions, IDs and paired labels in the selected cohort."""
    if not isinstance(rows, list):
        raise ValueError("rows: expected a JSON array")
    seen = set()
    selected = {name: normalize(name) for name in (before, after)}
    checked = set(selected)
    for i, value in enumerate(rows):
        row = mapping(value, f"rows[{i}]")
        key = row.get("id")
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError(f"rows[{i}].id: expected a unique nonempty string")
        seen.add(key)
        alignment = row.get("alignment")
        if alignment not in ("accepted", "uncertain"):
            raise ValueError(f"rows[{i}].alignment: expected accepted or uncertain")
        labels = mapping(row.get("labels"), f"rows[{i}].labels")
        if not labels.keys() <= checked:
            check_method_names(labels.keys() - checked, selected)
            checked.update(labels)
        left, right = labels.get(before), labels.get(after)
        if left not in LABELS or right not in LABELS:
            raise ValueError(f"rows[{i}].labels: a selected arm is absent or has an unknown label")
        if cohort == "with_uncertain" or alignment == "accepted":
            yield i, key, left, right


def selected_labels(rows, before, after, cohort):
    for _, key, left, right in indexed_labels(rows, before, after, cohort):
        yield key, left, right


def paired_labels(rows, before, after, cohort):
    return Counter((left, right) for _, left, right in selected_labels(rows, before, after, cohort))


def check_counts(section, expected, path):
    """Native summaries may omit fields. Compare each supplied metric we use."""
    for key in expected.keys() & section.keys():
        field = f"{path}.{key}"
        if count(section[key], field) != expected[key]:
            raise ValueError(f"{field}: stored count disagrees with rows")


def check_summary(summary, before, after, pairs, baseline, result, metrics, cohort):
    check_counts(summary, {"n": sum(pairs.values())}, cohort)
    if "arms" in summary:
        arms = mapping(summary["arms"], f"{cohort}.arms")
        for arm, counts in ((before, baseline), (after, result)):
            stored = mapping(arms.get(arm), f"{cohort}.arms.{arm}")
            check_counts(stored, {label: counts[label] for label in LABELS}, f"{cohort}.arms.{arm}")
    comparison = f"{after}_vs_{before}"
    if comparison in summary:
        path = f"{cohort}.{comparison}"
        stored = mapping(summary[comparison], path)
        check_counts(stored, metrics, path)
        if "transitions" in stored:
            transitions = mapping(stored["transitions"], f"{path}.transitions")
            expected = {f"{left}/{right}": number for (left, right), number in pairs.items()}
            # Sparse summaries omit zero transitions.
            allowed = {f"{a}/{b}" for a in LABELS for b in LABELS}
            if transitions.keys() - allowed:
                raise ValueError(f"{path}.transitions: unknown label pair")
            actual = {k: n for k, v in transitions.items() if (n := count(v, f"{path}.transitions.{k}"))}
            if actual != expected:
                raise ValueError(f"{path}.transitions: stored counts disagree with rows")


def audio_facts(data, before, after, cohort):
    if cohort not in COHORTS:
        raise ValueError("cohort: expected accepted or with_uncertain")
    if not all(isinstance(x, str) and x.strip() for x in (before, after)):
        raise ValueError("before and after must name source arms")
    rows = mapping(data, "source").get("rows")
    pairs = paired_labels(rows, before, after, cohort)
    summary = mapping(data[cohort], cohort) if cohort in data else {}
    if not rows:
        arms = mapping(summary.get("arms"), f"{cohort}.arms")
        check_method_names(arms, {name: normalize(name) for name in (before, after)})
        if before not in arms or after not in arms:
            raise ValueError("Empty rows need a native arms summary identifying both selected arms")
    baseline, result = Counter(), Counter()
    for (left, right), n in pairs.items():
        baseline[left] += n
        result[right] += n
    metrics = {
        "initial_correct": baseline["target"],
        "initial_wrong_or_hold": baseline["other"] + baseline["hold"],
        "recovered": pairs["other", "target"] + pairs["hold", "target"],
        "damaged": baseline["target"] - pairs["target", "target"],
        "damaged_to_wrong_name": pairs["target", "other"],
        "missing_pairs": sum(n for pair, n in pairs.items() if "missing" in pair),
    }
    check_summary(summary, before, after, pairs, baseline, result, metrics, cohort)
    scope = "all rows" if cohort == "with_uncertain" else "rows[alignment=accepted]"
    source = f"{scope}, labels[{before}] -> labels[{after}]"
    recovery = fact(metrics["recovered"], metrics["initial_wrong_or_hold"],
                    f"{source}: initially other/hold now target / initially other/hold")
    recovery["components"] = {"from_other": pairs["other", "target"], "from_hold": pairs["hold", "target"]}
    accuracy = fact(result["target"], sum(pairs.values()), f"{source}: final target / cohort size")
    accuracy["label_counts"] = {label: result[label] for label in LABELS}
    return {
        "accuracy": accuracy,
        "recovery": recovery,
        "damage": fact(metrics["damaged"], baseline["target"],
                       f"{source}: initially target now other/hold/missing / initially target"),
    }
