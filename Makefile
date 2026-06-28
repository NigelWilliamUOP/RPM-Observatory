.PHONY: install validate validate-candidates scan build-data export-network build-site test clean

install:
	python -m pip install --upgrade pip
	pip install -r requirements.txt

validate:
	PYTHONPATH=src python -m rpm_observatory.cli validate

validate-candidates:
	PYTHONPATH=src python -m rpm_observatory.cli validate-candidates

scan:
	PYTHONPATH=src python -m rpm_observatory.cli scan

build-data:
	PYTHONPATH=src python -m rpm_observatory.cli build-data

export-network:
	PYTHONPATH=src python -m rpm_observatory.cli export-network

build-site:
	PYTHONPATH=src python -m rpm_observatory.cli build-site

test:
	pytest

clean:
	rm -rf public build .pytest_cache
