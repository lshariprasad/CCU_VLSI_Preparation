.PHONY: all checks links tests reports check

all: check

check: checks
	python scripts/check_all.py

checks:
	python scripts/validate_repository.py
	python scripts/check_links.py
	python -m pytest 02_SRAM_SNM/Analysis_Scripts -q

links:
	python scripts/check_links.py

tests:
	python -m pytest 02_SRAM_SNM/Analysis_Scripts -q

reports:
	python 06_Project_Reports/sources/build_reports.py
