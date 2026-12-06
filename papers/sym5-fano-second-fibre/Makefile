SOURCE := sym5_fano_second_fibre
SHELL_ENV ?= nix develop "path:$(CURDIR)\#manuscript" -c

.PHONY: all manuscript check release-check
all: manuscript
manuscript:
	$(SHELL_ENV) python3 verification/check-manuscript.py --update
check:
	$(SHELL_ENV) bash verification/replay.sh
	$(SHELL_ENV) python3 verification/check-claims.py
release-check: check
	$(SHELL_ENV) python3 verification/check-manuscript.py
