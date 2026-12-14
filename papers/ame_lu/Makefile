LATEXMK ?= nix shell nixpkgs\#texlive.combined.scheme-full -c latexmk
LATEXMK_FLAGS ?= -xelatex -interaction=nonstopmode -halt-on-error
SOURCE_DATE_EPOCH ?= 1784851200
export SOURCE_DATE_EPOCH
export FORCE_SOURCE_DATE = 1
export TZ = UTC
TEX_SOURCES := main.tex $(wildcard frontmatter/*.tex) $(wildcard sections/*.tex) $(wildcard figures/*.tex) $(wildcard appendices/*.tex)
PDF_BASENAME := ame-lu
PDF := $(PDF_BASENAME).pdf

LINT_TEX := python3 scripts/lint_tex_spacing.py

.PHONY: all check lint guide guide-check software-check release-check clean

all: lint $(PDF)

lint:
	$(LINT_TEX) $(TEX_SOURCES)

$(PDF): $(TEX_SOURCES) refs.bib
	$(LINT_TEX) $(TEX_SOURCES)
	$(LATEXMK) $(LATEXMK_FLAGS) -jobname=$(PDF_BASENAME) main.tex

check: lint
	$(LINT_TEX) $(TEX_SOURCES)
	$(LATEXMK) $(LATEXMK_FLAGS) -jobname=$(PDF_BASENAME) main.tex
	@test -f $(PDF_BASENAME).log
	@if grep -En 'Overfull|Underfull|LaTeX Warning|Package .* Warning|undefined references|Citation .* undefined' $(PDF_BASENAME).log; then exit 1; fi

# Date of the visual companion, independent of the original paper build.
guide guide-check: SOURCE_DATE_EPOCH := 1797249600
guide:
	python3 visual_proof/build.py

guide-check:
	python3 visual_proof/build.py --check

software-check:
	python3 software/prime-recognition/test_recognition.py --check
	python3 software/prime-recognition/bundle.py --check

release-check: check
	python3 release/verify_release.py --require-formal

clean:
	$(LATEXMK) -c -jobname=$(PDF_BASENAME) main.tex
