SOURCE := sym3-bst-comparison
SHELL_ENV ?= nix develop "path:$(CURDIR)\#manuscript" -c

.PHONY: all manuscript check release-check
all: manuscript
manuscript:
	$(SHELL_ENV) python3 verification/check-manuscript.py --update
check:
	$(SHELL_ENV) bash verification/replay.sh --check
	$(SHELL_ENV) python3 verification/check-claims.py
release-check: check
	$(SHELL_ENV) python3 verification/check-manuscript.py
