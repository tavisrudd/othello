# Visual proof companions · White Atlas

This is the working standard for a paper's printable visual proof or guide.
Use it with `notes/editorial/checklist.md` and `papers/style-guide.md`.
A reader should be able to work out at least one important step by looking
at the figure. The pages together should explain why the argument works.

## Before drawing

- [ ] The main guide tells the story of the whole paper. Read the current
  abstract and introduction first. Identify the **key headlines** and
  trace them to the paper and to the plates that explain them. Select
  supporting results for their explanatory value. Leave a detail in the
  manuscript if it interrupts the story or crowds out a visual inference.
  Follow the story even when the abstract lists results in a different order.
  Build the sequence around the paper's question, decisive idea and answer.
  Use examples to illuminate that argument. An interesting visual subset
  can have a separate, clearly labelled secondary guide. It never counts
  toward the main guide's coverage.
- [ ] Give the intended reader a reason to care. In the private plan name
  a question they could not settle before and what the result lets them
  decide, rule out or recognize. Where the payoff needs the argument,
  give it a short section at the end. Use a heading specific to the
  result. A concrete example can show the stakes. Say which hypotheses
  make the conclusion travel beyond that example and where it stops.
  A mathematical consequence is enough when applications are speculative.
- [ ] Pin the public source revision. Read the paper's private editorial brief.
  Write down the primary reader, their question, the one inference worth
  remembering and the strongest conclusion the guide may draw.
- [ ] Decide what this companion covers. In a collection, name the main
  theorem or manuscript covered by each guide. For working notes, preserve provisional
  status on the cover, beside the relevant claims and in the README.
- [ ] Make a private plate plan. For each page record its input, the operation
  the reader can see, the conclusion, the next question and the manuscript
  label or passage that licenses it. Identify any imported theorem or
  computation needed to cross the gap. Keep this record out of the PDF.
- [ ] Choose a small example that exhibits the difficult step. Carry it across
  plates while it earns its place. Choose the plate count from the argument.
  In a restyle preserve approved mathematics, prose, scope and plate count.
  Escalate a suspected error separately.
- [ ] Check the actual repository name, public landing URL, formal title,
  byline and date. Keep unpublished arguments and drafts in the private card.
- [ ] Record the GitHub Pages URL of each PDF. For a new repository include
  Pages activation in the first-push handoff described in
  `notes/export-and-mirror-conventions.md`.

## Voice · Conway's playfulness and Milnor's clarity

**Aim for surprise and delight through the mathematics.** Give the reader
a concrete mathematical step they can check for themselves. John Milnor's clarity comes from
showing the object and making each choice intelligible. Take from John Conway
the pleasure of trying a move and discovering that it does more than you
expected. Let the reader see the trick just before you say what it proves.
Use these as principles. Write in the author's own voice.

### Direct, explanatory titles and labels

Use direct, explanatory language for the guide title, plate headings, panel
subheads, figure labels and thumbnail text. Name the object and say what
happens to it, what the reader should compare or what the diagram proves.
Avoid cute titles, riddles, teasers and unexplained metaphors. Let the
mathematics supply the surprise. A question in the body can invite the
reader to check a specific step after the heading has identified it.

For example, use “The energy barrier to synchrony” for the cover,
“The diagonal attains the lower bound” for a panel and “Maximum at λ = 1”
for the marked point. Avoid “Four ways out”, “Can you find the exit?”
and “The trick”. Keep the prescribed evidence labels alongside the
explanatory heading.

### How to stage a discovery

1. **Put something in the reader's hands.** A point, a chord, a sign, a
   little square of a lattice. Name it in ordinary mathematical English.
   Give a reason to care before introducing the machinery.
2. **Make the obstruction visible.** What would be lost by a natural
   operation? Which two choices still look the same? A genuine question
   beats a generic promise of insight.
3. **Invite a move.** Draw a line, follow one arc, cover a row, pair two
   terms, exchange the contacts or shrink an interval. Use a short
   imperative when the reader can perform it on the page.
4. **Leave a moment to notice.** Put the relevant marks next to one
   another. Keep a repeated figure fixed while changing one thing. Let
   the eye find the invariant before the prose gives the explanation.
