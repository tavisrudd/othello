export SOURCE_DATE_EPOCH = 1797120000
export FORCE_SOURCE_DATE = 1
SHELL := /bin/bash
.PHONY: check update typeset

check update:
	nix develop 'path:../../../papers/phasor-moments#manuscript-pdf' --command $(MAKE) typeset ACTION=$@

typeset:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	for pass in 1 2 3; do \
	  pdflatex -halt-on-error -interaction=nonstopmode -file-line-error \
	    -output-directory="$$tmp" tokens.tex >"$$tmp/build.log" || \
	    { tail -n 12 "$$tmp/build.log"; exit 1; }; \
	done; \
	if grep -m 10 -E 'Overfull|Underfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/tokens.log"; then exit 1; fi; \
	pdfinfo "$$tmp/tokens.pdf" | grep -E '^(Title|Author|Pages):'; \
	test "$$(pdfinfo "$$tmp/tokens.pdf" | awk '/^Pages:/ {print $$2}')" = 6; \
	mkdir "$$tmp/pages"; pdftoppm -r 180 -png "$$tmp/tokens.pdf" "$$tmp/pages/page"; \
	for i in {1..6}; do mv "$$tmp/pages/page-$$i.png" "$$tmp/pages/page-0$$i.png"; done; \
	if test "$(ACTION)" = update; then \
	 mkdir -p pages; cp "$$tmp/tokens.pdf" tokens.pdf; \
	 cp "$$tmp/pages/"*.png pages/; \
	fi; \
	cmp "$$tmp/tokens.pdf" tokens.pdf; \
	diff -qr "$$tmp/pages" pages
