"""Convert one explicitly mapped CSV to the native bilingual report schema."""

import csv
import hashlib
import io
from pathlib import Path
import tempfile

from research_export import publish_directory


def mapping_rules(mapping: dict) -> dict:
    """Validate and resolve the rules used by conversion and reuse checks."""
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
    resolved_regions, codes = {}, set()
    for index, (raw, names) in enumerate(regions.items(), 1):
        if not isinstance(raw, str) or not isinstance(names, dict) or not {"ko", "en"} <= names.keys() or (
                names.keys() - {"ko", "en", "code"}) or any(
                not isinstance(names[key], str) or not names[key].strip() for key in ("ko", "en")):
            raise ValueError("regions: each string key requires ko/en names and optional code")
        code = names.get("code", f"r{index}")
        if not isinstance(code, str) or not code or code.strip() != code or code in codes:
            raise ValueError("regions: codes must be unique nonempty strings without outer whitespace")
        codes.add(code)
        resolved_regions[raw] = {**names, "code": code}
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
    return {"columns": columns, "regions": resolved_regions, "statuses": statuses,
            "encoding": encoding, "delimiter": delimiter,
            "where": {name: frozenset(values) for name, values in where.items()}}


def read_mapped_csv(source: Path, mapping: dict, *, on_selected=None):
    """Validate selected rows once and return the receipt, regions and distinct IDs."""
    rules = mapping_rules(mapping)
    columns, regions, statuses, encoding, delimiter, where = (rules[key] for key in (
        "columns", "regions", "statuses", "encoding", "delimiter", "where"))
    raw_bytes = Path(source).read_bytes()
    seen, input_count, selected_count = {}, 0, 0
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
            if region not in regions or status not in statuses:
                raise ValueError(f"source: unmapped region or status at row {line}")
            if seen.setdefault(identity, (region, status)) != (region, status):
                raise ValueError(f"source: conflicting ID at row {line}")
            selected_count += 1
            if on_selected is not None:
                on_selected((identity, regions[region]["code"], statuses[status]))
    except (UnicodeError, csv.Error) as error:
        raise ValueError("source: cannot decode or parse CSV with the selected settings") from error
    receipt = {"input_record_count": input_count, "record_count": selected_count,
               "excluded_record_count": input_count - selected_count, "unique_ids": len(seen),
               "where_columns": list(where),
               "ignored_columns": [name for name in header if name not in columns.values() and name not in where],
               "source_sha256": hashlib.sha256(raw_bytes).hexdigest(),
               "encoding": encoding, "delimiter": delimiter}
    return receipt, regions, seen, statuses


def adapt_csv(source: Path, mapping: dict, target: Path | None = None) -> dict:
    """Check exact mapped rows and optionally publish two CSVs to a new target."""
    if target is None:
        receipt, _, _, _ = read_mapped_csv(source, mapping)
        return receipt
    target = Path(target)
    if target.exists() or target.is_symlink() or not target.parent.is_dir():
        raise ValueError("target must be new and its parent must already exist")
    records = []
    receipt, regions, _, _ = read_mapped_csv(source, mapping, on_selected=records.append)
    # Reuse the issuer's no-replace publication guard on supported platforms.
    with tempfile.TemporaryDirectory(prefix=".report-mapping-", dir=target.parent) as temporary:
        stage = Path(temporary) / "data"
        stage.mkdir()
        tables = (("regions.csv", ("region_code", "name_ko", "name_en"),
                   [(names["code"], names["ko"], names["en"]) for names in regions.values()]),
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
