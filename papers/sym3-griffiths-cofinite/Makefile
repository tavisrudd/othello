SOURCE := sym3_griffiths_cofinite
PDFLATEX ?= pdflatex

.PHONY: all manuscript check clean
all: manuscript

manuscript: $(SOURCE).pdf

$(SOURCE).pdf: $(SOURCE).tex
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error $(SOURCE).tex
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error $(SOURCE).tex

check:
	bash verification/replay.sh

clean:
	rm -f $(SOURCE).aux $(SOURCE).log $(SOURCE).out