5. **Pay it off precisely.** State what was forced, why, and what remains
   undecided. Use the unexpected consequence as the last line when it
   carries the reader into the next plate. End the final plate with the
   mathematical answer.

These are choices for pacing. Avoid imposing a five-part script on every
page. A picture can do the work of a paragraph. A single equation can
be a better punch line than another picture.

### What each line of prose does

| Place | Job | Example |
|---|---|---|
| Cover | Name the object and the result | Recovering a cubic from its nodal section |
| Heading | State the decisive move or conclusion | Only the first frequency pair survives at the boundary |
| Orientation | Tell the reader where to look and what to try | Set the smoothing parameter to zero. Follow the two columns that remain. |
| Subhead | Start the next inference | Differentiate twice along the ray |
| Caption | Decode a visible mark and tell the reader what it establishes | The two solid columns have exponent zero. Every dashed column carries a positive power of the smoothing parameter. |
| Closing line | State the precise consequence of the step | The two signs give the same second derivative. The ray has picked out a singular direction of the cubic. |

The example presupposes an invariant odd characteristic and a vanishing
normalized gradient. Put these hypotheses on the plate. A reader should
be able to tell exactly when the closing line applies.

**Worked miniature.** In the theta example, label three pairs of Fourier
modes by their odd frequencies. Write the corresponding powers underneath.

```text
frequency along the ray       ±1        ±3        ±5
power of s                     0         1         3
```

“Set $s=0$. Only the first pair survives. The two signs still look
different. Differentiate twice along the ray and both give $-\pi^2$.”
Now show the one mathematical bridge. For the normalized series on that
divisor, $D_m^2\widehat\theta=-\pi^2\widehat\theta$. Take one more
derivative at the origin. When the gradient vanishes, the cubic term
satisfies $T(m,m,-)=0$. Each frequency can stand for many summands.
The table shows the first three pairs of frequency classes.

**A different rhythm.** A plate about an exact period can open with
an interval drawn over a sparse arithmetic grid. “How many
digits do we need?” Let the reader count the grid points. “One point
lies inside. We can stop.” Give the proved denominator bound and the
strict endpoints. The surprise is that a coarse estimate can decide an
exact value once the possible answers are discrete.

### Voice check

- [ ] Read the cover title, plate headings and panel labels alone. Do they
  identify the subject and trace the argument in order? Replace any line
  that asks readers to guess the topic or decode a joke.
- [ ] Read the headings, figures and closing lines in order. Can a reader
  retell the proof? Then read the prose aloud. Alternate short instructions
  with complete explanations. Cut duplicate orientation.
- [ ] Find the moment the reader discovers something. Does the figure
  give them enough information to see it? Replace “remarkable”, “clearly”
  or “the key insight” with the step that earns the reaction.
- [ ] Use the primary community's terms. Explain the unfamiliar transition
  once. Give symbols a visible referent. Keep a symbol's meaning fixed.
  Save bold for a decisive inference. Avoid slogans, forced whimsy,
  workshop narration, generic suspense and a row of rhetorical questions.
- [ ] Preserve hypotheses, equivalence conventions, signs, scale and
  quantifiers. Say when the drawing illustrates a theorem proved elsewhere.
  Keep necessary qualifications next to the inference. Distinguish
  evidence, estimates, proposed arguments and exact deductions.

## Drawing and composition · Edward Tufte and Oliver Byrne

The reference is a modern mathematical atlas. Keep the atmosphere of the
existing guides. Use these influences to decide what to draw and what to omit.

**Edward Tufte · make comparison easy.** Put words next to their objects.
Align related quantities. Prefer a direct label at a curve, point or area to
a trip across the page to a key. Use small multiples when a single change
matters. Lock the frame, scale, viewpoint and shared objects so that the
change is the first thing the reader sees. If the scale changes, show the
factor or name the magnification. Show a scale, baseline, units or uncertainty
when a reader could reasonably infer a magnitude. Remove redundant axes,
framing, icons and repeated labels. Quiet space can separate two steps
more clearly than a box. Use the freed area to enlarge the actual argument.

**Oliver Byrne · let geometry carry a deduction.** A segment, angle, patch or
point can act as a symbol. Give it a stable colour **and** an independent
shape, line pattern, sign or label. Carry that same mark through the
construction, the adjacent equation and the next panel. Pair corresponding
pieces by position and form. When the proof is about equality or
cancellation, let the reader trace which pieces match. For a correspondence
across dimensions name the projection and what it forgets.

