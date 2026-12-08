# The beginning of infinity? — Six months inside an AI-assisted mathematical research programme

A focused ten-page illustrated reflective research note based on Terra's bounded investigation of the cubic-threefolds lane and two focal manuscripts. Start with `main.pdf`.

## Contents

- `main.pdf`, `main.tex`: new manuscript and complete editable LaTeX.
- `figures/`: editable vector TikZ figures; one further diagram is inline in the TeX.
- `visual_abstract.pdf`: standalone first page.
- `RESPONSE_TO_STROGATZ.md`: optional short public-facing response, not sent.
- `READING_AND_DISPOSITION.md`: source read depths, limitations, editorial choices and proposed author pass.
- `evidence/original-terra-packet.tar.gz`: exact supplied archive; `evidence/cubic-research-archaeology/` is its unmodified extracted content, including tables, case studies, source locators, original checksums and verifier.
- `validation/check_synthesis.py`, `validation/results.txt`: reproducible consistency checks of the received archive, inventory, release-era counts and the references used in this new draft.
- `SHA256SUMS`: integrity manifest for this new bundle.

## Reproduce

Run `python3 validation/check_synthesis.py` (standard library only). To rebuild the paper, run `pdflatex -interaction=nonstopmode -halt-on-error main.tex` twice, with standard TeX Live packages including TikZ. To verify the bundle before rebuilding: `sha256sum -c SHA256SUMS`.

This is not a re-verification of the mathematical papers or an exhaustive literature audit. The original research repositories, private transcripts and full Git histories are not included; the supplied Terra source locators and reading-depth limitations are retained. No external referee assessment or public posting is claimed.
