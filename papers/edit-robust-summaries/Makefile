export SOURCE_DATE_EPOCH = 1767225600
export FORCE_SOURCE_DATE = 1
SHELL := /bin/bash
.PHONY: check update typeset guide

check update:
	nix develop 'path:.#manuscript-pdf' --command $(MAKE) typeset guide ACTION=$@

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

guide:
	@set -eu; cd visual_proof; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	for pass in 1 2; do \
	  pdflatex -halt-on-error -interaction=nonstopmode -file-line-error -output-directory="$$tmp" grid-guide.tex >"$$tmp/build.log" || { tail -n 12 "$$tmp/build.log"; exit 1; }; \
	done; \
	if grep -m 10 -E 'Overfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/grid-guide.log"; then exit 1; fi; \
	pdfinfo "$$tmp/grid-guide.pdf" | grep -E '^(Title|Author|Pages|Page size):'; \
	mkdir "$$tmp/pages"; pdftoppm -png -r 180 "$$tmp/grid-guide.pdf" "$$tmp/pages/page"; \
	test "$$(ls "$$tmp/pages" | wc -l)" = 9; \
	if test "$(ACTION)" = update; then cp "$$tmp/grid-guide.pdf" .; mkdir -p pages; cp "$$tmp"/pages/*.png pages/; fi; \
	cmp "$$tmp/grid-guide.pdf" grid-guide.pdf; diff -qr "$$tmp/pages" pages
