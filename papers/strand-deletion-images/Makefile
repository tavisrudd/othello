PAPER := strand_deletion_images
SOURCES := $(PAPER).tex integral.tex layers.tex recognition.tex steps.tex rank-one.tex disclosure.tex references.tex
export SOURCE_DATE_EPOCH := 1797249600
export FORCE_SOURCE_DATE := 1
export TZ := UTC
BUILD := latexmk -pdf -interaction=nonstopmode -halt-on-error $(PAPER).tex

.PHONY: all check
all: $(PAPER).pdf

$(PAPER).pdf: $(SOURCES)
	$(BUILD)

check:
	@set -eu; work=$$(mktemp -d); trap 'rm -rf "$$work"' EXIT; \
	cp $(SOURCES) "$$work/"; \
	(cd "$$work" && $(BUILD)); \
	if grep -En 'Warning|Overfull|Underfull|Missing character' "$$work/$(PAPER).log"; then exit 1; fi; \
	cmp $(PAPER).pdf "$$work/$(PAPER).pdf"
