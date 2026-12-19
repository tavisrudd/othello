# Readers, figures and paper flow: session handoff

**Lane**: `main`

**Date**: 2026-12-18

Follows `2026-12-18-information-geometry-dynamics.md`, which covers the mathematics cards.

## In flight

**C1860, clebsch-rigidity.** The verification sections of the paper and its computational companion
are now Appendix A (edit and PDFs done by the session, text compared with the old PDFs).
A sub-agent (id a774be1a2426078e4, session dcbcae20-57e6-4e59-97a5-102a5a52bbe5) was running the release chain:
regenerate identity records, `.#verify`, commit, export, tag. It may have stopped with the session.
- Check: `git log --oneline -5 -- papers/clebsch-rigidity`, `git status --short papers/clebsch-rigidity`,
  the mirror's log and newest tag, and `asg +show agent-a774be1a2426078e4` (bounded).
- Inputs: pack `~/lean-backups/q11-0d964975ceef7ff0.lake-pack.tar.gz`, certificates at 0d96497, bridge at
  6f0b927, replay area `~/.cache/othello-lean-build/c1822-replay/`. Method: `notes/C1822/review.org`.
- The edit is committed at c258d9937, so the agent had reached step 3 of its brief (commit, then verify).
- The PDFs from before the move are in `notes/C1860/tools/` for comparison. Delete them when closing the card.

## Next, in order

1. Finish C1860 as above. The Reader is built from the mirror, so the export comes first.
2. Rebuild the site. The code is committed and the site is NOT yet installed with it. From the root, with
   pandoc, TeX and uv on PATH (`nix shell nixpkgs#pandoc nixpkgs#texlive.combined.scheme-full`):
   `cd notes/C1799/preview && uv run --no-project --with markdown python -B release.py --install`.
   `clebsch-rigidity` should show the six-paper diagram with links and an Appendix A. Its Reader adapter
   (`notes/C1804/rigidity_manuscript.py`) labels the Conclusion `sec:rigidity-10`. Keep that anchor,
   since people may have linked it.
3. Test: `cd notes/C1804 && python3 -B check_readers.py ../../papers/summary --browser` (about nine minutes),
   then `python3 papers/scripts/check_summary.py`.
4. Commit `papers/summary`, apply the same diff to `~/src/math-papers/math-papers-summary` and compare tree IDs
   (method in `notes/C1804/reader-release.org`). Then refresh `notes/C1804/reader_sources.json` with
   `sync_readers.py --rebuild --candidate NEW`. Its baseline predates the palette and native figures.
5. Close C1859 (figures done, exported as v0.17.7, colour table deleted) once the site is synced.
6. C1861 to C1869: the same move in nine papers, one patch release each. Tavis had not yet said whether to start.
   Scan: `python3 notes/C1860/tools/scan_verification_sections.py`. Leave the introductions'
   "strategy and trust boundary" subsections for Tavis to judge: `sym5-griffiths-exceptional`,
   `sym5-griffiths-all-depth`, `sym3-bst-selmer`, `icosahedral-cubic-pencil`.

## For Tavis to push (check each with `git rev-list --count origin/main..HEAD`)

- `structural-balance-almost-every-start`: main is pushed. Check the v0.1.2 tag and release.
- `conference-noise-metastability` v0.17.7, then a release.
- `math-papers-summary`: nothing waits now. Step 4 adds a commit.
- `clebsch-rigidity` after C1860.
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
