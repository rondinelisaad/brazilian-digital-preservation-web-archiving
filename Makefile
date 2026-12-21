PYTHON ?= python3
.PHONY: reproduce verify test validate-private
reproduce:
	$(PYTHON) -W error::FutureWarning scripts/reproduce_parameterized.py
verify:
	$(PYTHON) tests/verify_regression.py
test:
	$(PYTHON) -m unittest discover -s tests -p 'test_*synthetic.py' -v
validate-private:
	PYTHON=$(PYTHON) bash scripts/validate_private.sh
	$(PYTHON) scripts/verify_lineage.py
	$(PYTHON) scripts/recover_search_protocol.py results/generated/universo_rastreavel.csv
	$(PYTHON) scripts/recover_decisions.py
	$(PYTHON) scripts/verify_authority_registry.py
	$(MAKE) test PYTHON=$(PYTHON)
