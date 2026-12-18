SHELL := /bin/bash
export SOURCE_DATE_EPOCH := 1797552000
.PHONY: check update figure
# Needs TeX Live 2025 (full) and latexmk, for example
#   nix shell nixpkgs#texlive.combined.scheme-full -c make check
check update:
	@set -eu; out=$$(mktemp -d); trap 'rm -rf "$$out"' EXIT; \
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir="$$out" main.tex; \
	if grep -Em 4 'Overfull|Missing character|LaTeX Warning|undefined references' "$$out/main.log"; then exit 1; fi; \
	if [[ "$@" == update ]]; then cp "$$out/main.pdf" .; fi; \
	cmp main.pdf "$$out/main.pdf"
figure:
	uv run --no-project --with numpy python triad_figure.py
