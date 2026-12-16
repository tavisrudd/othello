# Run inside the channel-information-profiles manuscript environment.
export SOURCE_DATE_EPOCH = 1797379200
export FORCE_SOURCE_DATE = 1
dest := $(CURDIR)/proof
.PHONY: check update
check update:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	cp guide.tex "$$tmp"; cd "$$tmp"; mkdir pages; \
	for pass in 1 2; do \
	  pdflatex -halt-on-error -interaction=nonstopmode guide.tex > build.log || { tail -12 build.log; exit 1; }; \
	done; \
	if grep -m 5 -E 'Overfull|Underfull|Warning|Missing character' guide.log; then exit 1; fi; \
	pdftoppm -png -r 180 guide.pdf pages/page; \
	for i in 1 2 3 4 5; do test ! -f pages/page-0$$i.png || mv pages/page-0$$i.png pages/page-$$i.png; done; \
	test -s pages/page-5.png; test ! -e pages/page-6.png; \
	if test "$@" = update; then \
	  mkdir -p "$(dest)/pages"; cp guide.pdf "$(dest)/"; cp pages/*.png "$(dest)/pages/"; \
	fi; \
	cmp guide.pdf "$(dest)/guide.pdf"; diff -qr pages "$(dest)/pages"
