export SOURCE_DATE_EPOCH = 1767225600
export FORCE_SOURCE_DATE = 1
SHELL := /bin/bash
.PHONY: check update typeset verify

check update: verify
	nix develop 'path:.#manuscript-pdf' --command $(MAKE) typeset ACTION=$@

typeset:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	for pass in 1 2 3; do \
	  pdflatex -halt-on-error -interaction=nonstopmode -file-line-error \
	    -output-directory="$$tmp" main.tex >"$$tmp/build.log" || \
	    { tail -n 12 "$$tmp/build.log"; exit 1; }; \
	done; \
	if grep -m 10 -E 'Overfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/main.log"; then exit 1; fi; \
	pdfinfo "$$tmp/main.pdf" | grep -E '^(Title|Author|Pages):'; \
	if test "$(ACTION)" = update; then cp "$$tmp/main.pdf" main.pdf; \
	else cmp "$$tmp/main.pdf" main.pdf; fi

UV := uv run --no-project --with sympy==1.14.0 --with mpmath==1.3.0 --with numpy==2.3.5 --with scipy==1.16.3 python -I

verify:
	cd ../checks && sha256sum -c SHA256SUMS && \
	$(UV) exact.py --check exact.json && \
	for p in cold_derive cold_general cold_numeric; do $(UV) $$p.py | cmp - $$p.txt || exit 1; done && \
	$(UV) density5.py | cmp - ../draft/density5.dat && \
	$(UV) -W ignore numeric.py | cmp - numeric.txt
