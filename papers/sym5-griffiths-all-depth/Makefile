SOURCE := sym5_griffiths_all_depth
PDFLATEX ?= pdflatex

.PHONY: all manuscript check detector-c detector-rust clean
all: manuscript

manuscript: $(SOURCE).pdf

$(SOURCE).pdf: $(SOURCE).tex
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error $(SOURCE).tex
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error $(SOURCE).tex

check:
	bash replay.sh
	python3 check-claims.py

detector-c:
	bash replay.sh --detector-c

detector-rust:
	bash replay.sh --detector-rust

clean:
	rm -f $(SOURCE).aux $(SOURCE).log $(SOURCE).out
