export SOURCE_DATE_EPOCH = 1767225600
export FORCE_SOURCE_DATE = 1

TEXSHELL ?= nix develop .\#manuscript --command
PDFLATEX ?= $(TEXSHELL) pdflatex -interaction=nonstopmode -halt-on-error
UV ?= uv
SOURCE := main.tex

.PHONY: all check verify verify-all manuscript visual clean

all: verify manuscript

check: verify manuscript

verify:
	$(UV) run --frozen python verification/verify.py --check

verify-all:
	$(UV) run --frozen python verification/verify.py --check --include-diagnostics

manuscript:
	$(PDFLATEX) $(SOURCE)
	$(PDFLATEX) $(SOURCE)

visual:
	cd visual_proof && $(PDFLATEX) noise_visual_proof.tex && $(PDFLATEX) noise_visual_proof.tex

clean:
	rm -f main.aux main.log main.out main.toc visual_proof/noise_visual_proof.aux visual_proof/noise_visual_proof.log visual_proof/noise_visual_proof.out
