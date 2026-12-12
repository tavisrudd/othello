PDFLATEX ?= pdflatex
PANDOC ?= pandoc
SOURCE_DATE_EPOCH ?= 1797033600
export SOURCE_DATE_EPOCH
export FORCE_SOURCE_DATE := 1

.PHONY: all check
all: sunset-congruence.pdf level-guide.pdf

sunset-congruence.pdf: ../2026-12-12-congruence.md ../2026-12-12-five-edges.md ../2026-12-12-winding.md

%.pdf: %.tex Makefile
	@set -eu; build=$$(mktemp -d .build.XXXXXX); \
	trap 'rm -rf "$$build"' EXIT; \
	if [ "$*" = sunset-congruence ]; then \
		for part in general five winding; do \
			case "$$part" in general) input=congruence;; five) input=five-edges;; winding) input=winding;; esac; \
			sed '1,4d' "../2026-12-12-$$input.md" > "$$build/$$part.md"; \
			$(PANDOC) -f markdown+tex_math_single_backslash -t latex --wrap=none \
				"$$build/$$part.md" -o "$$build/$$part.tex"; \
		done; \
	fi; \
	for pass in 1 2 3; do if ! TEXINPUTS="$$build:" $(PDFLATEX) -interaction=nonstopmode -halt-on-error -output-directory="$$build" $*.tex > "$$build/run.log"; then \
		tail -n 18 "$$build/run.log"; exit 1; \
	fi; done; \
	if rg -m 8 '^(Overfull|Underfull|LaTeX Warning|Package .* Warning|LaTeX Font Warning|Missing character)' "$$build/$*.log"; then exit 1; fi; \
	mv "$$build/$@" "$@"

check: all
	test "$$(pdfinfo level-guide.pdf | awk '/^Pages:/ {print $$2}')" = 8
	pdftotext level-guide.pdf - | awk '/PRIVATE TECHNICAL DRAFT/ { n++ } END { exit n!=8 }'
	pdftotext sunset-congruence.pdf - | awk '/Private working notes/ { a=1 } /The factor at three/ { b=1 } /The rank-two endpoint/ { c=1 } /The entire discriminant action/ { d=1 } END { exit !(a*b*c*d) }'
	pdfinfo sunset-congruence.pdf | awk '/^Pages:/ {print}'
