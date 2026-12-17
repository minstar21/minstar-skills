"""Issue a matched results.json and report.md from the study's native results and plan."""

import argparse
from codecs import BOM_UTF8
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import uuid

from research_claims import MARKER_NAME, MARKER_TEMPLATE, PLAN_FIELDS, plan_selection
from research_sources import COHORTS, audio_facts, mapping, parse_source, read_source


METHOD_LABELS = {"비교 전 방법": "before", "비교 후 방법": "after", "분석 집단": "cohort", "보고서 ID": "report_id"}
METHOD_LINE = re.compile(r"- (" + "|".join(METHOD_LABELS) + r") `([^`]+)`")
EXPLICIT = "export RAW.json DRAFT.md NEW_DIR --plan PLAN.json"


def read_method(path):
    """Read the four explicit study fields in an unformatted Markdown list."""
    plan = {}
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        field = METHOD_LINE.fullmatch(line)
        if field:
            key = METHOD_LABELS[field[1]]
            if key in plan:
                raise ValueError(f"{path.name}:{number}: duplicate {field[1]}.")
            plan[key] = field[2]
        elif line.strip():
            # Titles and plain prose may accompany the list. Reject other markup
            # (including quoted, commented or fenced examples) instead of guessing.
            plain = re.fullmatch(r"(?:# )?[^\W_][^`<>]*", line)
            if not plain or line.startswith(tuple(METHOD_LABELS)) or re.match(r"\d+[.)]\s", line):
                raise ValueError(f"{path.name}:{number}: expected a plain title, paragraph or exact study field.")
    missing = [label for label, key in METHOD_LABELS.items() if key not in plan]
    if missing:
        raise ValueError(f"{path.name}: missing " + ", ".join(missing))
    return {key: plan[key] for key in (*PLAN_FIELDS, "report_id")}


def folder_plan(folder):
    if not folder.is_dir():
        raise ValueError(f"Study folder does not exist: {folder}")
    json_path, method_path = folder / "plan.json", folder / "method.md"
    has_json = json_path.exists() or json_path.is_symlink()
    has_method = method_path.exists() or method_path.is_symlink()
    if not (has_json or has_method):
        raise ValueError(f"{folder}: supply the approved plan.json or method.md.")
    if not has_json:
        return read_method(method_path), "method.md"
    plan = read_source(json_path)
    if has_method:
        method = read_method(method_path)
        plan.setdefault("report_id", method["report_id"])
        if plan != method:
            raise ValueError("plan.json and method.md disagree. Check the approved study plan.")
    return plan, ("plan.json + method.md" if has_method else "plan.json")


def publish_directory(staged, target):
    """Atomically move a complete directory into a previously unused name."""
    if os.name == "nt":
        # On Windows rename always fails if the destination already exists.
        os.rename(staged, target)
        return
    # POSIX rename would silently replace a competing empty directory.
    import ctypes
    libc = ctypes.CDLL(None, use_errno=True)
    source, destination = os.fsencode(staged), os.fsencode(target)
    if sys.platform.startswith("linux") and hasattr(libc, "renameat2"):
        status = libc.renameat2(-100, source, -100, destination, 1)  # AT_FDCWD, RENAME_NOREPLACE
    elif sys.platform == "darwin" and hasattr(libc, "renamex_np"):
        status = libc.renamex_np(source, destination, 4)  # RENAME_EXCL
    else:
        raise OSError("This platform cannot atomically publish a new directory without overwriting.")
    if status != 0:
        error = ctypes.get_errno()
        raise OSError(error, os.strerror(error), str(target))


