# Short commands for everyday jobs. Type them in the venueready_v1.0 folder.
# They use the shared environment when it exists, and plain "python" on GitHub.
PYTHON := $(or $(wildcard ../.venv/bin/python),python)

.PHONY: setup check report test run eval

setup:
	./scripts/setup.sh

check:
	$(PYTHON) scripts/check_setup.py

report:
	$(PYTHON) scripts/new_report.py

test:
	$(PYTHON) -m pytest

run:
	$(PYTHON) -m streamlit run src/venueready/app.py

eval:
	$(PYTHON) scripts/run_evals.py
