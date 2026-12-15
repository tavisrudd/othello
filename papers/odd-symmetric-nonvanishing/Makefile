SOURCE := odd_symmetric_nonvanishing
SHELL_ENV ?= nix develop "path:$(CURDIR)\#manuscript" -c

.PHONY: all manuscript check guide check-guide release-check
all: manuscript
manuscript:
	$(SHELL_ENV) python3 verification/check-manuscript.py --update
check:
	$(SHELL_ENV) python3 verification/check-manuscript.py
guide:
	$(SHELL_ENV) python3 verification/check-guide.py --update
check-guide:
	$(SHELL_ENV) python3 verification/check-guide.py
release-check: check check-guide
