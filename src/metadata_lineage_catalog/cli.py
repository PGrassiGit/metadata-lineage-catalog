from __future__ import annotations

import argparse
from pathlib import Path

from metadata_lineage_catalog.catalog import write_catalog
from metadata_lineage_catalog.profiler import profile_directory
from metadata_lineage_catalog.sql_parser import parse_sql_directory


def run(sql_dir: Path, data_dir: Path, output_dir: Path) -> Path:
    profiles = profile_directory(data_dir)
    lineage = parse_sql_directory(sql_dir)
    return write_catalog(profiles, lineage, output_dir)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a local metadata and lineage catalog")
    parser.add_argument("--sql", default="examples/sql")
    parser.add_argument("--data", default="examples/data")
    parser.add_argument("--output", default="catalog")
    args = parser.parse_args()

    output_path = run(Path(args.sql), Path(args.data), Path(args.output))
    print(output_path)


if __name__ == "__main__":
    main()