def verify_staged_pair(folder, raw_json, draft, plan):
    # JSON strings and booleans cannot equal bytes. Compare exact number tokens
    # so that 1, true and high-precision measurements stay distinguishable.
    def exact_json(text):
        return parse_source(text, parse_int=str.encode, parse_float=str.encode)

    try:
        staged = exact_json((folder / "results.json").read_bytes().decode("utf-8"))
    except ValueError as exc:
        raise OSError(f"발급 중단 · 저장한 results.json을 읽을 수 없습니다. {exc}") from exc
    if staged.pop("review_plan", None) != plan:
        raise OSError("발급 중단 · results.json의 비교 계획 또는 보고서 ID가 입력과 다릅니다.")
    if staged != exact_json(raw_json):
        raise OSError("발급 중단 · results.json의 원자료 값, 행 순서 또는 메타데이터가 입력과 다릅니다.")

    saved = (folder / "report.md").read_bytes()
    bom = BOM_UTF8 if saved.startswith(BOM_UTF8) else b""
    content = saved[len(bom):]
    first = re.match(rb"([^\r\n]*)(?:\r\n|\r|\n)", content)
    if not first or first[1] != MARKER_TEMPLATE.format(plan["report_id"]).encode("ascii"):
        raise OSError("발급 중단 · report.md 첫 줄의 보고서 ID가 발급 계획과 다릅니다.")
    if bom + content[first.end():] != draft.encode("utf-8"):
        raise OSError("발급 중단 · report.md의 본문이 원래 초안과 다릅니다.")
    return len(staged["rows"])


def _export(raw_json, draft, study_plan, output_dir):
    source = parse_source(raw_json)
    if "review_plan" in source:
        raise ValueError("Results already contain review_plan. Start from the original native results.")
    if not isinstance(draft, str):
        raise ValueError("draft_markdown must be UTF-8 report text.")
    body = draft.removeprefix("\ufeff")
    if MARKER_NAME.search("\n".join(body.splitlines())):
        raise ValueError("Draft already contains a report ID directive. Use the original untagged draft.")
    plan = mapping(study_plan, "study plan").copy()
    if "report_id" not in plan:
        plan["report_id"] = str(uuid.uuid4())
    selected = plan_selection(plan)
    audio_facts(source, **selected)

    target = Path(output_dir).absolute()
    if target.exists() or target.is_symlink():
        raise FileExistsError(f"Choose a new output directory: {target}")
    # Keep the original JSON tokens (including precision in unrelated native fields).
    head, brace, members = raw_json.partition("{")
    header = json.dumps(plan, ensure_ascii=False, allow_nan=False)
    results = head + brace + '\n  "review_plan": ' + header + "," + members
    ending = re.search(r"\r\n|\r|\n", body)
    marker = MARKER_TEMPLATE.format(plan["report_id"])
    report = ("\ufeff" if draft.startswith("\ufeff") else "") + marker + (ending[0] if ending else "\n") + body
    with tempfile.TemporaryDirectory(dir=target.parent) as staging:
        folder = Path(staging) / "pair"
        folder.mkdir()
        (folder / "results.json").write_bytes(results.encode("utf-8"))
        (folder / "report.md").write_bytes(report.encode("utf-8"))
        row_count = verify_staged_pair(folder, raw_json, draft, plan)
        publish_directory(folder, target)
    return plan["report_id"], row_count


def export_audio_text(raw_json, draft_markdown, study_plan, output_dir):
    """Issue a pair preserving the original JSON tokens and draft line endings."""
    return _export(raw_json, draft_markdown, study_plan, output_dir)


def export_audio_pair(native_results, draft_markdown, study_plan, output_dir):
    """Publish native JSON-compatible dict, Markdown str and study-plan dict to a new folder.

    Return the issued report ID. An optional plan report_id is preserved. Raise ValueError
    for invalid inputs or OSError on publication failure. Inputs are never edited.
    """
    try:
        raw_json = json.dumps(mapping(native_results, "native_results"), ensure_ascii=False,
                              indent=2, allow_nan=False)
    except TypeError as exc:
        raise ValueError("native_results must contain JSON values.") from exc
    report_id, _ = _export(raw_json, draft_markdown, study_plan, output_dir)
    return report_id


