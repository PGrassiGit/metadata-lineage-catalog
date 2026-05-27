from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ColumnProfile:
    name: str
    non_null_count: int
    null_count: int
    distinct_count: int


@dataclass(frozen=True)
class DatasetProfile:
    dataset: str
    row_count: int
    columns: list[ColumnProfile]


def profile_csv(path: Path) -> DatasetProfile:
    with path.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    columns = []
    fieldnames = rows[0].keys() if rows else []
    for field in fieldnames:
        values = [row.get(field, "") for row in rows]
        non_null_values = [value for value in values if value != ""]
        columns.append(
            ColumnProfile(
                name=field,
                non_null_count=len(non_null_values),
                null_count=len(values) - len(non_null_values),
                distinct_count=len(set(non_null_values)),
            )
        )

    return DatasetProfile(dataset=path.stem, row_count=len(rows), columns=columns)


def profile_directory(directory: Path) -> list[DatasetProfile]:
    return [profile_csv(path) for path in sorted(directory.glob("*.csv"))]
