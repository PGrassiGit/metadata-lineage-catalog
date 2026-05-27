from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class SqlLineage:
    file_name: str
    output_table: str | None
    input_tables: list[str]


CREATE_PATTERN = re.compile(r"create\s+(?:or\s+replace\s+)?(?:table|view)\s+([a-zA-Z0-9_.]+)", re.IGNORECASE)
FROM_JOIN_PATTERN = re.compile(r"\b(?:from|join)\s+([a-zA-Z0-9_.]+)", re.IGNORECASE)


def normalize_sql(sql: str) -> str:
    return re.sub(r"\s+", " ", sql.strip())


def parse_sql_lineage(path: Path) -> SqlLineage:
    sql = normalize_sql(path.read_text(encoding="utf-8"))
    output_match = CREATE_PATTERN.search(sql)
    inputs = sorted(set(FROM_JOIN_PATTERN.findall(sql)))
    return SqlLineage(
        file_name=path.name,
        output_table=output_match.group(1) if output_match else None,
        input_tables=inputs,
    )


def parse_sql_directory(directory: Path) -> list[SqlLineage]:
    return [parse_sql_lineage(path) for path in sorted(directory.glob("*.sql"))]
