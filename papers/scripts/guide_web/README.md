# Native guide previews

Run from the workspace root with uv, Chromium and a full TeX Live installation
on PATH. Use **trusted local sources only**. The converter runs pdfLaTeX on
the guide preamble and drawings or executes the pinned Clebsch source in
Chromium. The output directory must be new.

For the side-by-side inspector, set WEB to the local preview server's
document root. It must already serve math-papers-summary/site.css,
math-papers-summary/assets/fonts.css and the original PNGs at
<alias>/visual_proof/pages/page-N.png. Serve only the preview tree.

```sh
set -eu
out="${WEB:?set WEB to the local preview root}/native-guides"
mkdir "$out"
for a in clebsch-rigidity conference-noise-metastability cycle-power-cusps kuramoto-split-square-barrier
do
  case "$a" in
    clebsch-rigidity) src=notes/main/visual-guide-sources/$a/interactive.html ;;
    conference-noise-metastability) src=papers/$a/visual_proof/noise_visual_proof.tex ;;
    *) src=papers/$a/visual_proof/guide.tex ;;
  esac
  uv run papers/scripts/guide_html.py "$src" --out "$out/$a"
done
python3 papers/scripts/check_guide_html.py "$out"/*/
cp papers/scripts/guide_web/compare.html "$out/index.html"
```

Open /native-guides/#clebsch-rigidity/9 over HTTP. Space, j or → advances one plate in both panes.
Shift+Space, k or ← goes back. Plate 1 matches PNG page 2 because the cover occupies page 1.
Click the PNG to zoom about a point. Click a native diagram to inspect it.
At 100% the HTML plate is 1152 CSS pixels wide. Fit shrinks it only
when needed. Click the percentage for 100%. Both panes zoom in steps
of five percentage points. Manual zoom carries across plate changes
and expansion.
Use + (or =), − and 0 to enlarge, reduce and fit the expanded pane or
the last pane hovered or focused. The same keys operate an open diagram.
Press Escape to return. Standalone articles reflow with the screen width. The original image retains
its print colors. The HTML uses the Atlas and Carbon variables copied from
the summary site's CSS at conversion time. KaTeX uses the Reader's inline
and display color mixes. The Clebsch adapter recognizes its Unicode display
equations, marked code symbols and indexed variables in prose. Rebuild after palette changes.

## Reuse and checks

Each bundle works independently at index.html#plate-1. Embed that page
in an iframe for isolated styles and controls. For individual illustrations
use plate-N-figure-M.svg, inline for CSS variables. Preserve the SVG's
internal IDs and references and avoid duplicating IDs on the same page.
plate-N.html contains the article markup before KaTeX rendering. Use
guide.html and guide.js as the template for math, navigation and interaction.
guide.json records the digest of the expanded TeX or pinned HTML, plate
titles, diagram IDs and captions.

The four example sources cover 24 numbered plates and 58 drawings.
The TeX parser handles the two tested families of paired panels. TikZ
labels are vector outlines. Body text is selectable. The Clebsch pair
selector and the oscillator ground graph have specific interaction code.
New layouts or mathematical controls may need an adapter. Check content,
pairings and legibility against the original after every conversion.
The browser test checks layout, rendering and controls at two widths in
both themes. It cannot certify the mathematical fidelity of a transcription.

## Symbol cards

Hover or focus a mapped formula symbol. Click, tap or press Enter to pin
its definition. Escape dismisses the card. Paper references open the
corresponding Reader location on the summary site. Guide-only definitions
are labelled with the plate number. The original PNGs and SVG outlines
have no symbol hit targets.

Keep notation.json beside the guide source, including private source
directories. Shared definitions live in the corresponding paper's
notation/symbols.tex. The converter checks that the Reader agrees with
those definitions and supplies the source links.
Each plate key maps exact guide TeX spellings to a pair of Reader scope
and spelling. A column key such as 1.2 overrides plate 1 in its right
column. For example, 1.2.3 overrides both within the third text block
of that column. Count headings, paragraphs, captions and tables from
one, skipping drawings. Use an object with title and meaning for guide-specific notation.
Choose bindings by meaning. For example, the received word on plate 1
of clebsch-rigidity uses the paper's spelling for redundancy.

## Authoring and revision

Scan the guide while editing. No TeX build or browser is needed for a
TeX source. For executable HTML, use the output directory of the trusted
converter. It contains the extracted math and a digest of the source.

```sh
source=papers/cycle-power-cusps/visual_proof/guide.tex
uv run papers/scripts/guide_author.py "$source" > /tmp/guide-review.json
uv run papers/scripts/guide_author.py "$source" --against "$old" > /tmp/guide-delta.json
```

For a new guide add --init followed by its Reader slug. This creates
a new sibling notation.json with the current plate titles and empty
bindings. Existing files are protected. Inspect each suggested match in
context. A single spelling match can still have the wrong meaning.
Each conversion with a sidecar also writes notation-review.json.
Keep that diagnostic in the local build directory.
Ambiguous spellings list the competing paper scopes. Leave unresolved
notation visible for review. The scanner counts distinct spellings per
block. Its estimates can miss symbols within scripts or split a product.
The browser check below measures actual card targets.

The optional --against takes a previous guide bundle. Review changed blocks,
new spellings, broken references, absent bindings and coverage deltas.
After a reorder, realign bindings before updating the titles. The converter
rejects mismatched titles. Commit the sidecar with the source change.

Run the following after rebuilding the Reader and the bundles.

```sh
uv run papers/scripts/guide_symbols.py "$out"/*/
python3 papers/scripts/check_guide_html.py "$out"/*/
```

The first command runs without a browser. It checks the selected definitions,
source anchors and bundle freshness. The browser test counts rendered
targets and unused bindings and opens a card for every binding.
Counts describe mapped occurrences. Unmapped notation still needs review.
