from __future__ import annotations

import json
from pathlib import Path

from metadata_lineage_catalog.profiler import DatasetProfile
from metadata_lineage_catalog.sql_parser import SqlLineage


def render_catalog(profiles: list[DatasetProfile], lineage: list[SqlLineage]) -> str:
    lines = ["# Metadata Catalog", ""]
    lines.extend(["## Datasets", ""])
    for profile in profiles:
        lines.extend([f"### {profile.dataset}", "", f"- rows: {profile.row_count}", ""])
        for column in profile.columns:
            lines.append(
                f"- {column.name}: non_null={column.non_null_count}, null={column.null_count}, distinct={column.distinct_count}"
            )
        lines.append("")

    lines.extend(["## SQL Lineage", ""])
    for item in lineage:
        output = item.output_table or "unknown"
        inputs = ", ".join(item.input_tables) if item.input_tables else "none"
        lines.extend([f"- {item.file_name}: {inputs} -> {output}"])

    return "\n".join(lines).rstrip() + "\n"


def write_catalog(profiles: list[DatasetProfile], lineage: list[SqlLineage], output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "catalog.md"
    output_path.write_text(render_catalog(profiles, lineage), encoding="utf-8")
    lineage_path = output_dir / "lineage.json"
    lineage_path.write_text(
        json.dumps(
            [
                {
                    "file_name": item.file_name,
                    "output_table": item.output_table,
                    "input_tables": item.input_tables,
                }
                for item in lineage
            ],
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    return output_path
