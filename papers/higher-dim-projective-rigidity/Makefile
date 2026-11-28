export SOURCE_DATE_EPOCH = 1795737600
export FORCE_SOURCE_DATE = 1

TEX = higher_dim_projective_rigidity.tex
PDF = higher_dim_projective_rigidity.pdf
PYTHON ?= python3

.PHONY: all verify check warnings clean distclean

all: $(PDF)

$(PDF): $(TEX)
	pdflatex -interaction=nonstopmode -halt-on-error $(TEX)
	pdflatex -interaction=nonstopmode -halt-on-error $(TEX)
	pdflatex -interaction=nonstopmode -halt-on-error $(TEX)

verify:
	cd verification && sha256sum -c SHA256SUMS
	cd verification && $(PYTHON) verify_paper3b_census.py --check verify_paper3b_census.json

warnings: $(PDF)
	@if grep -En 'LaTeX Warning|Package .* Warning|undefined references|Citation .* undefined' higher_dim_projective_rigidity.log; then \
		exit 1; \
	fi

check: verify $(PDF) warnings

clean:
	rm -f *.aux *.log *.out

distclean: clean
	rm -f $(PDF)
