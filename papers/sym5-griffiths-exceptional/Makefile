SOURCE := sym5_griffiths_exceptional
SHELL_ENV ?= nix develop "path:$(CURDIR)\#manuscript" -c

.PHONY: all manuscript check release-check full-check
all: manuscript
manuscript:
	$(SHELL_ENV) python3 verification/check-manuscript.py --update
check:
	$(SHELL_ENV) bash verification/replay.sh
	$(SHELL_ENV) python3 verification/check-claims.py
release-check: check
	$(SHELL_ENV) python3 verification/check-manuscript.py
full-check:
	$(SHELL_ENV) bash verification/replay.sh --full

.PHONY: visual visual-update
visual visual-update:
	nix develop "path:$(CURDIR)#visual" -c \
		env SOURCE_DATE_EPOCH=1797292800 FORCE_SOURCE_DATE=1 TZ=UTC LC_ALL=C \
		python3 visual_proof/build.py $(if $(filter visual-update,$@),--update)
