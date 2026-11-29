.PHONY: check test serve

check:
	python tools/check_pages.py

test:
	python -m pytest -q tests

serve:
	python -m http.server 8000
