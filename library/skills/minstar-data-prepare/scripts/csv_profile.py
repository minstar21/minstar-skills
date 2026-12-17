"""Summarize CSV structure without printing records or modifying the file."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def profile(path, encoding, key=None, delimiter=","):
    with path.open(encoding=encoding, newline="") as stream:
        reader = csv.reader(stream, delimiter=delimiter, strict=True)
        header = next(reader, [])
        if not header or any(not col.strip() for col in header) or len(set(header)) != len(header):
            raise ValueError("CSV requires nonempty, unique column names")
        if key and key not in header:
            raise ValueError(f"Unknown key column: {key}")
        key_index = header.index(key) if key else None
        missing = Counter()
        seen = set()
        rows = bad_width = repeated = 0
        for row in reader:
            rows += 1
            if len(row) != len(header):
                bad_width += 1
                continue
            for name, cell in zip(header, row):
                if not cell.strip():
                    missing[name] += 1
            if key_index is not None and row[key_index].strip():
                value = row[key_index]
                if value in seen:
                    repeated += 1
                seen.add(value)
    result = {"records": rows, "wrong_width": bad_width,
              "blank_in_valid_rows": {col: missing[col] for col in header}}
    if key:
        result["repeated_nonblank_key_rows"] = repeated
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--encoding", default="utf-8-sig", help="Use cp949 for a CP949 input")
    parser.add_argument("--delimiter", default=",")
    parser.add_argument("--key", help="Count repeated keys; uses memory per distinct key")
    args = parser.parse_args()
    try:
        print(json.dumps(profile(args.file, args.encoding, args.key, args.delimiter), ensure_ascii=False))
    except (ValueError, OSError, csv.Error, LookupError, TypeError) as error:
        parser.exit(1, f"{error}\n")
