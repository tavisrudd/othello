export SOURCE_DATE_EPOCH = 1767225600
export FORCE_SOURCE_DATE = 1
SHELL := /bin/bash
.PHONY: check update typeset render

check update:
	nix develop 'path:.#manuscript-pdf' --command $(MAKE) typeset render ACTION=$@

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

render:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	for pass in 1 2 3; do \
	 pdflatex -halt-on-error -interaction=nonstopmode -file-line-error \
	  -output-directory="$$tmp" visual_proof/survival.tex >"$$tmp/run.log" || \
	    { tail -n 12 "$$tmp/run.log"; exit 1; }; \
	done; \
	if grep -m 8 -E 'Overfull|Underfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/survival.log"; then exit 1; fi; \
	test "$$(pdfinfo "$$tmp/survival.pdf" | awk '/^Pages:/ {print $$2}')" = 8; \
	mkdir "$$tmp/pages"; pdftoppm -r 180 -png "$$tmp/survival.pdf" "$$tmp/pages/page"; \
	if test "$(ACTION)" = update; then \
	 mkdir -p visual_proof/pages; cp "$$tmp/survival.pdf" visual_proof/; \
	 cp "$$tmp/pages/"*.png visual_proof/pages/; \
	fi; \
	cmp "$$tmp/survival.pdf" visual_proof/survival.pdf; \
	diff -qr "$$tmp/pages" visual_proof/pages