**Example.** Show a bitangent with contacts $p$ and $q$ twice at the same
scale. Keep the line and quartic fixed. Move the solid marker from $p$ to
$q$ and the open marker the other way. Label the first elliptic tail beside
the solid marker. The two drawings explain why one bitangent can give two
marked choices. State the distinct-contact and labelling hypotheses. If
the curves are sketches, say so. A separate formula or argument must
supply the count of bitangents and the local branch assertion.

- [ ] Every figure lets the reader check a relation, carry out a construction
  or see the failure of a tempting inference. Replace a generic flow diagram
  by the actual mathematical objects when possible.
- [ ] Draw reproducibly in vectors from exact source data or explicit
  constructions. Use TikZ or an equivalent source. Keep equal units equal.
  A schematic can use invented coordinates only when its caption makes
  clear which relations are represented. Verify every claimed incidence.
- [ ] Signal exact drawing, projected view, schematic incidence, numerical
  estimate, real slice or imported fact where the reader needs the distinction.
  A real slice of a complex variety cannot certify the complex assertion.
- [ ] Keep line ends, dots, arrowheads, labels and captions separate. Put
  a label in nearby open space. A short leader can resolve ambiguity.
  Use solid, dashed and dash-dot strokes for distinct families. Test thin
  curves and open points on white and in grayscale.
- [ ] Scale diagrams up before shrinking labels. When improving a small figure,
  try a 20–30% increase if space permits. Preserve aspect ratio. A TikZ
  bounding box neither clips stray marks nor proves that they fit.

## What the reader can verify

Aim for a visual proof whenever the reader can do the decisive work on
the page. Give them a move to make, show why it is legal, and let the
picture expose what stays fixed or what goes wrong. A guide can contain
complete visual proofs of individual claims. State each claim at the
scale the panel actually establishes.

Use this one vocabulary in print, in the page images and in private
interactive versions. Read the two columns independently.

| Panel label | What the reader can do here |
|---|---|
| *visual proof* | Verify the whole stated claim from the diagram and the accompanying reasoning, under the printed hypotheses. |
| *local argument* | Check one deduction in a larger proof. Name the inputs and say which step remains. |
| *exact example* | Check one specified case using exact data. Say what, if anything, generalizes. |
| *illustration* | See the idea or the incidence pattern. Say what the drawing omits, distorts or assumes. |
| *heuristic* | Follow a plausible inference, such as a scaling estimate. Identify the unproved step. |
| *numerical evidence* | Inspect an approximation or observation. Give its range and precision or uncertainty. |
| *from the paper* | Locate a result used without proof here. Give the theorem or section and the relevant hypotheses. |

- [ ] Put one label at the **right edge of every mathematical panel**,
  aligned on the first baseline of the panel heading as in
  `clebsch-rigidity`. Use lowercase STIX Two Text italic, 9.5/11.5 pt,
  secondary ink #514F45, with at least 6 pt of clear space. Shorten
  the heading to fit. Keep labels unboxed. Reserve the cobalt running
  line for navigation. A single argument filling a plate takes one label.
- [ ] If a drawing only illustrates a rigorous panel, start its caption
  with *illustration* in the same style and identify the limitation.
  Give any other differently supported inset its own appropriate caption
  label. For a standalone diagram without a heading, including a mathematical
  cover figure, use the same caption convention or align the label at the
  top right above the figure. Pure ornament needs no argument label.
- [ ] On the final PDF and PNGs check the label, the actual inference
  and the caption together. Have a reader say what the drawing proves
  unaided. Downgrade the label or complete the argument if they need
  an unseen lemma. Recheck long headings, collisions and grayscale.

For a quick typography check from the repository root, run
`uv run --with pymupdf python notes/main/visual-guide-sources/check_labels.py`.
Append PDF paths to inspect individual companions. Review the rendered
page whenever a custom layout falls outside the standard grid.

## White Atlas · print layout

