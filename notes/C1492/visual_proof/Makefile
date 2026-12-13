export SOURCE_DATE_EPOCH = 1767225600
export FORCE_SOURCE_DATE = 1
SHELL := /bin/bash
.PHONY: check update typeset

check update:
	nix develop 'path:../../../papers/phasor-moments#manuscript-pdf' --command $(MAKE) typeset ACTION=$@

typeset:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	for pass in 1 2 3; do \
	  pdflatex -halt-on-error -interaction=nonstopmode -file-line-error \
	    -output-directory="$$tmp" signs.tex >"$$tmp/build.log" || \
	    { tail -n 12 "$$tmp/build.log"; exit 1; }; \
	done; \
	if grep -m 10 -E 'Overfull|Underfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/signs.log"; then exit 1; fi; \
	pdfinfo "$$tmp/signs.pdf" | grep -E '^(Title|Author|Pages):'; \
	test "$$(pdfinfo "$$tmp/signs.pdf" | awk '/^Pages:/ {print $$2}')" = 8; \
	mkdir "$$tmp/pages"; pdftoppm -r 180 -png "$$tmp/signs.pdf" "$$tmp/pages/page"; \
	if test "$(ACTION)" = update; then \
	 mkdir -p pages; cp "$$tmp/signs.pdf" signs.pdf; \
	 cp "$$tmp/pages/"*.png pages/; \
	fi; \
	cmp "$$tmp/signs.pdf" signs.pdf; \
	diff -qr "$$tmp/pages" pages
