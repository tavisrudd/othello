BUILD = nix develop 'path:.\#manuscript-pdf' --command python3 verification/build.py

.PHONY: all check manuscript visual update
all: check
check:
	$(BUILD) all
manuscript:
	$(BUILD) manuscript
visual:
	$(BUILD) visual
update:
	$(BUILD) all --update
