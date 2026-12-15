export SOURCE_DATE_EPOCH = 1797249600
export FORCE_SOURCE_DATE = 1
export TZ := UTC
SHELL := /bin/bash
.PHONY: check update typeset

check update:
	nix develop 'path:.#manuscript-pdf' --command $(MAKE) typeset ACTION=$@

typeset:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	for pass in 1 2 3; do \
	  pdflatex -halt-on-error -interaction=nonstopmode -file-line-error \
	    -output-directory="$$tmp" strand_deletion_images.tex >"$$tmp/build.log" || \
	    { tail -n 12 "$$tmp/build.log"; exit 1; }; \
	done; \
	if grep -m 10 -E 'Overfull|Underfull|Warning|Missing character' "$$tmp/strand_deletion_images.log"; then exit 1; fi; \
	pdfinfo "$$tmp/strand_deletion_images.pdf" | grep -E '^(Title|Author|Pages):'; \
	if test "$(ACTION)" = update; then cp "$$tmp/strand_deletion_images.pdf" strand_deletion_images.pdf; \
	else cmp "$$tmp/strand_deletion_images.pdf" strand_deletion_images.pdf; fi
