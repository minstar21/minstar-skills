"""Convert one explicitly mapped CSV to the native bilingual report schema."""

import csv
import hashlib
import io
from pathlib import Path
import tempfile

from research_export import publish_directory


def adapt_csv(source: Path, mapping: dict, target: Path) -> dict:
    """Read source unchanged; publish two CSVs only in a new target directory.

    Matching is exact. Optional where lists select rows by AND across columns;
    excluded rows are counted, and every row must still match the header width.
    No trimming, guessing, or silently dropping selected unknown values.
    Repeated IDs must have identical selected values; rows remain in the output
    while native aggregation deduplicates them. Receipts contain counts, column
    names and a source hash, never cell contents. Target's parent must exist.
    """
    required = {"columns", "regions", "statuses"}
    if not isinstance(mapping, dict) or not required <= mapping.keys() or (
            mapping.keys() - required - {"encoding", "delimiter", "where"}):
        raise ValueError("mapping: expected columns, regions, statuses and optional encoding/delimiter/where")
    columns, regions, statuses = (mapping[key] for key in ("columns", "regions", "statuses"))
    if not isinstance(columns, dict) or columns.keys() != {"id", "region", "status"} or any(
            not isinstance(name, str) or not name.strip() for name in columns.values()) or (
            len(set(columns.values())) != 3):
        raise ValueError("columns: three unique nonempty header names are required")
    if not isinstance(regions, dict) or not regions:
        raise ValueError("regions: a nonempty mapping is required")
    codes = {}
    for index, (raw, names) in enumerate(regions.items(), 1):
        if not isinstance(raw, str) or not isinstance(names, dict) or not {"ko", "en"} <= names.keys() or (
                names.keys() - {"ko", "en", "code"}) or any(
                not isinstance(names[key], str) or not names[key].strip() for key in ("ko", "en")):
            raise ValueError("regions: each string key requires ko/en names and optional code")
        code = names.get("code", f"r{index}")
        if not isinstance(code, str) or not code or code.strip() != code or code in codes.values():
            raise ValueError("regions: codes must be unique nonempty strings without outer whitespace")
        codes[raw] = code
    if not isinstance(statuses, dict) or not statuses or any(
            not isinstance(raw, str) or value not in ("pass", "fail", "") for raw, value in statuses.items()):
        raise ValueError("statuses: map string values explicitly to pass, fail or empty")
    encoding, delimiter = mapping.get("encoding", "utf-8-sig"), mapping.get("delimiter", ",")
    if encoding not in ("utf-8-sig", "utf-8", "cp949") or delimiter not in (",", "\t", ";"):
        raise ValueError("unsupported encoding or delimiter")
    where = mapping.get("where", {})
    if not isinstance(where, dict) or any(
            not isinstance(name, str) or not name.strip() or not isinstance(values, list) or
            not values or any(not isinstance(value, str) for value in values)
            for name, values in where.items()):
        raise ValueError("where: expected column names mapped to nonempty string lists")
    source, target = Path(source), Path(target)
    if target.exists() or target.is_symlink() or not target.parent.is_dir():
        raise ValueError("target must be new and its parent must already exist")
    raw_bytes = source.read_bytes()
    records, seen, input_count = [], {}, 0
    try:
        reader = csv.reader(io.StringIO(raw_bytes.decode(encoding), newline=""),
                            delimiter=delimiter, strict=True)
        header = next(reader, None)
        if not header or len(header) != len(set(header)) or any(not name.strip() for name in header):
            raise ValueError("source: missing or duplicate headers")
        if any(name not in header for name in columns.values()):
            raise ValueError("source: a mapped header is missing")
        if any(name not in header for name in where):
            raise ValueError("source: a filter header is missing")
        indices = [header.index(columns[key]) for key in ("id", "region", "status")]
        filters = [(header.index(name), values) for name, values in where.items()]
        for line, row in enumerate(reader, 2):
            if len(row) != len(header):
                raise ValueError(f"source: wrong number of fields at row {line}")
            input_count += 1
            if any(row[index] not in values for index, values in filters):
                continue
            identity, region, status = (row[index] for index in indices)
            if not identity.strip():
                raise ValueError(f"source: blank ID at row {line}")
            if region not in codes or status not in statuses:
                raise ValueError(f"source: unmapped region or status at row {line}")
            if seen.setdefault(identity, (region, status)) != (region, status):
                raise ValueError(f"source: conflicting ID at row {line}")
            records.append((identity, codes[region], statuses[status]))
    except (UnicodeError, csv.Error) as error:
        raise ValueError("source: cannot decode or parse CSV with the selected settings") from error
    receipt = {"input_record_count": input_count, "record_count": len(records),
               "excluded_record_count": input_count - len(records), "unique_ids": len(seen),
               "where_columns": list(where),
               "ignored_columns": [name for name in header if name not in columns.values() and name not in where],
               "source_sha256": hashlib.sha256(raw_bytes).hexdigest(),
               "encoding": encoding, "delimiter": delimiter}
    # Reuse the issuer's no-replace publication guard on supported platforms.
    with tempfile.TemporaryDirectory(prefix=".report-mapping-", dir=target.parent) as temporary:
        stage = Path(temporary) / "data"
        stage.mkdir()
        tables = (("regions.csv", ("region_code", "name_ko", "name_en"),
                   [(codes[raw], names["ko"], names["en"]) for raw, names in regions.items()]),
                  ("inspections.csv", ("inspection_id", "region_code", "status"), records))
        for name, fields, rows in tables:
            with (stage / name).open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream, lineterminator="\n")
                writer.writerow(fields)
                writer.writerows(rows)
        if target.exists() or target.is_symlink():
            raise ValueError("target already exists")
        publish_directory(stage, target)
    return receipt
