from pathlib import Path

from metadata_lineage_catalog.cli import run


def test_cli_run_writes_catalog(tmp_path: Path) -> None:
    output_path = run(Path("examples/sql"), Path("examples/data"), tmp_path)

    content = output_path.read_text(encoding="utf-8")
    assert "Metadata Catalog" in content
    assert "customers" in content
    assert "raw.invoices -> staging.stg_invoices" in content
