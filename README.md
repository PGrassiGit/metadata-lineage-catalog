# Metadata Lineage Catalog

## Problem

Data teams need to know which datasets exist, what columns look like, and what SQL models depend on each other.

This project builds a local catalog from CSV files and SQL model files.

## Data Flow

CSV files and SQL files -> profiler and parser -> Markdown catalog

## Design Choices

- The first version uses only the Python standard library.
- CSV profiling gives row, null, and distinct counts.
- SQL parsing finds common `create`, `from`, and `join` dependencies.
- The output is Markdown so it can be reviewed in GitHub.

## How To Run

```bash
python -m pip install -e ".[dev]"
python -m pytest
python -m metadata_lineage_catalog.cli --sql examples/sql --data examples/data --output catalog
```

On Windows without installing the package, set `PYTHONPATH=src` before running the CLI.

## Tests

The tests cover SQL dependency parsing, CSV profiling, and catalog generation.

## Production Notes

- A production version should use a real SQL parser before handling many dialects.
- Ownership, freshness, and table descriptions should be added with source metadata.
- Catalog output should be generated in CI when SQL or schemas change.

## Docs

- [Architecture](docs/architecture.md)
- [Sample catalog](examples/catalog/catalog.md)
- [Sample lineage JSON](examples/catalog/lineage.json)

## Portuguese

Este projeto cria um catalogo local de metadata e linhagem a partir de arquivos CSV e SQL.

Ele mostra datasets, perfis de colunas e dependencias entre modelos SQL.
