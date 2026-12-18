PDF = sym3_bst_selmer.pdf
TEX = sym3_bst_selmer.tex
BIB = refs.bib

.PHONY: all clean verify

all: $(PDF)

$(PDF): $(TEX) $(BIB)
	pdflatex -interaction=nonstopmode -halt-on-error $(TEX)
	bibtex sym3_bst_selmer
	pdflatex -interaction=nonstopmode -halt-on-error $(TEX)
	pdflatex -interaction=nonstopmode -halt-on-error $(TEX)

verify:
	bash verification/replay.sh

clean:
	rm -f *.aux *.bbl *.blg *.log *.out *.toc