Use a white A4 landscape sheet, 297 × 210 mm. Margins are 15 mm left,
right and bottom, 14 mm top. The live area is 267 × 181 mm. Keep the
header, body and footer on one common grid. Use STIX Two Text and Math
and IBM Plex Mono. The reference pdfLaTeX packages are `stix2` and
`plex-mono` with T1 encoding. Use regular serif headings, modest emphasis,
and no automatic running page numbers.

| Element | Size / leading in pt | Placement |
|---|---|---|
| Running label, date, URL, number | 9 / 11 mono | Cobalt, consistent baselines |
| Cover title | 36 / 40 | Direct and descriptive, often two lines |
| Cover description | 15 / 19 | A visual guide to the proof |
| Formal paper title | 13 / 16 | Exact title, with natural breaks |
| Plate heading | 22 / 25 | Regular serif, 23 / 26 also fits the sunset series |
| Orientation | 12 / 14 | Usually one sentence |
| Panel subhead | 16 / 18 | Regular serif |
| Argument label | 9.5 / 11.5 | Secondary italic, flush right on the panel subhead baseline |
| Body and ordinary figure labels | 10.5 / 12.6 | Ragged right, no paragraph indent |
| Caption | 9.5 / 11.5 | Secondary ink in its own column |
| Closing observation | 13 / 16 | Centered bold beneath a quiet rule |

The skewness guides give the preferred proportions. Adjust cover title
breaks and figure heights to the material. Keep related plates consistent.
If a page overflows, cut repetition or rebalance the figure and text before
changing type. Keep displays clear of the prose, typically 6 pt above and
below. Use faint 0.8 pt horizontal rules for alignment.

| Role | Hex | Typical use |
|---|---|---|
| Paper | `#FFFFFF` | Print background |
| Ink | `#282820` | Prose, equations, main labels |
| Cobalt | `#254C87` | Established structure, links, running labels |
| Vermilion | `#AD3D28` | Selected object, exception or contradiction |
| Ochre | `#94712B` | Intermediate or complementary class |
| Secondary ink | `#514F45` | Captions and subsidiary lines |
| Quiet rule | `#F0F0EF` | Approximate 7% ink on white |

Preserve local mathematical colour meanings once introduced. Use darker
ink for small text on light fills. Give data strokes enough contrast.
Reserve pale rules for separation. Local illustrative legends take
precedence over the typical colour roles.

### Cover

Use an unnumbered sheet with a genuine subject identifier at the upper left,
for example `VISUAL PROOF / SAMPLE SKEWNESS`. Give the left side a narrative
title, the guide description, formal title, author and month/year. Use the description
to introduce the specific mathematical question if needed. Use the right side for
one generous mathematical motif with its own caption. The skewness cover
uses widths 46.6% and 50%, centered vertically with open space above and
below. Keep the motif and caption together. Avoid decorative panels and
invented series numbers. Preserve the manuscript's status and attribution.

Follow the `sunset-monodromy` cover. Set the explanatory title first, then a short
description of the guide, then the formal paper title. Leave 9–11 pt before
the single left-aligned byline, in regular 9 pt IBM Plex Mono, cobalt
`#254C87`. Use the guide's month in full and a four-digit year, for example
`Tavis Rudd / December 2026`. Keep the author line free of possessives,
manuscript labels and release status. Put any necessary status in the
description. Give historical dates their own caption, with a source.

### Interior plate

1. Set `VISUAL PROOF / 01 / SUBJECT` or `VISUAL GUIDE / 01 / SUBJECT`
   at upper left to match the scope promised on the cover. Use two digits
   for the plate in the header. Start at 01 after the cover.
2. Leave about 8 pt to the heading, 4 pt to the orienting sentence,
   11 pt to the rule and 13 pt to the panels.
3. Top-align two panels of 48.3% live width each, about 129 mm, leaving
   a 9.1 mm open gutter. Use one full-width sequence for a comparison
   that needs the space. A column figure around 120 × 54 mm is a useful
   starting point. Keep each caption immediately adjacent. Align shared
   baselines and repeated constructions optically.
4. Use flexible space before the closing rule, then about 10 pt to the
   centered mathematical observation and 14–15 pt to the footer. If the
   observation wraps, keep the footer baseline fixed and shorten the body.

### Footer and PDF identity

Follow the **skewness** footer on every new guide, including multi-guide
repositories. The two items share one baseline at the bottom margin.

