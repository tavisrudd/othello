# From this directory, run make check or make update in the pinned shell:
# nix shell github:NixOS/nixpkgs/624af665418d3c65d544145b4d34ad696439570e#{texliveFull,poppler-utils}
SHELL := /bin/sh
REPO_URL := https://github.com/tavisrudd/cubic-stabilization-m1
export SOURCE_DATE_EPOCH := 1767225600
export FORCE_SOURCE_DATE := 1
export LC_ALL := C
export TZ := UTC

PAGE_NUMBERS := 1 2 3 4 5
ifeq ($(notdir $(CURDIR)),comparison)
PAGE_NUMBERS += 6
endif
PAGE_FILES := $(addprefix page-,$(addsuffix .png,$(PAGE_NUMBERS)))

.PHONY: check update
check update:
	@set -eu; \
	work=$$(mktemp -d); \
	trap 'rm -rf "$$work"' EXIT; \
	for pass in 1 2; do \
		if ! pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$$work" guide.tex > "$$work/build.log" 2>&1; then \
			tail -n 20 "$$work/build.log" >&2; exit 1; \
		fi; \
	done; \
	if grep -E 'Overfull|Missing character|LaTeX (Font )?Warning' "$$work/guide.log"; then exit 1; fi; \
	test "$$(pdfinfo "$$work/guide.pdf" | awk '/^Pages:/ {print $$2}')" = $(words $(PAGE_NUMBERS)); \
	pdfinfo -url "$$work/guide.pdf" > "$$work/links"; \
	awk -v url="$(REPO_URL)" '$$3 == url { count[$$1]++ } END { for (n = 1; n <= $(words $(PAGE_NUMBERS)); n++) if (count[n] != 1) exit 1 }' "$$work/links"; \
	mkdir "$$work/pages"; \
	pdftoppm -png -r 180 "$$work/guide.pdf" "$$work/pages/page"; \
	if [ "$@" = update ]; then \
		mkdir -p pages; \
		cp "$$work/guide.pdf" guide.pdf; \
		for page in $(PAGE_FILES); do cp "$$work/pages/$$page" "pages/$$page"; done; \
		diff -qr pages "$$work/pages"; \
	else \
		cmp guide.pdf "$$work/guide.pdf"; \
		diff -qr pages "$$work/pages"; \
	fi
