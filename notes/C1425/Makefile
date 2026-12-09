# C1425 replay. Run from notes/C1425. The trace run takes about 50 min on 22 cores.
OUT ?= /tmp/c1425-replay
GP = nix shell nixpkgs\#pari --command taskset -c 0-2,4-14,16-23 gp -q --stacksize 2G

.PHONY: check check-reconstruct
# Fast: recompute the polynomial from the tracked traces.
check-reconstruct:
	$(GP) reconstruct_p13.gp < /dev/null > $(OUT)-reconstruct.json
	cmp reconstruct_p13.json $(OUT)-reconstruct.json
	sha256sum -c SHA256SUMS
# Full: recount all traces, then reconstruct.
check: check-reconstruct
	$(GP) traces_p13.gp < /dev/null > $(OUT)-traces.json
	cmp traces_p13.json $(OUT)-traces.json
	@echo "C1425 check: exact match"
