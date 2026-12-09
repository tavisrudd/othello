SOURCE := sym5_griffiths_level3
PDFLATEX ?= pdflatex

.PHONY: all manuscript check clean
all: manuscript

manuscript: $(SOURCE).pdf

$(SOURCE).pdf: $(SOURCE).tex
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error $(SOURCE).tex
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error $(SOURCE).tex

check:
	bash verification/replay.sh
	python3 verification/check-claims.py

clean:
	rm -f $(SOURCE).aux $(SOURCE).log $(SOURCE).out
