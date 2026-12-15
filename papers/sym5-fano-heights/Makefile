SOURCE := sym5_fano_heights
TEXSHELL ?= nix develop "path:$(CURDIR)\#manuscript" -c
.PHONY: all manuscript check
all: manuscript
manuscript: $(SOURCE).pdf
$(SOURCE).pdf: $(SOURCE).tex formal-annotations.tex $(wildcard sections/*.tex) refs.bib verification/check-manuscript.py
	$(TEXSHELL) python3 verification/check-manuscript.py --update
check:
	$(TEXSHELL) python3 verification/check-manuscript.py
	python3 verification/check.py

.PHONY: release-check
release-check: check
	@digest=$$(sha256sum verification/SHA256SUMS | cut -d' ' -f1); \
	grep -Fxq "$$digest" sections/comparison.tex || { echo 'The manuscript evidence digest differs from verification/SHA256SUMS.' >&2; exit 1; }
	cd verification/exceptional-open && sha256sum --strict -c SHA256SUMS
	bash verification/exceptional-open/degrees.sh --check --portable
	uv run --no-project --with-requirements verification/green/requirements.txt python verification/exceptional-open/pencil-check.py
	cd verification/geometry && sha256sum --strict -c eleven_singular.sha256 && python3 check_eleven_singular.py
	uv run --no-project --with-requirements verification/green/requirements.txt python verification/green/replay.py --fast
	bash verification/frames/replay.sh
	bash verification/ternary-mixed/replay.sh
	bash verification/ternary-diagonal/replay.sh --check
	bash verification/dyadic-diagonal/replay.sh --check
	bash verification/five-index/replay.sh --check
	bash verification/dyadic-mixed/replay.sh
	bash verification/diagonal-anchors/replay.sh --check
	bash verification/diagonal-nodes/replay.sh --check
	bash verification/diagonal-haar/replay.sh --check
	python3 verification/analytic/replay.py
	nix develop "path:$(CURDIR)/verification/arithmetic" -c bash verification/arithmetic/replay.sh
	nix develop "path:$(CURDIR)#family" -c bash verification/cm-anchor/replay.sh

.PHONY: visual visual-update
visual visual-update:
	nix develop "path:$(CURDIR)#visual" -c \
		env SOURCE_DATE_EPOCH=1797292800 FORCE_SOURCE_DATE=1 TZ=UTC LC_ALL=C \
		python3 visual_proof/build.py $(if $(filter visual-update,$@),--update)
