SHELL := /bin/bash
.PHONY: pdf check guide check-guide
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

guide check-guide: visual_proof/repair_guide.tex
	@set -eu; out=$$(mktemp -d); trap 'rm -rf "$$out"' EXIT; \
	cp "$<" "$$out"/; \
	(cd "$$out" && latexmk -norc -pdf -interaction=nonstopmode -halt-on-error repair_guide.tex); \
	if grep -En 'Warning:|Overfull|Missing character|^!' "$$out/repair_guide.log" | head -10 | grep .; then exit 1; fi; \
	mkdir "$$out/pages"; \
	pdftoppm -png -r 180 "$$out/repair_guide.pdf" "$$out/pages/page"; \
	set -- "$$out"/pages/page-*.png; \
	if [ "$$#" -ne 7 ]; then echo "Expected a cover and six plates, got $$# pages" >&2; exit 1; fi; \
	if [ "$@" = guide ]; then \
		mkdir -p visual_proof/pages; \
		cp "$$out/repair_guide.pdf" visual_proof/; \
		cp "$$@" visual_proof/pages/; \
		for old in visual_proof/pages/page-*.png; do \
			if [[ $$old =~ /page-[0-9]+\.png$$ && ! -e "$$out/pages/$${old##*/}" ]]; then rm -f "$$old"; fi; \
		done; \
	else \
		cmp "$$out/repair_guide.pdf" visual_proof/repair_guide.pdf; \
		diff -qr --no-dereference "$$out/pages" visual_proof/pages; \
	fi; \
	sha256sum visual_proof/repair_guide.pdf
