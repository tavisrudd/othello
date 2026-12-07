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
