# C1414 replay targets.  Run from notes/C1414/.  Single-threaded; ~1 min + ~2 min.
PY_NS  = nix shell --impure --expr 'with import <nixpkgs> {}; python3.withPackages (p: [p.numpy p.sympy])' --command python3 -I -B
PY_N   = nix shell --impure --expr 'with import <nixpkgs> {}; python3.withPackages (p: [p.numpy])' --command python3 -I -B
export OPENBLAS_NUM_THREADS = 1

.PHONY: check sums
check:
	python3 -I -B c1414_slodowy_signswap.py --json | cmp - c1414_slodowy_signswap.json
	$(PY_NS) c1414_reciprocal.py --check c1414_reciprocal.json
	$(PY_N) c1414_reciprocal_replay.py --check c1414_reciprocal_replay.json
	$(PY_N) c1414_n10_decomp_gen.py | cmp - c1414_n10_decomp.sing
	nix shell nixpkgs#singular --command Singular -q c1414_n10_decomp.sing | cmp - c1414_n10_decomp.out
	sha256sum -c SHA256SUMS

sums:
	sha256sum Makefile c1414_*.py c1414_*.json c1414_n10_decomp.sing c1414_n10_decomp.out > SHA256SUMS
