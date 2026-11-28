.PHONY: all checks links tests reports

all: checks reports

checks:
	python scripts/validate_repository.py
	python scripts/check_links.py
	python -m unittest discover -s 02_SRAM_SNM/Analysis_Scripts -p 'test_*.py' -v

links:
	python scripts/check_links.py

tests:
	python -m unittest discover -s 02_SRAM_SNM/Analysis_Scripts -p 'test_*.py' -v

reports:
	python 06_Project_Reports/sources/build_reports.py
