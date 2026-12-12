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
