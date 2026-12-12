# Private visual guide sources

Keep these files out of paper mirrors and release archives. Only the finished
guide PDFs and numbered PNGs belong in the new public guide directories.
The existing conference-noise-metastability TeX build remains with that paper.

From the repository root, run `python3 notes/main/visual-guide-sources/render.py check ALIAS`.
Use the directory name, including the underscores in `arcs_complete_outside_conic`.
The `summary` target covers both introductions. The `clebsch-rigidity` target
also covers the golden-ratio plates. The renderer stages the private sources,
public outputs and paper build pins together in a temporary directory.
It invokes the original comparison targets there. Open interactive.html
locally with Firefox for interaction checks.

To revise an existing guide, edit the private sources, run the same command
with `update`, then run `check` and inspect the rendered pages. The update
copies only the existing public output names. For a page-count change,
adjust the output inventory and the corresponding README sequence together.

For a read-only check of the cover byline and printed argument labels, run
`uv run --with pymupdf python notes/main/visual-guide-sources/check_labels.py`
from the repository root. Append one or more PDF paths to limit the check.
The cover check verifies the author and month/year line, its left margin,
colour, size and regular monospace style. Check the actual date visually.
The report counts headed panels, excluding caption labels. It checks for a label
on each page and looks for the seven approved labels beside STIX headings
on the two- and four-column grids. It flags unexpected sizes, ink, baselines,
gaps and right edges. Custom layouts need a visual review. PDF geometry
alone cannot establish whether a deduction is sound, a caption is needed
or a drawing is only an illustration. Use the meaning and signoff checks
in `notes/visual-proof-design.md`.
