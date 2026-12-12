PDFLATEX ?= pdflatex
SOURCE_DATE_EPOCH ?= 1797033600
export SOURCE_DATE_EPOCH
export FORCE_SOURCE_DATE := 1

.PHONY: all check
all: sunset-monodromy.pdf

%.pdf: %.tex Makefile
	@set -eu; build=$$(mktemp -d .build.XXXXXX); \
	trap 'rm -rf "$$build"' EXIT; \
	for pass in 1 2 3; do if ! $(PDFLATEX) -interaction=nonstopmode -halt-on-error -output-directory="$$build" $< > "$$build/run.log"; then \
		tail -n 18 "$$build/run.log"; exit 1; \
	fi; done; \
	if rg -m 8 '^(Overfull|Underfull|LaTeX Warning|Package .* Warning|LaTeX Font Warning|Missing character)' "$$build/$*.log"; then exit 1; fi; \
	mv "$$build/$@" "$@"

check: all
	pdftotext sunset-monodromy.pdf - | awk '/Private working notes/ { draft=1 } END { exit !draft }'
	pdfinfo sunset-monodromy.pdf | awk '/^Pages:/ {print}'