```text
cover    github.com/tavisrudd/<repository>                 A visual guide in six plates
plate    github.com/tavisrudd/<repository>                                         1/6
```

The words “cover” and “plate” above label the examples. They do not print.
Flush left, show the real host, owner and repository in cobalt mono with
a live HTTPS link to the repository landing page. Never underline a footer
link. Check the rendered PDF and PNGs for a rule beneath the URL, including
on the cover. Flush right, give the
actual count in words on the cover, then `n/N` on each plate. Count each
guide independently. The cover is PDF page 1 and plate 1 is PDF page 2.
Keep the center empty. Avoid a second running title or extra page number.

In TeX, for example, use `\href{https://github.com/tavisrudd/skewness-k3}{\mono{github.com/tavisrudd/skewness-k3}}`
followed by `\hfill\mono{1/6}`. Substitute the correct repository and
number. Verify the exported slug against the public destination. Flag an
unavailable destination in the private brief. Set the PDF title to the guide
title, author to the actual author, subject to the guide's relation to the
formal paper title and language to the actual language. Hide link borders.

## README and reproducible build

Use **absolute GitHub Pages URLs for every public PDF link** in navigation,
prose, covers, thumbnails and full-size plates. Use
`https://tavisrudd.github.io/<repository>/<path-from-export-root>.pdf`.
Take the repository name from `papers/repositories.toml` and preserve the exact
path and case. Avoid relative PDF targets, GitHub blob previews and raw links.
Keep PNG sources relative and keep PDF footers linked to the GitHub repository.

Put the Pages PDF link in the top navigation. After the opening paragraph,
give the reader a short `## Visual companion` section with a question, the
precise scope, status where relevant, and a link to the PDF. Embed the
cover and **every** plate in reading order. Each full-size image opens the PDF.

Use one accordion per guide, following `papers/cubic-stabilization-m1/README.md`.
Keep the full cover and a strip of thumbnails visible above a closed
`<details>` element. The summary gives the number of plates, excluding the
cover. Link the cover to the plain PDF URL. Link each thumbnail and its
full-size plate to that PDF with `#page=N`, using the one-based PDF page.
The cover counts as page 1, so plate 1 opens at `#page=2`.
Give each plate an ↑ Thumbnails link back to its own strip. Give every
guide its own anchor prefix. Preserve the paired anchors used for local
rendering and GitHub's `user-content-` prefix.

For a new guide, first write the PDF-linked images as consecutive
paragraphs with a blank line between pages. For example, a plate looks like this.

```markdown
[![Plate 1. A shrinking cycle labels a boundary ray and its double-pole period locates the node.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/cubic-theta-notes/visual_proof/cubic-guide.pdf#page=2)
```

Adapt the example to the actual figure. Give each image distinct alt text
describing the mathematical action or conclusion. Include essential
conditions in words. With several guides, give each a descriptive heading,
its own PDF link and separate page paths. Count covers when reporting
images, exclude them when reporting plates.

Run `python3 papers/scripts/visual_accordion.py --write papers/<alias>/README.md`
to convert the flat page list. Run it again without `--write` to check the
markup. For a new collection, register the distinct guide labels in the
script’s `LABELS` mapping in reading order. Check the cover, strip, PDF page targets and return links
in Firefox at desktop and phone widths. Add the guide and its paper to
`papers/summary/GUIDES.md`, then run `python3 papers/scripts/check_summary.py`.

1. For individual papers keep the TeX, vector inputs, final PDF and page images
   under `visual_proof/`. Cross-paper guides in `papers/summary/` publish under
   `guides/<slug>/` on the `math-papers-summary` site. Follow the summary README
   for their markup. Start from a working paper's preamble and layout
   commands. Replace the metadata, footer target, labels and page total.
2. Build the complete PDF in isolation with the paper's pinned tools and
   fixed dates. Render the README images from that PDF, typically with
   `pdftoppm -png -r 180`. Keep the entire page and the white background.
3. Provide an explicit update command and a check that rebuilds without
   modifying tracked files. Compare bytes and file sets. Catch missing,
   changed and surplus pages. Document the commands in the paper.
4. Inspect the final rendered files after the last edit. Store decisions and
   verification in the private review record. Leave approved pages alone
   once the requested changes pass.

