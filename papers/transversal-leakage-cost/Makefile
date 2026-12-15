export SOURCE_DATE_EPOCH = 1767225600
export FORCE_SOURCE_DATE = 1
SHELL := /bin/bash
.PHONY: check update typeset

check update:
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

.PHONY: guide-check guide-update guide-render
guide-check guide-update:
	nix develop 'path:.#manuscript-pdf' --command $(MAKE) guide-render ACTION=$@

guide-render:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	cd visual_proof; \
	for pass in 1 2; do \
	  pdflatex -halt-on-error -interaction=nonstopmode -file-line-error \
	    -output-directory="$$tmp" leakage.tex >"$$tmp/build.log" || \
	    { tail -n 12 "$$tmp/build.log"; exit 1; }; \
	done; \
	if grep -m 10 -E 'Overfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/leakage.log"; then exit 1; fi; \
	pdfinfo "$$tmp/leakage.pdf" | grep -E '^(Title|Author|Pages):'; \
	mkdir "$$tmp/pages"; pdftoppm -png -r 180 "$$tmp/leakage.pdf" "$$tmp/pages/page"; \
	test -f "$$tmp/pages/page-7.png" && test ! -e "$$tmp/pages/page-8.png" || exit 1; \
	if test "$(ACTION)" = guide-update; then \
	  mkdir -p pages; cp "$$tmp/leakage.pdf" leakage.pdf; cp "$$tmp"/pages/*.png pages/; \
	fi; \
	cmp "$$tmp/leakage.pdf" leakage.pdf; diff -qr "$$tmp/pages" pages
