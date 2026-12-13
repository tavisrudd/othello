export SOURCE_DATE_EPOCH = 1797206400
export FORCE_SOURCE_DATE = 1
SHELL := /bin/bash
.PHONY: check update typeset

check update:
	@set -eu; pin=$$(mktemp -d); trap 'rm -rf "$$pin"' EXIT; \
	cp ../../../../papers/flake.nix ../../../../papers/flake.lock "$$pin"; \
	nix develop "path:$$pin#manuscript-pdf" --command $(MAKE) typeset ACTION=$@

typeset:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	for pass in 1 2 3; do \
	  pdflatex -halt-on-error -interaction=nonstopmode -file-line-error \
	    -output-directory="$$tmp" simulation.tex >"$$tmp/build.log" || \
	    { tail -n 12 "$$tmp/build.log"; exit 1; }; \
	done; \
	if grep -m 10 -E 'Overfull|Underfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/simulation.log"; then exit 1; fi; \
	pdfinfo "$$tmp/simulation.pdf" | grep -E '^(Title|Author|Pages):'; \
	test "$$(pdfinfo "$$tmp/simulation.pdf" | awk '/^Pages:/ {print $$2}')" = 8; \
	mkdir "$$tmp/pages"; pdftoppm -r 180 -png "$$tmp/simulation.pdf" "$$tmp/pages/page"; \
	if test "$(ACTION)" = update; then \
	 mkdir -p pages; cp "$$tmp/simulation.pdf" simulation.pdf; \
	 cp "$$tmp/pages/"*.png pages/; \
	fi; \
	cmp "$$tmp/simulation.pdf" simulation.pdf; \
	diff -qr "$$tmp/pages" pages
