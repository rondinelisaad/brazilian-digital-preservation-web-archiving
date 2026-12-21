"""Independently verify historical authority registry completeness."""

import csv
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
DECISIONS = ROOT / "audit/private/decisions"
SOURCES = DECISIONS / "sources"
REGISTRY = DECISIONS / "authority_registry.csv"

csv.field_size_limit(100_000_000)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_positional(path):
    with path.open(
        encoding="utf-8-sig",
        newline=""
    ) as handle:

        reader = csv.reader(
            handle,
            delimiter=";",
            strict=True
        )

        headers = next(reader)

        rows = []

        for row in reader:
            if not row:
                continue

            require(
                len(row) == len(headers),
                f"{path}: inconsistent row width"
            )

            rows.append(row)

    return headers, rows


def expected_names(headers):
    reserved = set(headers)
    names = []

    for position, header in enumerate(headers, 1):

        if headers.count(header) == 1:
            name = header

        else:
            base = f"{header}__col{position:02d}"
            name = base
            suffix = 1

            while name in reserved or name in names:
                name = f"{base}__{suffix}"
                suffix += 1

        names.append(name)

    require(
        len(names) == len(set(names)),
        "Derived header collision"
    )

    return names


def verify_registry(sources, registry):

    registry_headers, registry_rows = read_positional(registry)

    require(
        registry_headers ==
        ["fonte", "registro", "decisao", "original"],
        "Unexpected registry schema"
    )

    indexed = {}

    for values in registry_rows:

        row = dict(zip(registry_headers, values))
        key = (row["fonte"], int(row["registro"]))

        require(
            key not in indexed,
            f"Duplicate registry record: {key}"
        )

        indexed[key] = row

    expected_keys = set()
    stats = Counter()

    for path in sorted(sources.glob("*.csv")):

        if (
            "autoridade" not in path.name
            and "periodicos" not in path.name
        ):
            continue

        headers, rows = read_positional(path)
        names = expected_names(headers)

        duplicate_headers = len(headers) != len(set(headers))

        stats["SOURCE_FILES"] += 1

        if duplicate_headers:
            stats["SOURCES_WITH_DUPLICATE_HEADERS"] += 1

        for number, values in enumerate(rows, 1):

            key = (path.name, number)
            expected_keys.add(key)

            require(
                key in indexed,
                f"Missing registry record: {key}"
            )

            record = indexed[key]
            actual = json.loads(record["original"])

            require(
                isinstance(actual, dict),
                f"Invalid JSON object: {key}"
            )

            require(
                set(actual) == set(names),
                f"Missing or unexpected fields: {key}"
            )

            require(
                len(actual) == len(headers),
                f"Field count mismatch: {key}"
            )

            for position, name in enumerate(names):

                require(
                    actual[name] == values[position],
                    f"Source value mismatch: {key}, "
                    f"column {position + 1}"
                )

                stats["FIELDS_VERIFIED"] += 1

            require(
                record["decisao"] == actual.get("decisao", ""),
                f"Decision mismatch: {key}"
            )

            stats["RECORDS_VERIFIED"] += 1

            if duplicate_headers:
                stats["DUPLICATE_HEADER_RECORDS_VERIFIED"] += 1

        print(
            "PASS authority source",
            path.name,
            f"rows={len(rows)}",
            f"columns={len(headers)}"
        )

    require(
        set(indexed) == expected_keys,
        "Unexpected or missing registry records"
    )

    stats["REGISTRY_RECORDS"] = len(indexed)

    return dict(stats)


if __name__ == "__main__":

    result = verify_registry(SOURCES, REGISTRY)

    print(json.dumps(
        result,
        ensure_ascii=False,
        indent=2
    ))

    print("AUTHORITY_REGISTRY_STATUS=PASSED")
