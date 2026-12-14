# Run from this directory. The paper list, titles and roads come from ABSTRACTS.md and README.md.
# The three hand-authored web files live in papers/summary/docs alongside the art.
PIN := github:NixOS/nixpkgs/624af665418d3c65d544145b4d34ad696439570e
ROOT := ../../../../../papers/summary
.PHONY: check update render sync drift

drift:
	uv run --no-project --python '>=3.11' python -B atlas.py --check-drift

sync:
	uv run --no-project --python '>=3.11' python -B atlas.py --sync
	$(MAKE) update

check update:
	nix shell $(PIN)\#poppler-utils $(PIN)\#fontconfig $(PIN)\#stix-two $(PIN)\#ibm-plex --command $(MAKE) render MODE=$@

render:
	@set -eu; tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	export FONTCONFIG_FILE="$$tmp/fonts.conf"; \
	echo '<fontconfig><cachedir prefix="xdg">fontconfig</cachedir>' > "$$FONTCONFIG_FILE"; \
	for dir in $$(echo "$$PATH" | tr : ' '); do \
		case "$$dir" in *-stix-two-*/bin|*-ibm-plex-*/bin) echo "<dir>$$dir/../share/fonts</dir>" >> "$$FONTCONFIG_FILE";; esac; \
	done; \
	echo '</fontconfig>' >> "$$FONTCONFIG_FILE"; \
	uv run --no-project atlas.py --site "$$tmp/out"; \
	if test "$(MODE)" = update; then \
		mkdir -p $(ROOT)/atlas $(ROOT)/docs/art; \
		rm -f $(ROOT)/docs/art/*.png; \
		cp "$$tmp"/out/atlas/* $(ROOT)/atlas/; \
		cp "$$tmp"/out/docs/art/* $(ROOT)/docs/art/; \
		cp "$$tmp"/out/docs/data.js $(ROOT)/docs/; \
	fi; \
	diff -qr "$$tmp/out/atlas" $(ROOT)/atlas; \
	diff -qr "$$tmp/out/docs/art" $(ROOT)/docs/art; \
	cmp "$$tmp/out/docs/data.js" $(ROOT)/docs/data.js
