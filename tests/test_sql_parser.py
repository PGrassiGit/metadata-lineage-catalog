from pathlib import Path

from metadata_lineage_catalog.sql_parser import parse_sql_lineage


def test_parse_sql_lineage_finds_output_and_inputs(tmp_path: Path) -> None:
    sql_path = tmp_path / "model.sql"
    sql_path.write_text(
        """
        create table marts.example as
        select *
        from staging.orders
        join marts.customers on orders.customer_id = customers.customer_id
        """,
        encoding="utf-8",
    )

    result = parse_sql_lineage(sql_path)

    assert result.output_table == "marts.example"
    assert result.input_tables == ["marts.customers", "staging.orders"]
