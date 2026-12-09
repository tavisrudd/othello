# C1423 replay. Run from notes/C1423. OUT may be overridden; it must not be inside the repo.
OUT ?= /tmp/c1423-replay.json
RUN = nix shell nixpkgs\#uv --command taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy python3 -I

.PHONY: check
check:
	$(RUN) mc_monodromy.py > $(OUT)
	cmp mc_monodromy.json $(OUT)
	sha256sum -c SHA256SUMS
	@echo "C1423 check: exact match"
