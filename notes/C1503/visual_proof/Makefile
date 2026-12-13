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
	    -output-directory="$$tmp" width.tex >"$$tmp/build.log" || \
	    { tail -n 12 "$$tmp/build.log"; exit 1; }; \
	done; \
	if grep -m 10 -E 'Overfull|Underfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/width.log"; then exit 1; fi; \
	pdfinfo "$$tmp/width.pdf" | grep -E '^(Title|Author|Pages):'; \
	test "$$(pdfinfo "$$tmp/width.pdf" | awk '/^Pages:/ {print $$2}')" = 10; \
	mkdir "$$tmp/pages"; pdftoppm -r 180 -png "$$tmp/width.pdf" "$$tmp/pages/page"; \
	if test "$(ACTION)" = update; then \
	 mkdir -p pages; cp "$$tmp/width.pdf" width.pdf; \
	 cp "$$tmp/pages/"*.png pages/; \
	fi; \
	cmp "$$tmp/width.pdf" width.pdf; \
	diff -qr "$$tmp/pages" pages
