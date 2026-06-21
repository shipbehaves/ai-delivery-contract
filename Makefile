.PHONY: test gate eval repro help
PY=PYTHONPATH=src python3

help:           ## list targets
	@grep -E '^[a-z]+:.*##' $(MAKEFILE_LIST) | sed -E 's/:.*## /\t/'

test:           ## CPU unit tests for the gate harness (free, no model/network)
	$(PY) test/test_core.py

gate:           ## governance-as-code merge gate: score the golden set vs pre-registered thresholds (incl. bias). exits non-zero on any miss.
	$(PY) gate/run.py

eval: gate       ## alias for `gate` (kept for parity with the runtime worked-example repo)

repro:          ## regenerate the gate report and assert it is byte-for-byte unchanged
	$(PY) gate/run.py --report > gate/report.txt || true
	@git diff --exit-code gate/report.txt && echo "repro OK: report byte-for-byte" || (echo "repro FAILED"; exit 1)
