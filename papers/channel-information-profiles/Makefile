SHELL := /bin/bash
.PHONY: pdf check
export SOURCE_DATE_EPOCH := 1797379200
export FORCE_SOURCE_DATE := 1
pdf check:
	@set -eu; out=$$(mktemp -d); trap 'rm -rf "$$out"' EXIT; \
	cp main.tex finite.tex rank.tex "$$out"/; \
	(cd "$$out" && latexmk -norc -pdf -interaction=nonstopmode -halt-on-error main.tex); \
	if grep -En 'Warning:|Overfull|Missing character|^!' "$$out/main.log" | head -10 | grep .; then exit 1; fi; \
	if [ "$@" = pdf ]; then cp "$$out/main.pdf" .; \
	else cmp "$$out/main.pdf" main.pdf; fi; \
	sha256sum main.pdf

.PHONY: guide check-guide
check: check-guide
guide check-guide:
	@set -eu; out=$$(mktemp -d); trap 'rm -rf "$$out"' EXIT; \
	cp visual_proof/guide.tex "$$out"/; \
	(cd "$$out" && latexmk -norc -pdf -interaction=nonstopmode -halt-on-error guide.tex && \
	mkdir pages && pdftoppm -png -r 180 guide.pdf pages/page); \
	if grep -En 'Warning:|Overfull|Missing character|^!' "$$out/guide.log" | head -10 | grep .; then exit 1; fi; \
	test "$$(pdfinfo "$$out/guide.pdf" | awk '/^Pages:/{print $$2}')" = 8; \
	if [ "$@" = guide ]; then mkdir -p visual_proof/pages; cp "$$out/guide.pdf" visual_proof/; \
	cp "$$out"/pages/*.png visual_proof/pages/; fi; \
	cmp "$$out/guide.pdf" visual_proof/guide.pdf; diff -qr "$$out/pages" visual_proof/pages
