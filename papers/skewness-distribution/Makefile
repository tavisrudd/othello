export SOURCE_DATE_EPOCH = 1767225600
export FORCE_SOURCE_DATE = 1
SHELL := /bin/bash
.PHONY: all check manuscript visual update
all: check
check: manuscript visual
manuscript:
	nix develop .\#manuscript --command python3 verification/build.py
visual:
	nix develop .\#manuscript-pdf --command python3 verification/build.py visual
update:
	nix develop .\#manuscript-pdf --command python3 verification/build.py all --update