def main(argv=None, prog=None):
    parser = argparse.ArgumentParser(
        prog=prog, description=__doc__, allow_abbrev=False,
        usage="%(prog)s FOLDER\n       %(prog)s RAW.json DRAFT.md OUTDIR [study options]",
        epilog="Choose --plan PLAN.json or all three study flags. Optional report_id uses 1-64 "
               "ASCII letters/digits, '.', '_' or '-', beginning with a letter or digit. "
               "Without one, each export issues a fresh UUID. Review the pair with the audio command.")
    parser.add_argument("raw", metavar="FOLDER|RAW.json", type=Path,
                        help="study folder with raw.json, draft.md and approved plan.json or method.md "
                             "(publishes to FOLDER/issued), or native results in explicit mode")
    parser.add_argument("draft", metavar="DRAFT.md", type=Path, nargs="?", help="untagged UTF-8 Markdown draft")
    parser.add_argument("outdir", metavar="OUTDIR", type=Path, nargs="?", help="new directory in an existing parent")
    parser.add_argument("--plan", action="append", metavar="PLAN.json", type=Path,
                        help="JSON object with before, after, cohort and optional report_id")
    parser.add_argument("--before", action="append", metavar="METHOD", help="native baseline method key")
    parser.add_argument("--after", action="append", metavar="METHOD", help="distinct native comparison method key")
    parser.add_argument("--cohort", action="append", choices=COHORTS, help="population set by the study plan")
    parser.add_argument("--report-id", action="append", metavar="ID", help="study-issued ID in explicit flag mode")
    parser.add_argument("--lang", choices=("ko", "en"), default="ko", help="language for the preservation receipt")
    args = parser.parse_args(argv)
    supplied = {k: getattr(args, k) for k in (*PLAN_FIELDS, "report_id") if getattr(args, k) is not None}
    folder_mode = args.draft is None
    raw, draft, target = args.raw, args.draft, args.outdir
    try:
        if folder_mode:
            if supplied or args.plan is not None:
                raise ValueError("Folder export takes only the study directory.")
            plan, origin = folder_plan(raw)
            raw, draft, target = raw / "raw.json", raw / "draft.md", raw / "issued"
        elif target is None:
            raise ValueError(f"Choose a new output directory. Use: {EXPLICIT}")
        elif args.plan is not None:
            if len(args.plan) != 1 or supplied:
                raise ValueError("Supply one --plan file alone, or use the explicit study flags.")
            plan = read_source(args.plan[0])
            origin = str(args.plan[0])
        else:
            if not all(k in supplied for k in PLAN_FIELDS) or any(len(v) != 1 for v in supplied.values()):
                raise ValueError("Supply --before, --after and --cohort once each, with optional --report-id.")
            plan = {k: v[0] for k, v in supplied.items()}
            origin = "command options" if args.lang == "en" else "명령 옵션"
        report_id, rows = _export(raw.read_bytes().decode("utf-8"), draft.read_bytes().decode("utf-8"), plan, target)
        id_source = "지정 ID" if "report_id" in plan else "생성 ID"
        group = "적격 사례" if plan["cohort"] == "accepted" else "불확실 사례 포함 전체"
        print(f"Report ID {report_id}\n{target / 'results.json'}\n{target / 'report.md'}")
        if args.lang == "en":
            id_source = "supplied ID" if "report_id" in plan else "generated ID"
            group = "eligible cases" if plan["cohort"] == "accepted" else "all cases including uncertain cases"
            print(f"Source preservation verified · values, order and metadata of all {rows} rows match the original.")
            print(f"Review plan verified · {origin} · baseline {plan['before']} → comparison {plan['after']} · "
                  f"cohort {plan['cohort']} ({group}) · {id_source} {report_id}")
            print("Draft preservation verified · the full draft matches the original after removing the first-line ID. "
                  "Check table values with the audio command.")
        else:
            print(f"원자료 보존 확인 · 전체 {rows}행의 값·순서와 메타데이터가 원본과 같습니다.")
            print(f"비교 계획 확인 · {origin} · 기준 {plan['before']} → 비교 {plan['after']} · "
                  f"집단 {plan['cohort']}({group}) · {id_source} {report_id}")
            print("표 본문 보존 확인 · ID 첫 줄을 뺀 초안 전문이 원본과 같습니다. 표 수치는 audio로 검산하세요.")
        return 0
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        if folder_mode and isinstance(exc, ValueError):
            print(f"Use the approved plan explicitly: {EXPLICIT}\n"
                  "Or replace --plan PLAN.json with --before METHOD --after METHOD --cohort GROUP "
                  "[--report-id ID].", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
