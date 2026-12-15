SHELL := /bin/bash
.PHONY: pdf check
export SOURCE_DATE_EPOCH := 1797292800
export FORCE_SOURCE_DATE := 1
pdf check:
	@set -eu; out=$$(mktemp -d); trap 'rm -rf "$$out"' EXIT; \
	cp order.tex reconstruction.tex contexts.tex separations.tex repair_prices.tex prices.tex depth.tex lifts.tex "$$out"/; \
	(cd "$$out" && latexmk -pdf -interaction=nonstopmode -halt-on-error repair_prices.tex); \
	if grep -En 'Warning:|Overfull|Missing character|^!' "$$out/repair_prices.log" | head -10 | grep .; then exit 1; fi; \
	if [ "$@" = pdf ]; then cp "$$out/repair_prices.pdf" .; \
	else cmp "$$out/repair_prices.pdf" repair_prices.pdf; fi; \
	sha256sum repair_prices.pdf
