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
	    -output-directory="$$tmp" transversal_survival.tex >"$$tmp/build.log" || \
	    { tail -n 12 "$$tmp/build.log"; exit 1; }; \
	done; \
	if grep -m 10 -E 'Overfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/transversal_survival.log"; then exit 1; fi; \
	pdfinfo "$$tmp/transversal_survival.pdf" | grep -E '^(Title|Author|Pages):'; \
	if test "$(ACTION)" = update; then cp "$$tmp/transversal_survival.pdf" transversal_survival.pdf; \
	else cmp "$$tmp/transversal_survival.pdf" transversal_survival.pdf; fi

.PHONY: guide-update guide-check guide-build
guide-update guide-check:
	nix develop 'path:.#manuscript-pdf' --command $(MAKE) guide-build ACTION=$@

guide-build:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	cd visual_proof; mkdir "$$tmp/pages"; \
	pdflatex -halt-on-error -interaction=nonstopmode -file-line-error \
	    -output-directory="$$tmp" guide.tex >"$$tmp/build.log" || \
	    { tail -n 12 "$$tmp/build.log"; exit 1; }; \
	if grep -m 10 -E 'Overfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/guide.log"; then exit 1; fi; \
	pdftoppm -png -r 180 "$$tmp/guide.pdf" "$$tmp/pages/page"; \
	if test "$(ACTION)" = guide-update; then \
	    mkdir -p pages; cp "$$tmp/guide.pdf" guide.pdf; \
	    for page in pages/page-*.png; do test -f "$$tmp/$$page" || rm -f "$$page"; done; \
	    cp "$$tmp"/pages/*.png pages/; \
	fi; \
	cmp "$$tmp/guide.pdf" guide.pdf; diff -qr "$$tmp/pages" pages
