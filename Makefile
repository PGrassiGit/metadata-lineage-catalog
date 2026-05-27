.PHONY: test build

test:
	python -m pytest

build:
	python -m metadata_lineage_catalog.cli --sql examples/sql --data examples/data --output catalog
