# C1416 evidence bundle.  Run from this directory (notes/C1416/bundle).
#
#   make replay   regenerate every output into a fresh temporary directory
#                 (path printed; left in place for inspection)
#   make check    verify SHA256SUMS of the tracked files, regenerate into a
#                 temporary directory and compare every output byte for byte
#                 with the tracked copy; the worktree is not modified
#   make outputs  regenerate the tracked outputs in place and rewrite
#                 SHA256SUMS (maintainer use only)
#
# All computation is pinned off cores 3 and 15.

CPUS    := 0-2,4-14,16-23
NIX     := nix shell nixpkgs\#pari --command
PIN     := taskset -c $(CPUS)
OUTPUTS := hodge.json identities.json traces_p11.json correspondence_p11.json \
           traces_p7.json traces_p5_collision.json traces_p5_redesign.json \
           reconstruction.json crosscheck.txt
SCRIPTS := common.gp hodge.gp identities.gp traces_p11.gp correspondence_p11.gp \
           traces_p7.gp traces_p5_collision.gp traces_p5_redesign.gp reconstruct.gp \
           crosscheck.py replay.sh Makefile README.md

.PHONY: replay check outputs

replay:
	@tmp=$$(mktemp -d) && $(NIX) $(PIN) bash ./replay.sh "$$tmp" && echo "outputs in $$tmp"

check:
	sha256sum --quiet -c SHA256SUMS
	@tmp=$$(mktemp -d) && trap 'rm -rf -- "$$tmp"' EXIT && \
	$(NIX) $(PIN) bash ./replay.sh "$$tmp" && \
	for f in $(OUTPUTS); do cmp -- "$$tmp/$$f" "$$f" && echo "$$f: exact match" || exit 1; done

outputs:
	$(NIX) $(PIN) bash ./replay.sh .
	sha256sum $(SCRIPTS) $(OUTPUTS) > SHA256SUMS
