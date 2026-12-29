"""Inspect, explicitly connect, and revalidate a user's CSV; standard library only."""
import argparse
from collections import Counter
import csv
from itertools import islice
import json
from pathlib import Path
import sys

from report_mapping import adapt_csv, mapping_rules
from research_sources import read_source


def inspect_csv(source, encoding="utf-8-sig", delimiter=",", max_values=0):
    if max_values is not None and max_values < 0:
        raise ValueError("max-values cannot be negative")
    with Path(source).open(encoding=encoding, newline="") as stream:
        return inspect_rows(csv.reader(stream, delimiter=delimiter, strict=True), encoding, delimiter, max_values)


def inspect_rows(reader, encoding, delimiter, max_values):
    header = next(reader, None)
    if not header or len(header) != len(set(header)) or any(not name.strip() for name in header):
        raise ValueError("CSV requires nonempty unique column names")
    show_values = max_values != 0
    counts = {name: Counter() for name in header}
    size = 0
    for line, row in enumerate(reader, 2):
        if len(row) != len(header):
            raise ValueError(f"wrong number of fields at row {line}")
        size += 1
        if show_values:
            for name, value in zip(header, row):
                counts[name][value] += 1
    shown = {name: dict(islice(values.items(), max_values)) for name, values in counts.items()}
    return {"row_count": size, "columns": shown,
            "column_summaries": {name: {
                "distinct_values": len(values) if show_values else None,
                "returned_values": len(shown[name]),
                "truncated": len(shown[name]) < len(values) if show_values else bool(size),
            } for name, values in counts.items()},
            "encoding": encoding, "delimiter": delimiter}


def validate(source, mapping):
    return adapt_csv(Path(source), mapping)


def compare_mappings(source, previous_path, current_path):
    changes = []
    rows = None
    status = "invalid_previous_mapping"
    try:
        previous = mapping_rules(read_source(previous_path))
        status = "invalid_current_mapping"
        mapping = read_source(current_path)
        current = mapping_rules(mapping)
        changes = [key for key in current if current[key] != previous[key]]
        status = "invalid_source"
        receipt = validate(source, mapping)
        rows = {"input": receipt["input_record_count"], "selected": receipt["record_count"],
                "excluded": receipt["excluded_record_count"]}
        status = "changed" if changes else "same_rules"
        if status == "same_rules" and rows["input"] and not rows["selected"]:
            status = "no_selected_rows"
    except (OSError, ValueError, csv.Error):
        # Comparison output is safe to share without paths, labels or cell values.
        pass
    result = {"status": status, "changes": changes}
    if rows is not None:
        result["rows"] = rows
    print(json.dumps(result))
    return 0 if status == "same_rules" else 2


def make_mapping(args):
    statuses = {}
    for attribute, meaning in (("passed", "pass"), ("failed", "fail"), ("missing", "")):
        for raw in getattr(args, attribute) or []:
            if raw in statuses:
                raise ValueError("each raw status must be assigned exactly once")
            statuses[raw] = meaning
    if args.blank_is_missing:
        if "" in statuses:
            raise ValueError("blank status already assigned")
        statuses[""] = ""
    groups = args.groups
    if len(groups) != len(set(groups)):
        raise ValueError("groups must be unique")
    where = {}
    for term in args.where:
        column, separator, value = term.partition("=")
        if not separator or not column:
            raise ValueError("--where requires COLUMN=VALUE; repeat for allowed values")
        where.setdefault(column, []).append(value)
    mapping = {"columns": {"id": args.id, "region": args.group, "status": args.status},
               "regions": {group: {"ko": group, "en": group, "code": f"r{index}"}
                           for index, group in enumerate(groups, 1)},
               "statuses": statuses, "encoding": args.encoding, "delimiter": args.delimiter}
    if where:
        mapping["where"] = where
    return mapping


def main(argv=None):
    parser = argparse.ArgumentParser(description="Inspect CSV, explicitly map its meaning, then reuse the mapping on a new file. No source edits.")
    sub = parser.add_subparsers(dest="action", required=True)
    for action in ("inspect", "create", "prepare"):
        command = sub.add_parser(action)
        command.add_argument("source", type=Path)
        command.add_argument("--encoding", choices=("utf-8-sig", "utf-8", "cp949"), default="utf-8-sig")
        command.add_argument("--delimiter", choices=(",", "\t", ";"), default=",")
        if action == "inspect":
            command.add_argument("--mapping", type=Path, help="validate this CSV using saved rules (mapping encoding/delimiter take precedence)")
            command.add_argument("--previous-mapping", type=Path,
                                 help="compare previous rules with --mapping and validate this CSV; show change categories and row counts")
            preview = command.add_mutually_exclusive_group()
            preview.add_argument("--max-values", type=int, help="show up to N raw values per column (default: no cell values)")
            preview.add_argument("--all-values", action="store_true", help="explicitly print every distinct value; can produce large output")
        else:
            if action == "prepare":
                command.add_argument("--report", required=True, type=Path)
                command.add_argument("--lang", choices=("ko", "en"), default="ko")
            for name in ("id", "group", "status"):
                command.add_argument("--" + name, required=True)
            command.add_argument("--pass", dest="passed", action="append", default=[])
            command.add_argument("--fail", dest="failed", action="append", default=[])
            command.add_argument("--missing", action="append", default=[])
            command.add_argument("--blank-is-missing", action="store_true")
            command.add_argument("--groups", nargs="+", required=True, help="all groups to report, including groups with zero selected rows")
            command.add_argument("--where", action="append", default=[], help="COLUMN=VALUE; AND between columns, OR within one column")
            command.add_argument("--output", required=True, type=Path, help="new mapping JSON; existing files are never replaced")
    args = parser.parse_args(argv)
    if args.action == "inspect" and args.previous_mapping is not None:
        if args.mapping is None:
            parser.error("--previous-mapping requires --mapping")
        if args.max_values is not None or args.all_values:
            parser.error("--previous-mapping cannot be combined with value previews")
        return compare_mappings(args.source, args.previous_mapping, args.mapping)
    try:
        if args.action == "inspect" and args.max_values is not None and args.max_values < 1:
            raise ValueError("max-values must be positive")
        mapping = None
        if args.action in ("create", "prepare"):
            mapping = make_mapping(args)
        elif args.mapping:
            mapping = read_source(args.mapping)
        # A supplied null mapping must validate as invalid, not request discovery.
        if args.action == "inspect" and args.mapping is None:
            result = inspect_csv(args.source, args.encoding, args.delimiter,
                                 None if args.all_values else args.max_values or 0)
        else:
            receipt = validate(args.source, mapping)
            result = {"validation": receipt, "mapping": mapping,
                      "next": "Use report_check.py table with --mapping and this CSV. Reconfirm column meanings and scope before reusing rules."}
            if args.action in ("create", "prepare"):
                # Validation finishes before publishing one new named JSON file.
                args.output.parent.mkdir(parents=True, exist_ok=True)
                with args.output.open("x", encoding="utf-8", newline="\n") as stream:
                    stream.write(json.dumps(mapping, ensure_ascii=False, indent=2) + "\n")
                result["mapping_path"] = str(args.output)
                if args.action == "prepare":
                    import report_check
                    return report_check.main(['table', str(args.source), str(args.report),
                        '--mapping', str(args.output), '--lang', args.lang, '--format', 'summary'])
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, UnicodeError, csv.Error) as error:
        print(f"CSV setup: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    raise SystemExit(main())
