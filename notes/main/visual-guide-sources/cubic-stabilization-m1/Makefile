# Use the same nixpkgs revision as the paper.
.PHONY: check update
check update:
	nix shell --impure --expr 'import ./tools.nix' --command build-guide $@
	PIN=github:NixOS/nixpkgs/624af665418d3c65d544145b4d34ad696439570e; \
	nix shell "$$PIN#texliveFull" "$$PIN#poppler-utils" --command $(MAKE) -C comparison -f ../supplement.mk $@
	PIN=github:NixOS/nixpkgs/624af665418d3c65d544145b4d34ad696439570e; \
	nix shell "$$PIN#texliveFull" "$$PIN#poppler-utils" --command $(MAKE) -C afterwards -f ../supplement.mk $@
	PIN=github:NixOS/nixpkgs/624af665418d3c65d544145b4d34ad696439570e; \
	nix shell "$$PIN#texliveFull" "$$PIN#poppler-utils" --command $(MAKE) -C stabilization -f ../supplement.mk $@
