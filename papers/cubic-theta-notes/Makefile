export SOURCE_DATE_EPOCH = 1767225600
export FORCE_SOURCE_DATE = 1
SHELL := /bin/bash
.PHONY: all check manuscript update verify visual update-visual
all: check
check: verify manuscript visual
verify:
	cd verification && sha256sum -c SHA256SUMS -c partitions.sha256
	uv run --no-project --with sympy==1.14.0 --with mpmath==1.3.0 python3 verification/run_bundle.py --check
	uv run --no-project python3 verification/partitions.py --check
manuscript:
	nix develop .\#manuscript --command python3 verification/build.py
update: update-visual
	nix develop .\#manuscript --command python3 verification/build.py --update
visual:
	nix develop 'path:.#manuscript-pdf' --command python3 verification/visual.py
update-visual:
	nix develop 'path:.#manuscript-pdf' --command python3 verification/visual.py --update
