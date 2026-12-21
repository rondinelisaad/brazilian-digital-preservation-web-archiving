"""Lossless positional handling of duplicate CSV headers."""

import csv
from collections import Counter
from pathlib import Path


def unique_headers(headers):
    """Preserve unique names and disambiguate repeated names by position."""

    counts = Counter(headers)
    reserved = set(headers)
    used = set()
    result = []

    for position, name in enumerate(headers, 1):

        if counts[name] == 1:
            candidate = name

        else:
            base = f"{name}__col{position:02d}"
            candidate = base
            suffix = 1

            while candidate in reserved or candidate in used:
                candidate = f"{base}__{suffix}"
                suffix += 1

        if candidate in used:
            raise ValueError(
                f"Unresolved CSV header collision: {candidate!r}"
            )

        result.append(candidate)
        used.add(candidate)

    return result


def read_csv(path, delimiter=";"):
    """Read CSV records without silently discarding duplicate columns."""

    path = Path(path)

    with path.open(
        encoding="utf-8-sig",
        newline=""
    ) as handle:

        reader = csv.reader(
            handle,
            delimiter=delimiter,
            strict=True
        )

        try:
            headers = next(reader)
        except StopIteration:
            return []

        names = unique_headers(headers)
        rows = []

        for values in reader:

            # Match DictReader's treatment of blank physical records.
            if not values:
                continue

            if len(values) != len(headers):
                raise ValueError(
                    f"{path}: CSV record ending at line "
                    f"{reader.line_num}: expected "
                    f"{len(headers)} fields, got {len(values)}"
                )

            rows.append(dict(zip(names, values)))

    return rows
