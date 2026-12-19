# Readers, figures and paper flow: session handoff

**Lane**: `main`

**Date**: 2026-12-18

Follows `2026-12-18-information-geometry-dynamics.md`, which covers the mathematics cards.

## State, evening of 2026-12-18

- C1860 closed: `clebsch-rigidity` v0.11.6 (mirror c69af1d). C1859, C1871 and C1872 closed. Site at 007790ba1 equals
  `math-papers-summary` e5a7bf1. Papers page is by discipline, with a Series list from `papers/summary/series.json`.
- C1874 (sub-agent): repository links on the verse in six Clebsch PDFs, coda notation for `clebsch-rigidity`,
  releases of `clebsch-rigidity` v0.11.7 and `chordal-conference-reconstruction`.
- C1873 (sub-agent): home fields for four more papers, cross-listing under secondary fields, guest markers on the atlas.

## Next, in order

1. Review C1873 and C1874, reinstall the site (`release.py --install`), run `check_readers.py --browser`, commit and sync
   the summary mirror.
2. Refresh `notes/C1804/reader_sources.json` with `sync_readers.py --rebuild --candidate NEW`. It stops while a paper
   differs from its mirror. The baseline predates the palette and native figures.
3. C1870: Readers for `q13-passant-code`, `icosahedral-cubic-pencil`, `clebsch-passages`, `clebsch-factorization`, by
   Sonnet, one fresh agent per paper. Their verse links (C1874) ship in the same release.
4. C1861 to C1869: move verification sections to appendices in nine papers. Tavis had not yet said whether to start.
   Scan: `python3 notes/C1860/tools/scan_verification_sections.py`. Leave the introductions' "strategy and trust
   boundary" subsections for Tavis: `sym5-griffiths-exceptional`, `sym5-griffiths-all-depth`, `sym3-bst-selmer`,
   `icosahedral-cubic-pencil`.

Local preview: serve `/tmp/persistent/tavis/site-preview-42965` (site plus paper repositories, by symlink) on 42965.

## For Tavis to push (check each with `git rev-list --count origin/main..HEAD`)

- `structural-balance-almost-every-start`: main is pushed. Check the v0.1.2 tag and release.
- `conference-noise-metastability` v0.17.7, then a release.
- `math-papers-summary`: e5a7bf1, with a further commit after C1873.
- `clebsch-rigidity`: v0.11.6 is ready, v0.11.7 follows from C1874. `chordal-conference-reconstruction` after C1874.
- C1857: the note to the conjecture's authors, `notes/C1857/letter.org`, once the site is live.

## Standards set on 2026-12-18

- Verification material goes in an appendix (`papers/style-guide.md`).
- One palette (`notes/C1799/preview/palette.css`) and one figure type scale (`notes/C1804/figure_type.css`).
  Checklists in `notes/visual-proof-design.md`, enforced by `check_readers.py` and `typeQA.html`.
  No per-paper exceptions. A figure in other colours is recoloured in the paper.
- Reader figures are redrawn from the released PDF with `notes/C1804/figure_svg.py`, `inline`.
- Site paths use paper aliases. Former title paths redirect (`papers/summary/paper-redirects.json`).
- Interactive plates for a paper live in `notes/C1852/demo/` and are published by `notes/C1804/interactive.py`.

## Small open items

- The preview text of `sym3-bst-selmer` and of `structural-balance-almost-every-start` in
  `notes/C1799/preview/build.py` was written from the abstracts. Tavis has not reviewed the wording.
- `/tmp/persistent/tavis/C1859-noise-src-copy` (1.9 GB) is a scratch copy that can be deleted.
- `papers/scripts/guide_web/guide.css` still defines its own gold. Use the shared ochre at the next guide rebuild.
- C1858 holds the deferred framing review of the structural balance paper.
