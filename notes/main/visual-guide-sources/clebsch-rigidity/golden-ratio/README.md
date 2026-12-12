# Why Fifteen Lines Force the Golden Ratio

The White Atlas guide consists of an unnumbered cover and six plates.
The editable source is `guide.tex` with `cover.tex` and five TikZ fragments.
The fragments are included for direct compilation. Run `python3 generate.py`
to regenerate them and check the finite incidences and matching table.

From this directory, run `make update` to rebuild `guide.pdf` and the seven
180 dpi PNGs under `pages/`. Run `make check` to compare a fresh build with
the checked-in PDF and PNGs byte for byte and check the page set. Both targets
use the paper's pinned `manuscript-pdf` Nix shell and compile in a temporary
directory.
