export SOURCE_DATE_EPOCH = 1767225600
export FORCE_SOURCE_DATE = 1
SHELL := /bin/bash
.PHONY: check update typeset render verify

check update: verify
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

verify:
	@set -eo pipefail; cd verification; sha256sum -c SHA256SUMS; \
	strip_version() { sed -E '1s/^Python [0-9]+[.][0-9]+[.][0-9]+ /Python /'; }; \
	python3 -I -B E-replay.py | strip_version | cmp - <(strip_version < E-evidence.txt)

render:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	for pass in 1 2 3; do \
	 pdflatex -halt-on-error -interaction=nonstopmode -file-line-error \
	  -output-directory="$$tmp" visual_proof/five.tex >"$$tmp/run.log" || \
	    { tail -n 12 "$$tmp/run.log"; exit 1; }; \
	done; \
	if grep -m 8 -E 'Overfull|Underfull|LaTeX Warning:|Package .* Warning:|Missing character:' "$$tmp/five.log"; then exit 1; fi; \
	test "$$(pdfinfo "$$tmp/five.pdf" | awk '/^Pages:/ {print $$2}')" = 9; \
	mkdir "$$tmp/pages"; pdftoppm -r 180 -png "$$tmp/five.pdf" "$$tmp/pages/page"; \
	if test "$(ACTION)" = update; then \
	 mkdir -p visual_proof/pages; cp "$$tmp/five.pdf" visual_proof/; \
	 cp "$$tmp/pages/"*.png visual_proof/pages/; \
	fi; \
	cmp "$$tmp/five.pdf" visual_proof/five.pdf; \
	diff -qr "$$tmp/pages" visual_proof/pages
