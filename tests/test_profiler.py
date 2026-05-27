from pathlib import Path

from metadata_lineage_catalog.profiler import profile_csv


def test_profile_csv_counts_rows_and_columns(tmp_path: Path) -> None:
    csv_path = tmp_path / "customers.csv"
    csv_path.write_text("customer_id,country\nC001,US\nC002,\n", encoding="utf-8")

    profile = profile_csv(csv_path)

    assert profile.dataset == "customers"
    assert profile.row_count == 2
    assert profile.columns[1].null_count == 1
