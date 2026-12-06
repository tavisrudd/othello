SOURCE := sym5_griffiths_tower
SHELL_ENV ?= nix develop "path:$(CURDIR)\#manuscript" -c
DETECTOR_ENV ?= nix develop "path:$(CURDIR)\#detector" -c

.PHONY: all manuscript check release-check detector-check
all: manuscript
manuscript:
	$(SHELL_ENV) python3 -B verification/check-manuscript.py --update
check:
	$(SHELL_ENV) bash verification/replay.sh
	$(SHELL_ENV) python3 -B verification/check-claims.py
release-check: check
	$(SHELL_ENV) python3 -B verification/check-manuscript.py
detector-check:
	$(DETECTOR_ENV) bash verification/replay.sh --detector