## Interactive edition

Keep the print typography and mathematical encodings. The web Atlas uses
warm paper `#F2EEE3`. Carbon uses `#181819` with ivory ink `#EAE4D8`.
Check contrast in both. Let a control perform a mathematical operation,
such as selecting a chord, changing a matching or inspecting a determinant.
Use actual data and stable URLs. Keep each figure and caption rule within
its column, with an open gutter. Use responsive navigation, compact
breadcrumbs without a Home prefix, 7% separators and no permanently visible
index scrollbar. Check keyboard, touch and narrow screens. Preserve the
reader's place and make the starting state recoverable.

### Colour in every figure

One palette serves every paper, guide, Reader and interactive plate. No paper
has its own. The print values are in the table under
[White Atlas](#white-atlas--print-layout). The web values for Atlas and Carbon
are in `notes/C1799/preview/palette.css`, the only file that defines them.

| Print hex | Name on the web | Role                                               |
|-----------|-----------------|----------------------------------------------------|
| `254C87`  | `--blue`        | Established structure, positive or attracting      |
| `AD3D28`  | `--rust`        | Selected object, exception, negative or repelling  |
| `94712B`  | `--ochre`       | Intermediate or complementary class                |
| `282820`  | `--ink`         | Labels, main lines                                 |
| `514F45`  | `--muted`       | Captions, secondary lines                          |

- [ ] Draw the figures in the manuscript in these colours from the start, and
  give a mark the same colour in the paper, the guide and the interactive plate.
  Use a tint of one of them for shading. Keep a second cue in shape or line style.
- [ ] Let the Reader redraw a TeX or PDF figure with `figure_svg.inline`. It keeps
  the printed shapes and follows the theme. It stops at any other colour. Recolour
  the paper's figure. Do not add an exception. Never paste in a picture of a drawing.
- [ ] `check_readers.py` refuses a colour written directly in a Reader figure.

### Diagrams stay diagrams

A Reader never turns a printed diagram into a table, a list or boxes of text. The arrows, positions and
connections carry the meaning. This includes diagrams that the TeX builds from `tabular`, `\fbox` and arrow
symbols. Redraw them from the released PDF with `notes/C1804/figure_svg.py`, `inline`, and link their parts to
the sections or papers they name. On a narrow screen let the drawing scroll. Add a check to the paper's
browser fixture that the drawing and its links are present.

### Type in interactive figures

Text in a figure matches the prose beside it. Hierarchy comes from weight,
colour, italics and space. One shared scale serves every Reader. It lives in
`notes/C1804/figure_type.css` and `figure_type.js`, which the build adds to
every Reader and to the stand-alone plates.

| Size          | Relative to the prose | Use                                              |
|---------------|-----------------------|--------------------------------------------------|
| `--fs`        | 1                     | Controls, results, panel headings, evidence labels |
| `--fs-note`   | 0.9                   | Captions and secondary rows                      |
| `--fs-mono`   | 0.86                  | Numbers and labels in IBM Plex Mono              |
| `--fs-small`  | 0.76                  | Dense grids only                                 |
| `--svg`       | 1                     | Labels inside a drawing                          |
| `--svg-small` | 0.88                  | Axis ticks and crowded marks in a drawing        |

- [ ] Name one of these sizes. Never write a number in a figure's CSS, SVG or
  script. A drawing scales with its width, so a fixed label size grows with it.
  `--svg` corrects for that, and gives way slightly in narrow drawings.
- [ ] Leave headings inside a figure at `--fs`. Keep result lines in regular
  weight. The page title and the prose carry the larger type.
- [ ] Run `python3 notes/C1804/check_readers.py papers/summary --browser`. It refuses
  hard-coded sizes. `typeQA.html` then measures the rendered text of every step at
  three widths. No text may exceed 1.12 times the prose or fall below 0.68 times.
- [ ] If one figure looks wrong, change the shared scale or the drawing. Do not
  add a local exception.

## Sign-off

- [ ] **Story and exposition.** Read the final main guide alone. Can a
  reader retell the argument and state the key headlines of the current
  abstract with the right hypotheses? Give the hard transition space,
  cut catalogue prose and mark results used from the manuscript. Repeat
  after revisions.
- [ ] **Mathematics.** Check each figure, formula, caption and conclusion
  against the pinned passage. Recheck signs, exceptional cases, counts,
  normalizations, arrows and legend against the drawing itself. For restyles,
  compare with the approved text. Verify that the last page answers the
  opening question within the advertised scope.
- [ ] **Reading.** Run the voice check. Read the sequence as thumbnails for
  continuity and pacing. Have another reader explain the most delicate
  inference using just the guide. Address substantive ambiguities.
- [ ] **Print.** Compile all pages. Resolve missing glyphs, bad references,
  overflows and material spacing warnings. Inspect **every** page at normal
  reading size in colour and grayscale. Check collisions, clipping, whitespace,
  contrast, small markers, labels, baselines, equation breaks and footer fit.
  A clean log cannot detect two overlapping TikZ labels.
- [ ] **Navigation.** Check title, author, date, status, PDF metadata, number
  of plates, header and footer sequence. Test every page's repository link.
  Inspect the README at reading width. Check alt text, relative PNG paths,
  image order and count, Pages PDF links and page fragments. Test the live
  PDF after deployment. If deployment is pending, record the outstanding check.
- [ ] **Colour and type.** Complete the checklists under
  [Colour in every figure](#colour-in-every-figure) and
  [Type in interactive figures](#type-in-interactive-figures).
- [ ] **Interactive notation.** For native Reader guides, keep
  notation.json beside the guide source. Reuse the paper's scoped
  notation/symbols.tex entries. Run papers/scripts/guide_author.py with
  uv while editing, compare against the previous bundle and resolve
  scope changes before accepting a new plate order. Review suggestions
  by meaning. Check source freshness and rendered symbol cards using
  the commands in papers/scripts/guide_web/README.md. Commit the map
  with the source. Record uncovered notation in the review.
- [ ] **Delivery.** Run the paper's check from the authoritative source.
  Preserve mandatory text and compare the disclosure with the standard.
  Follow `notes/export-and-mirror-conventions.md` for local synchronization.
  Verify the export from the pinned commit, replay the checks in the clean
  standalone repository and check the local tag. Tavis handles remote
  pushes, Pages activation, releases and DOI publication.

## Calibration shelf

- **The original Clebsch example** (`clebsch-I-geometry-from-absence.pdf`)
  lets you join six points in pairs, then asks what the fifteen lines
  *miss*. That reversal is the model for a cover question.
- **The original oscillator source** (`noise_visual_proof.tex`) sets the
  imaginative, economical rhythm. Use the White Atlas print palette above.
- **House template.** Open
  `papers/skewness-k3/visual_proof/skewness_visual_proof.tex` and its PDF
  together. Use the preamble, first two pages and footer as the reference.
  See also `papers/skewness-distribution/visual_proof/distribution_visual_proof.tex`.
- **Publication examples.** See `papers/conference-noise-metastability/README.md`
  for one accordion and `papers/cubic-stabilization-m1/README.md` for several.
  Check all counts against the new files.

The originals illustrate the intended effect. This guide and the in-tree
templates supply the details needed to work without the originals.

### Where the design came from

The original Ergodis inspiration catalogue and design brief in
`visual-guides-and-proofs-final.zip` add three useful tests for the series.

- **Jacques Bertin, *Semiology of Graphics*.** Decide whether a mark shows
  kind, order or magnitude. Keep that relationship stable. In the signed
  pentagon the dashes identify negative entries. They carry no information
  about length.
- **Donald Knuth, *The Art of Computer Programming*.** Give a calculation
  the typographic care of a diagram. Align the terms the reader compares
  and place the boundary case where the reader is likely to need it.
- **Bell Labs, IBM and Xerox PARC research publications, and Dieter Rams's
  instrument design.** Use a disciplined grid. Make the value, scale
  and operation visible together. An interactive control should behave
  like a calibrated instrument.

The catalogue also points to Byrne's 1847 *Euclid* and Tufte's
*Envisioning Information*. The signed pentagon in *The Hidden Structure
of Hard Problems* and the contact exchange in *The Cubic at the Boundary*
illustrate their respective principles. Use the earlier Clebsch and
oscillator examples for prose and the current print standard for layout.
