SOURCE := sym5_fano_heights
TEXSHELL ?= nix develop "path:$(CURDIR)\#manuscript" -c
.PHONY: all manuscript check
all: manuscript
manuscript: $(SOURCE).pdf
$(SOURCE).pdf: $(SOURCE).tex formal-annotations.tex $(wildcard sections/*.tex) refs.bib
	SOURCE_DATE_EPOCH=1796342400 FORCE_SOURCE_DATE=1 $(TEXSHELL) latexmk -xelatex -halt-on-error -interaction=nonstopmode $(SOURCE).tex
check: manuscript
	python3 verification/check.py
	@if test -f $(SOURCE).log && grep -E 'Overfull|undefined references|Citation .* undefined|multiply defined|LaTeX Warning' $(SOURCE).log; then exit 1; fi

.PHONY: release-check
release-check: check
	cd verification/geometry && sha256sum --strict -c eleven_singular.sha256 && python3 check_eleven_singular.py
	$(TEXSHELL) python3 verification/check-manuscript.py
	uv run --no-project --with-requirements verification/green/requirements.txt python verification/green/replay.py --fast
	bash verification/frames/replay.sh
	python3 verification/analytic/replay.py
	nix develop "path:$(CURDIR)/verification/arithmetic" -c bash verification/arithmetic/replay.sh
	nix develop "path:$(CURDIR)#family" -c bash verification/family-graphs/replay.sh check
	nix develop "path:$(CURDIR)#family" -c bash verification/family-transfer/replay.sh --root-numbers
	nix develop "path:$(CURDIR)#family" -c bash verification/cm-anchor/replay.sh
	bash verification/family-central/replay.sh
