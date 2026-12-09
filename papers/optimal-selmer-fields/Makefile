SOURCE := optimal_selmer_fields
PDFLATEX ?= pdflatex

.PHONY: all manuscript check clean
all: manuscript

manuscript: $(SOURCE).pdf

$(SOURCE).pdf: $(SOURCE).tex
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error $(SOURCE).tex
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error $(SOURCE).tex

check:
	bash replay.sh
	python3 check-claims.py

clean:
	rm -f $(SOURCE).aux $(SOURCE).log $(SOURCE).out
