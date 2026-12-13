export SOURCE_DATE_EPOCH = 1797120000
export FORCE_SOURCE_DATE = 1
SHELL := /bin/bash
.PHONY: check update typeset

check update:
	nix develop 'path:../../../../papers/phasor-moments#manuscript-pdf' --command $(MAKE) typeset ACTION=$@

typeset:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	for pass in 1 2 3; do \
	  pdflatex -halt-on-error -interaction=nonstopmode -file-line-error \
	    -output-directory="$$tmp" finite.tex >"$$tmp/build.log" || \
	    { tail -n 12 "$$tmp/build.log"; exit 1; }; \
	done; \
	if grep -m 10 -E 'Overfull|Underfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/finite.log"; then exit 1; fi; \
	pdfinfo "$$tmp/finite.pdf" | grep -E '^(Title|Author|Pages):'; \
	test "$$(pdfinfo "$$tmp/finite.pdf" | awk '/^Pages:/ {print $$2}')" = 7; \
	mkdir "$$tmp/pages"; pdftoppm -r 180 -png "$$tmp/finite.pdf" "$$tmp/pages/page"; \
	if test "$(ACTION)" = update; then \
	 mkdir -p pages; cp "$$tmp/finite.pdf" finite.pdf; \
	 cp "$$tmp/pages/"*.png pages/; \
	fi; \
	cmp "$$tmp/finite.pdf" finite.pdf; \
	diff -qr "$$tmp/pages" pages
